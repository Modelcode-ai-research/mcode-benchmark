package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"sort"
	"strings"

	"gopkg.in/yaml.v3"
)

// Version information
const Version = "13.0.0"

// CLI flags
var (
	columnsFlag         int
	excludeFlags        arrayFlags
	filesFlag           bool
	fileInputFlag       string
	hiddenFlag          bool
	languagesFlag       bool
	noIgnoreFlag        bool
	noIgnoreParentFlag  bool
	noIgnoreDotFlag     bool
	noIgnoreVcsFlag     bool
	outputFlag          string
	streamingFlag       string
	sortFlag            string
	rsortFlag           string
	typesFlags          arrayFlags
	compactFlag         bool
	numFormatFlag       string
	verboseFlag         int
)

// arrayFlags allows multiple flag values
type arrayFlags []string

func (a *arrayFlags) String() string {
	return strings.Join(*a, ",")
}

func (a *arrayFlags) Set(value string) error {
	*a = append(*a, value)
	return nil
}

func init() {
	flag.IntVar(&columnsFlag, "columns", 0, "Sets a strict column width of the output")
	flag.IntVar(&columnsFlag, "c", 0, "Sets a strict column width of the output (shorthand)")
	flag.Var(&excludeFlags, "exclude", "Ignore all files & directories matching the pattern")
	flag.Var(&excludeFlags, "e", "Ignore all files & directories matching the pattern (shorthand)")
	flag.BoolVar(&filesFlag, "files", false, "Will print out statistics on individual files")
	flag.BoolVar(&filesFlag, "f", false, "Will print out statistics on individual files (shorthand)")
	flag.StringVar(&fileInputFlag, "input", "", "Gives statistics from a previous tokei run")
	flag.StringVar(&fileInputFlag, "i", "", "Gives statistics from a previous tokei run (shorthand)")
	flag.BoolVar(&hiddenFlag, "hidden", false, "Count hidden files")
	flag.BoolVar(&languagesFlag, "languages", false, "Prints out supported languages and their extensions")
	flag.BoolVar(&languagesFlag, "l", false, "Prints out supported languages and their extensions (shorthand)")
	flag.BoolVar(&noIgnoreFlag, "no-ignore", false, "Don't respect ignore files")
	flag.BoolVar(&noIgnoreParentFlag, "no-ignore-parent", false, "Don't respect ignore files in parent directories")
	flag.BoolVar(&noIgnoreDotFlag, "no-ignore-dot", false, "Don't respect .ignore and .tokeignore files")
	flag.BoolVar(&noIgnoreVcsFlag, "no-ignore-vcs", false, "Don't respect VCS ignore files")
	flag.StringVar(&outputFlag, "output", "", "Outputs Tokei in a specific format (json, yaml)")
	flag.StringVar(&outputFlag, "o", "", "Outputs Tokei in a specific format (shorthand)")
	flag.StringVar(&streamingFlag, "streaming", "", "Prints results as simple lines or json for batch processing")
	flag.StringVar(&sortFlag, "sort", "", "Sort languages based on column (files, lines, blanks, code, comments)")
	flag.StringVar(&sortFlag, "s", "", "Sort languages based on column (shorthand)")
	flag.StringVar(&rsortFlag, "rsort", "", "Reverse sort languages based on column")
	flag.StringVar(&rsortFlag, "r", "", "Reverse sort languages based on column (shorthand)")
	flag.Var(&typesFlags, "types", "Filters output by language type, separated by a comma")
	flag.Var(&typesFlags, "t", "Filters output by language type (shorthand)")
	flag.BoolVar(&compactFlag, "compact", false, "Do not print statistics about embedded languages")
	flag.BoolVar(&compactFlag, "C", false, "Do not print statistics about embedded languages (shorthand)")
	flag.StringVar(&numFormatFlag, "num-format", "plain", "Format of printed numbers (plain, commas, dots, underscores)")
	flag.StringVar(&numFormatFlag, "n", "plain", "Format of printed numbers (shorthand)")
	flag.IntVar(&verboseFlag, "verbose", 0, "Set log output level")
	flag.IntVar(&verboseFlag, "v", 0, "Set log output level (shorthand)")

	flag.Usage = func() {
		fmt.Fprintf(os.Stderr, "tokei %s - Count your code, quickly.\n\n", Version)
		fmt.Fprintf(os.Stderr, "Usage: tokei [OPTIONS] [PATH]...\n\n")
		fmt.Fprintf(os.Stderr, "Arguments:\n")
		fmt.Fprintf(os.Stderr, "  [PATH]...  The path(s) to the file or directory to be counted (default: .)\n\n")
		fmt.Fprintf(os.Stderr, "Options:\n")
		flag.PrintDefaults()
	}
}

