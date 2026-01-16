package main

import (
	"bytes"
	"strings"
)

// SyntaxCounter tracks the syntax state while parsing
type SyntaxCounter struct {
	Language       LanguageType
	Definition     *LanguageDefinition
	Quote          string
	QuoteIsDoc     bool
	QuoteIsVerbatim bool
	CommentStack   []string
}

// NewSyntaxCounter creates a new syntax counter for the given language
func NewSyntaxCounter(lang LanguageType) *SyntaxCounter {
	return &SyntaxCounter{
		Language:     lang,
		Definition:   lang.GetDefinition(),
		CommentStack: make([]string, 0),
	}
}

// IsPlainMode returns whether we're in plain (not string/comment) mode
func (sc *SyntaxCounter) IsPlainMode() bool {
	return sc.Quote == "" && len(sc.CommentStack) == 0
}

// IsStringMode returns whether we're currently in a string literal
func (sc *SyntaxCounter) IsStringMode() bool {
	return sc.Quote != ""
}

// IsCommentMode returns whether we're currently in a multi-line comment
func (sc *SyntaxCounter) IsCommentMode() bool {
	return len(sc.CommentStack) > 0
}

// ParseLine parses a single line and returns whether it's code, comment, or blank
func (sc *SyntaxCounter) ParseLine(line []byte, config *Config) (code, comment, blank int) {
	trimmed := bytes.TrimSpace(line)

	// Handle blank lines
	if len(trimmed) == 0 {
		if sc.IsPlainMode() {
			return 0, 0, 1
		}
		// In comment mode, blank lines are still considered part of the comment
		return 0, 1, 0
	}

	// Handle blank language type (JSON, etc.)
	if sc.Definition != nil && sc.Definition.Blank {
		return 0, 0, 1
	}

	// Handle literate languages (Markdown, etc.)
	if sc.Definition != nil && sc.Definition.Literate {
		return 0, 1, 0
	}

	// If we're in comment mode at the start, this line is likely a comment
	startedInComment := sc.IsCommentMode()
	startedInString := sc.IsStringMode()

	// Check for single-line comment at the start (only if in plain mode)
	if sc.IsPlainMode() && sc.startsWithLineComment(trimmed) {
		return 0, 1, 0
	}

	// Scan through the line character by character
	lineIsCode := false
	endedInComment := false

	for i := 0; i < len(line); i++ {
		window := line[i:]

		// Skip if we're past whitespace check and not in special mode
		if len(bytes.TrimSpace(window)) == 0 {
			break
		}

		// Try to end quote
		if sc.IsStringMode() {
			if skip := sc.parseEndOfQuote(window); skip > 0 {
				i += skip - 1
				if !startedInComment {
					lineIsCode = true
				}
				continue
			}
			// Still in string mode
			if !startedInComment {
				lineIsCode = true
			}
			continue
		}

		// Try to end multi-line comment
		if sc.IsCommentMode() {
			if skip := sc.parseEndOfMultiLine(window); skip > 0 {
				i += skip - 1
				endedInComment = false
				continue
			}
			endedInComment = true
			continue
		}

		// We're in plain mode - check for start of string
		if skip := sc.parseQuote(window); skip > 0 {
			i += skip - 1
			lineIsCode = true
			continue
		}

		// Check for start of multi-line comment
		if skip := sc.parseMultiLineComment(window); skip > 0 {
			i += skip - 1
			endedInComment = true
			continue
		}

		// Check for single-line comment
		if sc.parseLineComment(window) {
			endedInComment = true
			break
		}

		// It's code
		lineIsCode = true
	}

	// Determine line type
	if startedInComment && !lineIsCode {
		return 0, 1, 0
	}
	if startedInString && !sc.IsStringMode() && !lineIsCode {
		// Doc string that ended
		if sc.QuoteIsDoc && config.TreatDocStringsAsComments {
			return 0, 1, 0
		}
	}
	if lineIsCode {
		return 1, 0, 0
	}
	if endedInComment || sc.IsCommentMode() {
		return 0, 1, 0
	}

	// Default to code if there's content
	if len(trimmed) > 0 {
		return 1, 0, 0
	}

	return 0, 0, 1
}

