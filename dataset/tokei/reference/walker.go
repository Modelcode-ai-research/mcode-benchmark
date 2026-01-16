package main

import (
	"bufio"
	"io/fs"
	"os"
	"path/filepath"
	"strings"
	"sync"

	ignore "github.com/sabhiram/go-gitignore"
)

const tokeiIgnoreFile = ".tokeignore"

// GetStatistics collects statistics for all files in the given paths
func (l *Languages) GetStatistics(paths []string, ignored []string, config *Config) {
	var wg sync.WaitGroup
	var mu sync.Mutex

	// Create a channel for files to process
	fileChan := make(chan string, 100)

	// Start worker goroutines
	numWorkers := 8
	for i := 0; i < numWorkers; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for path := range fileChan {
				processFile(path, l, config, &mu)
			}
		}()
	}

	// Walk all paths
	for _, path := range paths {
		walkPath(path, ignored, config, fileChan)
	}

	close(fileChan)
	wg.Wait()

	// Calculate totals for each language
	for _, lang := range l.inner {
		lang.Total()
	}
}

func walkPath(root string, ignored []string, config *Config, fileChan chan<- string) {
	// Load ignore patterns
	var ignorePatterns []string
	ignorePatterns = append(ignorePatterns, ignored...)

	// Build ignore matchers
	var gitIgnore *ignore.GitIgnore
	var tokeiIgnore *ignore.GitIgnore

	if !config.NoIgnore {
		// Load .gitignore
		if !config.NoIgnoreVcs {
			gitIgnorePath := filepath.Join(root, ".gitignore")
			if gi, err := ignore.CompileIgnoreFile(gitIgnorePath); err == nil {
				gitIgnore = gi
			}
		}

		// Load .tokeignore
		if !config.NoIgnoreDot {
			tokeiIgnorePath := filepath.Join(root, tokeiIgnoreFile)
			if ti, err := ignore.CompileIgnoreFile(tokeiIgnorePath); err == nil {
				tokeiIgnore = ti
			}

			// Also load .ignore
			dotIgnorePath := filepath.Join(root, ".ignore")
			if di, err := ignore.CompileIgnoreFile(dotIgnorePath); err == nil {
				if tokeiIgnore == nil {
					tokeiIgnore = di
				}
			}
		}
	}

	// Build exclude matcher from command-line patterns
	var excludeMatcher *ignore.GitIgnore
	if len(ignorePatterns) > 0 {
		excludeMatcher = ignore.CompileIgnoreLines(ignorePatterns...)
	}

	filepath.WalkDir(root, func(path string, d fs.DirEntry, err error) error {
		if err != nil {
			return nil
		}

		// Get relative path for matching
		relPath, _ := filepath.Rel(root, path)
		if relPath == "" {
			relPath = filepath.Base(path)
		}

		// Skip hidden files/directories unless explicitly requested
		name := d.Name()
		if !config.Hidden && strings.HasPrefix(name, ".") && name != "." && name != ".." {
			if d.IsDir() {
				return filepath.SkipDir
			}
			return nil
		}

		// Check ignore patterns
		if excludeMatcher != nil && excludeMatcher.MatchesPath(relPath) {
			if d.IsDir() {
				return filepath.SkipDir
			}
			return nil
		}

		// Check gitignore
		if gitIgnore != nil && gitIgnore.MatchesPath(relPath) {
			if d.IsDir() {
				return filepath.SkipDir
			}
			return nil
		}

		// Check tokeignore
		if tokeiIgnore != nil && tokeiIgnore.MatchesPath(relPath) {
			if d.IsDir() {
				return filepath.SkipDir
			}
			return nil
		}

		// Skip directories
		if d.IsDir() {
			return nil
		}

		// Send file for processing
		fileChan <- path
		return nil
	})
}

func processFile(path string, languages *Languages, config *Config, mu *sync.Mutex) {
	// Determine language type
	langType := LanguageTypeFromPath(path, config)
	if langType == Unknown {
		return
	}

	// Check type filter
	if len(config.Types) > 0 {
		found := false
		for _, t := range config.Types {
			if strings.EqualFold(t, langType.Name()) || strings.EqualFold(t, languageInternalName(langType)) {
				found = true
				break
			}
		}
		if !found {
			return
		}
	}

	// Read file content
	content, err := os.ReadFile(path)
	if err != nil {
		mu.Lock()
		lang := getOrCreateLanguage(languages, langType)
		lang.MarkInaccurate()
		mu.Unlock()
		return
	}

	// Parse file
	stats := ParseFileContent(content, langType, config)

	// Create report
	report := NewReport(path)
	report.Stats = *stats

	// Call for_each_fn if set
	if config.ForEachFn != nil {
		config.ForEachFn(langType, report)
	}

	// Add to languages
	mu.Lock()
	lang := getOrCreateLanguage(languages, langType)
	lang.AddReport(report)
	mu.Unlock()
}

func getOrCreateLanguage(languages *Languages, langType LanguageType) *Language {
	if lang, ok := languages.inner[langType]; ok {
		return lang
	}
	lang := NewLanguage()
	languages.inner[langType] = lang
	return lang
}

func languageInternalName(lt LanguageType) string {
	for name, langType := range languageNameToType {
		if langType == lt {
			return name
		}
	}
	return ""
}

// detectShebang reads the first line of a file to detect shebang
func detectShebang(path string) string {
	file, err := os.Open(path)
	if err != nil {
		return ""
	}
	defer file.Close()

	scanner := bufio.NewScanner(file)
	if scanner.Scan() {
		line := scanner.Text()
		if strings.HasPrefix(line, "#!") {
			return line
		}
	}
	return ""
}

// LanguageTypeFromShebang tries to detect language from shebang line
func LanguageTypeFromShebang(shebang string) LanguageType {
	shebang = strings.TrimPrefix(shebang, "#!")
	shebang = strings.TrimSpace(shebang)

	// Handle /usr/bin/env style shebangs
	if strings.HasPrefix(shebang, "/usr/bin/env ") || strings.HasPrefix(shebang, "/bin/env ") {
		parts := strings.Fields(shebang)
		if len(parts) >= 2 {
			interpreter := parts[1]
			return matchInterpreter(interpreter)
		}
	}

	// Direct interpreter path
	parts := strings.Fields(shebang)
	if len(parts) > 0 {
		interpreter := filepath.Base(parts[0])
		return matchInterpreter(interpreter)
	}

	return Unknown
}

func matchInterpreter(interpreter string) LanguageType {
	interpreter = strings.ToLower(interpreter)

	// Check env mappings
	for name, def := range languageDefinitions {
		for _, env := range def.Env {
			if strings.EqualFold(env, interpreter) {
				return languageNameToType[name]
			}
		}
	}

	// Check common interpreters
	switch interpreter {
	case "python", "python2", "python3":
		return Python
	case "ruby":
		return Ruby
	case "perl":
		return Perl
	case "bash":
		return Bash
	case "sh":
		return Sh
	case "zsh":
		return Zsh
	case "fish":
		return Fish
	case "node", "nodejs":
		return JavaScript
	case "php":
		return Php
	}

	return Unknown
}