// reorderArgs reorders os.Args to put all flags before positional arguments
// This allows flags to appear anywhere like Rust's clap does
func reorderArgs() {
	if len(os.Args) <= 1 {
		return
	}

	var flags []string
	var positional []string

	// Flags that take a value
	flagsWithValue := map[string]bool{
		"-c": true, "--columns": true,
		"-e": true, "--exclude": true,
		"-i": true, "--input": true,
		"-o": true, "--output": true,
		"--streaming": true,
		"-s": true, "--sort": true,
		"-r": true, "--rsort": true,
		"-t": true, "--types": true,
		"-n": true, "--num-format": true,
		"-v": true, "--verbose": true,
	}

	args := os.Args[1:]
	for i := 0; i < len(args); i++ {
		arg := args[i]
		if strings.HasPrefix(arg, "-") {
			// Check if this flag uses = format
			if strings.Contains(arg, "=") {
				flags = append(flags, arg)
				continue
			}
			// Check if this flag takes a value
			flagName := arg
			if idx := strings.Index(arg, "="); idx != -1 {
				flagName = arg[:idx]
			}
			if flagsWithValue[flagName] && i+1 < len(args) && !strings.HasPrefix(args[i+1], "-") {
				flags = append(flags, arg, args[i+1])
				i++
			} else {
				flags = append(flags, arg)
			}
		} else {
			positional = append(positional, arg)
		}
	}

	os.Args = append([]string{os.Args[0]}, append(flags, positional...)...)
}

func main() {
	// Reorder args to put flags before positional arguments
	// This allows flags to appear anywhere in the command line like Rust's clap
	reorderArgs()
	flag.Parse()

	// Handle --languages flag
	if languagesFlag {
		printSupportedLanguages()
		os.Exit(0)
	}

	// Load configuration from files
	config := loadConfig()

	// Apply CLI flags over config
	if hiddenFlag {
		config.Hidden = true
	}
	if noIgnoreFlag {
		config.NoIgnore = true
	}
	if noIgnoreParentFlag {
		config.NoIgnoreParent = true
	}
	if noIgnoreDotFlag {
		config.NoIgnoreDot = true
	}
	if noIgnoreVcsFlag {
		config.NoIgnoreVcs = true
	}

	// Parse language type filters
	var typeFilters []string
	for _, t := range typesFlags {
		for _, part := range strings.Split(t, ",") {
			if trimmed := strings.TrimSpace(part); trimmed != "" {
				typeFilters = append(typeFilters, trimmed)
			}
		}
	}
	if len(typeFilters) > 0 {
		config.Types = typeFilters
	}

	// Get input paths
	paths := flag.Args()
	if len(paths) == 0 {
		paths = []string{"."}
	}

	// Verify paths exist
	for _, path := range paths {
		if _, err := os.Stat(path); os.IsNotExist(err) {
			fmt.Fprintf(os.Stderr, "Error: '%s' not found.\n", path)
			os.Exit(1)
		}
	}

	// Initialize languages collection
	languages := NewLanguages()

	// Handle file input (previous tokei results)
	if fileInputFlag != "" {
		if !addInput(fileInputFlag, languages) {
			fmt.Fprintf(os.Stderr, "Error:\n Failed to parse input file: %s\n", fileInputFlag)
			os.Exit(1)
		}
	}

	// Determine column width
	columns := columnsFlag
	if columns == 0 && config.Columns > 0 {
		columns = config.Columns
	}
	if columns == 0 {
		columns = FallbackRowLen
	}
	if columns < FallbackRowLen {
		columns = FallbackRowLen
	}

	// Print streaming header if needed
	if strings.ToLower(streamingFlag) == "simple" {
		fmt.Printf("#%*s %*s %*s %*s %*s %*s\n",
			LanguageColumnWidth, "language",
			PathColumnWidth, "path",
			LinesColumnWidth, "lines",
			CodeColumnWidth, "code",
			CommentsColumnWidth, "comments",
			BlanksColumnWidth, "blanks")
		fmt.Printf("%*s %*s %*s %*s %*s %*s\n",
			LanguageColumnWidth, strings.Repeat("#", 10),
			PathColumnWidth, strings.Repeat("#", 80),
			LinesColumnWidth, strings.Repeat("#", 12),
			CodeColumnWidth, strings.Repeat("#", 12),
			CommentsColumnWidth, strings.Repeat("#", 12),
			BlanksColumnWidth, strings.Repeat("#", 12))
	}

	// Set streaming callback if needed
	if streamingFlag != "" {
		switch strings.ToLower(streamingFlag) {
		case "simple":
			config.ForEachFn = func(lang LanguageType, report Report) {
				fmt.Printf("%*s %-*s %*d %*d %*d %*d\n",
					LanguageColumnWidth, lang.Name(),
					PathColumnWidth, report.Name,
					LinesColumnWidth, report.Stats.Lines(),
					CodeColumnWidth, report.Stats.Code,
					CommentsColumnWidth, report.Stats.Comments,
					BlanksColumnWidth, report.Stats.Blanks)
			}
		case "json":
			config.ForEachFn = func(lang LanguageType, report Report) {
				data := map[string]interface{}{
					"language": lang.Name(),
					"stats":    report,
				}
				jsonBytes, _ := json.Marshal(data)
				fmt.Println(string(jsonBytes))
			}
		}
	}

	// Get statistics
	languages.GetStatistics(paths, excludeFlags, &config)

	// Exit early if streaming
	if config.ForEachFn != nil {
		os.Exit(0)
	}

	// Handle output format
	if outputFlag != "" {
		output, err := formatOutput(outputFlag, languages)
		if err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		fmt.Print(output)
		os.Exit(0)
	}

	// Create printer
	printer := NewPrinter(columns, filesFlag, os.Stdout, numFormatFlag)

	// Check for inaccurate results
	for _, lang := range languages.inner {
		if lang.Inaccurate {
			printer.PrintInaccuracyWarning()
			break
		}
	}

	// Print header
	printer.PrintHeader()

	// Determine sort order
	var sortCategory string
	sortReverse := false
	if sortFlag != "" {
		sortCategory = sortFlag
	} else if rsortFlag != "" {
		sortCategory = rsortFlag
		sortReverse = true
	} else if config.Sort != "" {
		sortCategory = config.Sort
	}

	// Get sorted language list
	langList := languages.ToSortedList(sortCategory)
	if sortReverse {
		// Reverse the list
		for i, j := 0, len(langList)-1; i < j; i, j = i+1, j-1 {
			langList[i], langList[j] = langList[j], langList[i]
		}
	}

	// Sort reports within each language if sorting is enabled
	if sortCategory != "" {
		for _, item := range langList {
			item.Language.SortBy(sortCategory)
		}
	}

	// Print results
	printer.PrintResults(langList, compactFlag, sortCategory != "")

	// Print total
	printer.PrintTotal(languages)
}

