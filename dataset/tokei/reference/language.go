package main

import (
	"sort"
	"strings"
)

// Language represents statistics about a single language
type Language struct {
	Blanks     int                        `json:"blanks" yaml:"blanks"`
	Code       int                        `json:"code" yaml:"code"`
	Comments   int                        `json:"comments" yaml:"comments"`
	Reports    []Report                   `json:"reports,omitempty" yaml:"reports,omitempty"`
	Children   map[LanguageType][]Report  `json:"children,omitempty" yaml:"children,omitempty"`
	Inaccurate bool                       `json:"inaccurate,omitempty" yaml:"inaccurate,omitempty"`
}

// NewLanguage creates a new empty Language
func NewLanguage() *Language {
	return &Language{
		Reports:  make([]Report, 0),
		Children: make(map[LanguageType][]Report),
	}
}

// Lines returns the total number of lines
func (l *Language) Lines() int {
	return l.Blanks + l.Code + l.Comments
}

// AddReport adds a Report to the Language
func (l *Language) AddReport(report Report) {
	// Add child reports for embedded languages
	for lang, stats := range report.Stats.Blobs {
		newReport := NewReport(report.Name)
		newReport.Stats = *stats
		l.Children[lang] = append(l.Children[lang], newReport)
	}

	l.Reports = append(l.Reports, report)
}

// MarkInaccurate marks this language as possibly not reflecting correct stats
func (l *Language) MarkInaccurate() {
	l.Inaccurate = true
}

// Summarise creates a summarised version of the language
func (l *Language) Summarise() *Language {
	summary := &Language{
		Blanks:     l.Blanks,
		Code:       l.Code,
		Comments:   l.Comments,
		Reports:    l.Reports,
		Children:   l.Children,
		Inaccurate: l.Inaccurate,
	}

	for _, reports := range l.Children {
		for _, report := range reports {
			stats := report.Stats.Summarise()
			summary.Comments += stats.Comments
			summary.Code += stats.Code
			summary.Blanks += stats.Blanks
		}
	}

	return summary
}

// Total calculates totals from all reports
func (l *Language) Total() {
	var blanks, code, comments int

	for _, report := range l.Reports {
		blanks += report.Stats.Blanks
		code += report.Stats.Code
		comments += report.Stats.Comments
	}

	l.Blanks = blanks
	l.Code = code
	l.Comments = comments
}

// IsEmpty checks if the language has any statistics
func (l *Language) IsEmpty() bool {
	return l.Code == 0 && l.Comments == 0 && l.Blanks == 0 && len(l.Children) == 0
}

// SortBy sorts the reports by the given category
func (l *Language) SortBy(category string) {
	switch strings.ToLower(category) {
	case "blanks":
		sort.Slice(l.Reports, func(i, j int) bool {
			return l.Reports[i].Stats.Blanks > l.Reports[j].Stats.Blanks
		})
	case "comments":
		sort.Slice(l.Reports, func(i, j int) bool {
			return l.Reports[i].Stats.Comments > l.Reports[j].Stats.Comments
		})
	case "code":
		sort.Slice(l.Reports, func(i, j int) bool {
			return l.Reports[i].Stats.Code > l.Reports[j].Stats.Code
		})
	case "files":
		sort.Slice(l.Reports, func(i, j int) bool {
			return l.Reports[i].Name < l.Reports[j].Name
		})
	case "lines":
		sort.Slice(l.Reports, func(i, j int) bool {
			return l.Reports[i].Stats.Lines() > l.Reports[j].Stats.Lines()
		})
	}
}

// Add adds another Language to this one
func (l *Language) Add(other *Language) {
	if other == nil {
		return
	}
	l.Comments += other.Comments
	l.Blanks += other.Blanks
	l.Code += other.Code
	l.Reports = append(l.Reports, other.Reports...)
	for lang, reports := range other.Children {
		l.Children[lang] = append(l.Children[lang], reports...)
	}
	l.Inaccurate = l.Inaccurate || other.Inaccurate
}

// LanguageSortItem is used for sorting languages
type LanguageSortItem struct {
	Type     LanguageType
	Language *Language
}

// Languages is a collection of language statistics
type Languages struct {
	inner map[LanguageType]*Language
}

// NewLanguages creates a new Languages collection
func NewLanguages() *Languages {
	return &Languages{
		inner: make(map[LanguageType]*Language),
	}
}

// Total returns total statistics across all languages
func (l *Languages) Total() *Language {
	total := NewLanguage()

	for langType, lang := range l.inner {
		summarised := lang.Summarise()
		total.Comments += summarised.Comments
		total.Blanks += summarised.Blanks
		total.Code += summarised.Code
		total.Inaccurate = total.Inaccurate || summarised.Inaccurate
		total.Children[langType] = summarised.Reports
	}

	return total
}

// ToSortedList returns a sorted list of languages
func (l *Languages) ToSortedList(sortCategory string) []LanguageSortItem {
	var list []LanguageSortItem

	for langType, lang := range l.inner {
		if !lang.IsEmpty() {
			list = append(list, LanguageSortItem{
				Type:     langType,
				Language: lang,
			})
		}
	}

	// Sort based on category
	switch strings.ToLower(sortCategory) {
	case "blanks":
		sort.Slice(list, func(i, j int) bool {
			return list[i].Language.Blanks > list[j].Language.Blanks
		})
	case "comments":
		sort.Slice(list, func(i, j int) bool {
			return list[i].Language.Comments > list[j].Language.Comments
		})
	case "code":
		sort.Slice(list, func(i, j int) bool {
			return list[i].Language.Code > list[j].Language.Code
		})
	case "files":
		sort.Slice(list, func(i, j int) bool {
			return len(list[i].Language.Reports) > len(list[j].Language.Reports)
		})
	case "lines":
		sort.Slice(list, func(i, j int) bool {
			return list[i].Language.Lines() > list[j].Language.Lines()
		})
	default:
		// Sort alphabetically by language name
		sort.Slice(list, func(i, j int) bool {
			return list[i].Type.Name() < list[j].Type.Name()
		})
	}

	return list
}