// startsWithLineComment checks if the line starts with a line comment
func (sc *SyntaxCounter) startsWithLineComment(line []byte) bool {
	if sc.Definition == nil {
		return false
	}

	for _, comment := range sc.Definition.LineComment {
		if bytes.HasPrefix(line, []byte(comment)) {
			return true
		}
	}
	return false
}

// parseLineComment checks if window starts with a line comment
func (sc *SyntaxCounter) parseLineComment(window []byte) bool {
	if sc.Quote != "" || len(sc.CommentStack) > 0 {
		return false
	}
	if sc.Definition == nil {
		return false
	}

	for _, comment := range sc.Definition.LineComment {
		if bytes.HasPrefix(window, []byte(comment)) {
			return true
		}
	}
	return false
}

// parseQuote checks if window starts with a string literal
func (sc *SyntaxCounter) parseQuote(window []byte) int {
	if len(sc.CommentStack) > 0 {
		return 0
	}
	if sc.Definition == nil {
		return 0
	}

	// Check doc quotes first
	for _, pair := range sc.Definition.DocQuotes {
		if bytes.HasPrefix(window, []byte(pair[0])) {
			sc.Quote = pair[1]
			sc.QuoteIsDoc = true
			sc.QuoteIsVerbatim = false
			return len(pair[0])
		}
	}

	// Check verbatim quotes
	for _, pair := range sc.Definition.VerbatimQuotes {
		if bytes.HasPrefix(window, []byte(pair[0])) {
			sc.Quote = pair[1]
			sc.QuoteIsDoc = false
			sc.QuoteIsVerbatim = true
			return len(pair[0])
		}
	}

	// Check regular quotes
	for _, pair := range sc.Definition.Quotes {
		if bytes.HasPrefix(window, []byte(pair[0])) {
			sc.Quote = pair[1]
			sc.QuoteIsDoc = false
			sc.QuoteIsVerbatim = false
			return len(pair[0])
		}
	}

	return 0
}

// parseEndOfQuote checks if we're at the end of a string literal
func (sc *SyntaxCounter) parseEndOfQuote(window []byte) int {
	if sc.Quote == "" {
		return 0
	}

	// Check for end of quote
	if bytes.HasPrefix(window, []byte(sc.Quote)) {
		endLen := len(sc.Quote)
		sc.Quote = ""
		sc.QuoteIsDoc = false
		sc.QuoteIsVerbatim = false
		return endLen
	}

	// Handle escape sequences (not in verbatim strings)
	if !sc.QuoteIsVerbatim && len(window) >= 2 && window[0] == '\\' {
		// Skip escaped character
		return 2
	}

	return 0
}

// parseMultiLineComment checks if window starts a multi-line comment
func (sc *SyntaxCounter) parseMultiLineComment(window []byte) int {
	if sc.Quote != "" {
		return 0
	}
	if sc.Definition == nil {
		return 0
	}

	// Check regular multi-line comments
	for _, pair := range sc.Definition.MultiLineComments {
		if bytes.HasPrefix(window, []byte(pair[0])) {
			// Allow nested if language supports it or stack is empty
			if len(sc.CommentStack) == 0 || sc.Definition.Nested {
				sc.CommentStack = append(sc.CommentStack, pair[1])
				return len(pair[0])
			}
			return len(pair[0])
		}
	}

	// Check nested comments
	for _, pair := range sc.Definition.NestedComments {
		if bytes.HasPrefix(window, []byte(pair[0])) {
			sc.CommentStack = append(sc.CommentStack, pair[1])
			return len(pair[0])
		}
	}

	return 0
}