func formatOutput(format string, languages *Languages) (string, error) {
	output := struct {
		Languages map[string]*Language `json:"languages,omitempty" yaml:"languages,omitempty"`
		Total     *Language            `json:"Total" yaml:"Total"`
	}{
		Languages: make(map[string]*Language),
		Total:     languages.Total(),
	}

	for langType, lang := range languages.inner {
		output.Languages[langType.Name()] = lang
	}

	switch strings.ToLower(format) {
	case "json":
		// Flatten the output to match Rust tokei's format
		flatOutput := make(map[string]interface{})
		for name, lang := range output.Languages {
			flatOutput[name] = lang
		}
		flatOutput["Total"] = output.Total
		bytes, err := json.Marshal(flatOutput)
		return string(bytes), err
	case "yaml":
		flatOutput := make(map[string]interface{})
		for name, lang := range output.Languages {
			flatOutput[name] = lang
		}
		flatOutput["Total"] = output.Total
		bytes, err := yaml.Marshal(flatOutput)
		return string(bytes), err
	default:
		return "", fmt.Errorf("%q is not a supported serialization format", format)
	}
}

func addInput(input string, languages *Languages) bool {
	var data []byte
	var err error

	if input == "stdin" {
		data, err = io.ReadAll(os.Stdin)
	} else {
		data, err = os.ReadFile(input)
	}

	if err != nil {
		// Try to parse as raw input
		data = []byte(input)
	}

	if len(data) == 0 {
		return false
	}

	// Try JSON first
	var jsonData map[string]json.RawMessage
	if err := json.Unmarshal(data, &jsonData); err == nil {
		for name, rawLang := range jsonData {
			if name == "Total" {
				continue
			}
			var lang Language
			if err := json.Unmarshal(rawLang, &lang); err == nil {
				langType := LanguageTypeFromName(name)
				if langType != Unknown {
					if existing, ok := languages.inner[langType]; ok {
						existing.Add(&lang)
					} else {
						languages.inner[langType] = &lang
					}
				}
			}
		}
		return true
	}

	// Try YAML
	var yamlData map[string]interface{}
	if err := yaml.Unmarshal(data, &yamlData); err == nil {
		for name := range yamlData {
			if name == "Total" {
				continue
			}
			// Re-marshal and unmarshal to get proper Language struct
			langBytes, _ := yaml.Marshal(yamlData[name])
			var lang Language
			if err := yaml.Unmarshal(langBytes, &lang); err == nil {
				langType := LanguageTypeFromName(name)
				if langType != Unknown {
					if existing, ok := languages.inner[langType]; ok {
						existing.Add(&lang)
					} else {
						languages.inner[langType] = &lang
					}
				}
			}
		}
		return true
	}

	return false
}

func printSupportedLanguages() {
	// Get terminal width (default to 80)
	termWidth := 80

	langW := termWidth / 2
	suffixW := termWidth / 2

	fmt.Printf("%-*s %-*s\n", langW, "Language", suffixW, "Extensions")
	fmt.Println(strings.Repeat("-", termWidth))

	// Get all languages sorted by name
	var langNames []string
	for name := range languageDefinitions {
		langNames = append(langNames, name)
	}
	sort.Strings(langNames)

	for _, name := range langNames {
		def := languageDefinitions[name]
		displayName := def.Name
		if displayName == "" {
			displayName = name
		}
		extensions := strings.Join(def.Extensions, ", ")
		if extensions == "" {
			extensions = "<None>"
		}
		fmt.Printf("%-*s %-*s\n", langW, displayName, suffixW, extensions)
	}
}
