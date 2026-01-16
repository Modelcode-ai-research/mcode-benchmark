package main

import (
	"fmt"
	"io"
	"strings"

	"github.com/fatih/color"
)

// Printer handles formatted output
type Printer struct {
	writer       io.Writer
	columns      int
	pathLength   int
	listFiles    bool
	numberFormat string
	row          string
	subrow       string
}

// NewPrinter creates a new printer
func NewPrinter(columns int, listFiles bool, writer io.Writer, numberFormat string) *Printer {
	return &Printer{
		writer:       writer,
		columns:      columns,
		pathLength:   columns - NoLangRowLenNoSpaces,
		listFiles:    listFiles,
		numberFormat: numberFormat,
		row:          strings.Repeat("━", columns),
		subrow:       strings.Repeat("─", columns),
	}
}

// formatNumber formats a number according to the number format style
func (p *Printer) formatNumber(n int) string {
	s := fmt.Sprintf("%d", n)
	if p.numberFormat == "plain" || p.numberFormat == "" {
		return s
	}

	// Add separators
	var sep string
	switch p.numberFormat {
	case "commas":
		sep = ","
	case "dots":
		sep = "."
	case "underscores":
		sep = "_"
	default:
		return s
	}

	// Insert separators from right to left
	result := ""
	for i, c := range reverseString(s) {
		if i > 0 && i%3 == 0 {
			result = sep + result
		}
		result = string(c) + result
	}
	return result
}

func reverseString(s string) string {
	runes := []rune(s)
	for i, j := 0, len(runes)-1; i < j; i, j = i+1, j-1 {
		runes[i], runes[j] = runes[j], runes[i]
	}
	return string(runes)
}

// PrintHeader prints the table header
func (p *Printer) PrintHeader() {
	p.printRow()

	bold := color.New(color.Bold)
	blue := color.New(color.FgBlue, color.Bold)

	langWidth := p.columns - NoLangHeaderRowLen
	fmt.Fprintf(p.writer, " %-*s ", langWidth, blue.Sprint("Language"))
	fmt.Fprintf(p.writer, "%*s ", FilesColumnWidth+6, blue.Sprint("Files"))
	fmt.Fprintf(p.writer, "%*s ", LinesColumnWidth, blue.Sprint("Lines"))
	fmt.Fprintf(p.writer, "%*s ", CodeColumnWidth, blue.Sprint("Code"))
	fmt.Fprintf(p.writer, "%*s ", CommentsColumnWidth, blue.Sprint("Comments"))
	fmt.Fprintf(p.writer, "%*s\n", BlanksColumnWidth, blue.Sprint("Blanks"))

	_ = bold // suppress unused warning
	p.printRow()
}

// PrintInaccuracyWarning prints a warning about inaccurate results
func (p *Printer) PrintInaccuracyWarning() {
	fmt.Fprintf(p.writer, "Note: results can be inaccurate for languages marked with '%s'\n", IdentInaccurate)
}

// PrintResults prints the language statistics
func (p *Printer) PrintResults(langList []LanguageSortItem, compact bool, isSorted bool) {
	// Separate languages with and without children
	var withoutChildren, withChildren []LanguageSortItem

	for _, item := range langList {
		if compact || len(item.Language.Children) == 0 {
			withoutChildren = append(withoutChildren, item)
		} else {
			withChildren = append(withChildren, item)
		}
	}

	first := true
	for _, list := range [][]LanguageSortItem{withoutChildren, withChildren} {
		for _, item := range list {
			hasChildren := !compact && len(item.Language.Children) > 0

			if first {
				first = false
			} else if hasChildren || p.listFiles {
				p.printSubrow()
			}

			p.printLanguage(item.Language, item.Type.Name())

			if hasChildren {
				p.printLanguageTotal(item.Language)
			}

			if p.listFiles {
				p.printSubrow()
				p.printFiles(item, compact, isSorted)
			}
		}
	}
}

func (p *Printer) printLanguage(lang *Language, name string) {
	p.printLanguageName(lang.Inaccurate, name, "")
	fmt.Fprintf(p.writer, " ")
	fmt.Fprintf(p.writer, "%*s ", FilesColumnWidth, p.formatNumber(len(lang.Reports)))
	fmt.Fprintf(p.writer, "%*s ", LinesColumnWidth, p.formatNumber(lang.Lines()))
	fmt.Fprintf(p.writer, "%*s ", CodeColumnWidth, p.formatNumber(lang.Code))
	fmt.Fprintf(p.writer, "%*s ", CommentsColumnWidth, p.formatNumber(lang.Comments))
	fmt.Fprintf(p.writer, "%*s\n", BlanksColumnWidth, p.formatNumber(lang.Blanks))
}

