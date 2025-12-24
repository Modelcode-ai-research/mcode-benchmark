package main

// CodeStats represents statistics about a single blob of code
type CodeStats struct {
	Blanks   int                      `json:"blanks" yaml:"blanks"`
	Code     int                      `json:"code" yaml:"code"`
	Comments int                      `json:"comments" yaml:"comments"`
	Blobs    map[LanguageType]*CodeStats `json:"blobs,omitempty" yaml:"blobs,omitempty"`
}

// NewCodeStats creates a new blank CodeStats
func NewCodeStats() *CodeStats {
	return &CodeStats{
		Blobs: make(map[LanguageType]*CodeStats),
	}
}

// Lines returns the total number of lines
func (cs *CodeStats) Lines() int {
	return cs.Blanks + cs.Code + cs.Comments
}

// Summarise creates a new CodeStats with all child blobs merged
func (cs *CodeStats) Summarise() *CodeStats {
	summary := &CodeStats{
		Blanks:   cs.Blanks,
		Code:     cs.Code,
		Comments: cs.Comments,
		Blobs:    make(map[LanguageType]*CodeStats),
	}

	for _, stats := range cs.Blobs {
		childSummary := stats.Summarise()
		summary.Blanks += childSummary.Blanks
		summary.Comments += childSummary.Comments
		summary.Code += childSummary.Code
	}

	return summary
}

// Add adds another CodeStats to this one
func (cs *CodeStats) Add(other *CodeStats) {
	if other == nil {
		return
	}
	cs.Blanks += other.Blanks
	cs.Code += other.Code
	cs.Comments += other.Comments

	for lang, stats := range other.Blobs {
		if existing, ok := cs.Blobs[lang]; ok {
			existing.Add(stats)
		} else {
			newStats := NewCodeStats()
			newStats.Add(stats)
			cs.Blobs[lang] = newStats
		}
	}
}

// Report represents statistics about a single file
type Report struct {
	Stats CodeStats `json:"stats" yaml:"stats"`
	Name  string    `json:"name" yaml:"name"`
}

// NewReport creates a new Report with the given path
func NewReport(name string) Report {
	return Report{
		Name:  name,
		Stats: *NewCodeStats(),
	}
}