// parseEndOfMultiLine checks if window ends the current multi-line comment
func (sc *SyntaxCounter) parseEndOfMultiLine(window []byte) int {
	if len(sc.CommentStack) == 0 {
		return 0
	}

	end := sc.CommentStack[len(sc.CommentStack)-1]
	if bytes.HasPrefix(window, []byte(end)) {
		sc.CommentStack = sc.CommentStack[:len(sc.CommentStack)-1]
		return len(end)
	}

	return 0
}

// CountFile counts lines of code, comments, and blanks in a file
func CountFile(content []byte, lang LanguageType, config *Config) *CodeStats {
	stats := NewCodeStats()
	sc := NewSyntaxCounter(lang)

	lines := bytes.Split(content, []byte("\n"))
	// Don't count trailing empty line from final newline
	if len(lines) > 0 && len(lines[len(lines)-1]) == 0 {
		lines = lines[:len(lines)-1]
	}
	for _, line := range lines {
		code, comment, blank := sc.ParseLine(line, config)
		stats.Code += code
		stats.Comments += comment
		stats.Blanks += blank
	}

	return stats
}

// ParseFileContent parses file content and returns statistics
func ParseFileContent(content []byte, lang LanguageType, config *Config) *CodeStats {
	// Handle special case for languages that need special parsing
	def := lang.GetDefinition()
	if def != nil && def.Blank {
		// For blank languages (JSON, etc.), count all non-empty lines
		lines := bytes.Split(content, []byte("\n"))
		// Don't count trailing empty line from final newline
		if len(lines) > 0 && len(lines[len(lines)-1]) == 0 {
			lines = lines[:len(lines)-1]
		}
		stats := NewCodeStats()
		for _, line := range lines {
			if len(bytes.TrimSpace(line)) == 0 {
				stats.Blanks++
			} else {
				stats.Code++
			}
		}
		return stats
	}

	return CountFile(content, lang, config)
}

// parseWholeLineComment is a helper to check if an entire line is a comment
func parseWholeLineComment(line []byte, def *LanguageDefinition) bool {
	trimmed := bytes.TrimSpace(line)
	if len(trimmed) == 0 {
		return false
	}

	// Check line comments
	for _, comment := range def.LineComment {
		if bytes.HasPrefix(trimmed, []byte(comment)) {
			return true
		}
	}

	// Check if whole line is wrapped in multi-line comment
	for _, pair := range def.MultiLineComments {
		start := []byte(pair[0])
		end := []byte(pair[1])
		if bytes.HasPrefix(trimmed, start) && bytes.HasSuffix(trimmed, end) {
			return true
		}
	}

	return false
}

// isOnlyWhitespace checks if a byte slice contains only whitespace
func isOnlyWhitespace(b []byte) bool {
	for _, c := range b {
		if c != ' ' && c != '\t' && c != '\r' && c != '\n' {
			return false
		}
	}
	return true
}

// trimFirstLastLine removes the first and last lines if they are whitespace-only
func trimFirstLastLine(content []byte) []byte {
	lines := bytes.Split(content, []byte("\n"))
	if len(lines) == 0 {
		return content
	}

	start := 0
	end := len(lines)

	if len(lines) > 0 && isOnlyWhitespace(lines[0]) {
		start = 1
	}
	if end > start && isOnlyWhitespace(lines[end-1]) {
		end--
	}

	if start >= end {
		return []byte{}
	}

	return bytes.Join(lines[start:end], []byte("\n"))
}

// containsSubstring checks if a byte slice contains a substring
func containsSubstring(haystack []byte, needle string) bool {
	return bytes.Contains(haystack, []byte(needle))
}

// hasPrefix checks if string starts with prefix (case insensitive)
func hasPrefixCI(s, prefix string) bool {
	return len(s) >= len(prefix) && strings.EqualFold(s[:len(prefix)], prefix)
}