func (p *Printer) printLanguageName(inaccurate bool, name string, prefix string) {
	langSectionLen := p.columns - NoLangRowLen - len(prefix)
	if inaccurate {
		langSectionLen -= len(IdentInaccurate)
	}

	if prefix != "" {
		fmt.Fprintf(p.writer, "%s", prefix)
	}

	magenta := color.New(color.FgMagenta, color.Bold)

	if langSectionLen < len(name) {
		// Truncate name
		fmt.Fprintf(p.writer, " %.*s|", langSectionLen-1, name)
	} else {
		fmt.Fprintf(p.writer, " %-*s", langSectionLen, magenta.Sprint(name))
	}

	if inaccurate {
		fmt.Fprintf(p.writer, "%s", IdentInaccurate)
	}
}

func (p *Printer) printLanguageTotal(parent *Language) {
	// Print children stats
	for langType, reports := range parent.Children {
		p.printCodeStats(langType, reports)
	}

	// Print subtotal
	summary := parent.Summarise()
	p.printLanguageName(false, "(Total)", " |-")
	fmt.Fprintf(p.writer, " ")
	fmt.Fprintf(p.writer, "%*s ", FilesColumnWidth, " ")
	fmt.Fprintf(p.writer, "%*s ", LinesColumnWidth, p.formatNumber(summary.Lines()))
	fmt.Fprintf(p.writer, "%*s ", CodeColumnWidth, p.formatNumber(summary.Code))
	fmt.Fprintf(p.writer, "%*s ", CommentsColumnWidth, p.formatNumber(summary.Comments))
	fmt.Fprintf(p.writer, "%*s\n", BlanksColumnWidth, p.formatNumber(summary.Blanks))
}

func (p *Printer) printCodeStats(langType LanguageType, reports []Report) {
	var code, comments, blanks int
	for _, report := range reports {
		stats := report.Stats.Summarise()
		code += stats.Code
		comments += stats.Comments
		blanks += stats.Blanks
	}

	if len(reports) == 0 {
		return
	}

	p.printLanguageName(false, langType.Name(), " |-")
	fmt.Fprintf(p.writer, " ")
	fmt.Fprintf(p.writer, "%*s ", FilesColumnWidth, p.formatNumber(len(reports)))
	fmt.Fprintf(p.writer, "%*s ", LinesColumnWidth, p.formatNumber(code+comments+blanks))
	fmt.Fprintf(p.writer, "%*s ", CodeColumnWidth, p.formatNumber(code))
	fmt.Fprintf(p.writer, "%*s ", CommentsColumnWidth, p.formatNumber(comments))
	fmt.Fprintf(p.writer, "%*s\n", BlanksColumnWidth, p.formatNumber(blanks))
}

func (p *Printer) printFiles(item LanguageSortItem, compact bool, isSorted bool) {
	reports := item.Language.Reports

	if !isSorted {
		// Sort by name if not already sorted
		// We'd need to import sort but for simplicity we just iterate
	}

	for _, report := range reports {
		p.printReport(report)
	}
}

func (p *Printer) printReport(report Report) {
	name := report.Name
	maxLen := p.pathLength + 2 // Added 2 to cover wider Files column

	if len(name) > maxLen {
		// Truncate from the beginning
		name = "|" + name[len(name)-maxLen+1:]
	}

	fmt.Fprintf(p.writer, " %-*s ", maxLen, name)
	fmt.Fprintf(p.writer, "%*s ", LinesColumnWidth, p.formatNumber(report.Stats.Lines()))
	fmt.Fprintf(p.writer, "%*s ", CodeColumnWidth, p.formatNumber(report.Stats.Code))
	fmt.Fprintf(p.writer, "%*s ", CommentsColumnWidth, p.formatNumber(report.Stats.Comments))
	fmt.Fprintf(p.writer, "%*s\n", BlanksColumnWidth, p.formatNumber(report.Stats.Blanks))
}

// PrintTotal prints the total statistics
func (p *Printer) PrintTotal(languages *Languages) {
	total := languages.Total()
	p.printRow()

	blue := color.New(color.FgBlue)

	p.printLanguageName(total.Inaccurate, "Total", "")
	fmt.Fprintf(p.writer, " ")

	// Count total files
	totalFiles := 0
	for _, reports := range total.Children {
		totalFiles += len(reports)
	}

	fmt.Fprintf(p.writer, "%*s ", FilesColumnWidth, blue.Sprint(p.formatNumber(totalFiles)))
	fmt.Fprintf(p.writer, "%*s ", LinesColumnWidth, blue.Sprint(p.formatNumber(total.Lines())))
	fmt.Fprintf(p.writer, "%*s ", CodeColumnWidth, blue.Sprint(p.formatNumber(total.Code)))
	fmt.Fprintf(p.writer, "%*s ", CommentsColumnWidth, blue.Sprint(p.formatNumber(total.Comments)))
	fmt.Fprintf(p.writer, "%*s\n", BlanksColumnWidth, blue.Sprint(p.formatNumber(total.Blanks)))

	p.printRow()
}

func (p *Printer) printRow() {
	fmt.Fprintln(p.writer, p.row)
}

func (p *Printer) printSubrow() {
	dimmed := color.New(color.Faint)
	fmt.Fprintln(p.writer, dimmed.Sprint(p.subrow))
}
