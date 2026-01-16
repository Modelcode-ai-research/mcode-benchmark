package main

import (
	"os"
	"path/filepath"

	"github.com/BurntSushi/toml"
)

// Config holds the configuration for tokei
type Config struct {
	Columns                    int      `toml:"columns"`
	Hidden                     bool     `toml:"hidden"`
	NoIgnore                   bool     `toml:"no_ignore"`
	NoIgnoreParent             bool     `toml:"no_ignore_parent"`
	NoIgnoreDot                bool     `toml:"no_ignore_dot"`
	NoIgnoreVcs                bool     `toml:"no_ignore_vcs"`
	TreatDocStringsAsComments  bool     `toml:"treat_doc_strings_as_comments"`
	Sort                       string   `toml:"sort"`
	Types                      []string `toml:"types"`
	ForEachFn                  func(LanguageType, Report)
}

// loadConfig loads configuration from config files
func loadConfig() Config {
	config := Config{}

	// Try config directory
	if confDir := getConfigDir(); confDir != "" {
		loadConfigFile(filepath.Join(confDir, "tokei.toml"), &config)
		loadConfigFile(filepath.Join(confDir, ".tokeirc"), &config)
	}

	// Try home directory
	if homeDir, err := os.UserHomeDir(); err == nil {
		loadConfigFile(filepath.Join(homeDir, "tokei.toml"), &config)
		loadConfigFile(filepath.Join(homeDir, ".tokeirc"), &config)
	}

	// Try current directory (highest priority)
	if cwd, err := os.Getwd(); err == nil {
		loadConfigFile(filepath.Join(cwd, "tokei.toml"), &config)
		loadConfigFile(filepath.Join(cwd, ".tokeirc"), &config)
	}

	return config
}

func loadConfigFile(path string, config *Config) {
	data, err := os.ReadFile(path)
	if err != nil {
		return
	}

	var fileConfig Config
	if _, err := toml.Decode(string(data), &fileConfig); err != nil {
		return
	}

	// Merge with priority to newer values
	if fileConfig.Columns > 0 {
		config.Columns = fileConfig.Columns
	}
	if fileConfig.Hidden {
		config.Hidden = fileConfig.Hidden
	}
	if fileConfig.NoIgnore {
		config.NoIgnore = fileConfig.NoIgnore
	}
	if fileConfig.NoIgnoreParent {
		config.NoIgnoreParent = fileConfig.NoIgnoreParent
	}
	if fileConfig.NoIgnoreDot {
		config.NoIgnoreDot = fileConfig.NoIgnoreDot
	}
	if fileConfig.NoIgnoreVcs {
		config.NoIgnoreVcs = fileConfig.NoIgnoreVcs
	}
	if fileConfig.TreatDocStringsAsComments {
		config.TreatDocStringsAsComments = fileConfig.TreatDocStringsAsComments
	}
	if fileConfig.Sort != "" {
		config.Sort = fileConfig.Sort
	}
	if len(fileConfig.Types) > 0 {
		config.Types = fileConfig.Types
	}
}

func getConfigDir() string {
	// Try XDG_CONFIG_HOME first
	if xdgConfig := os.Getenv("XDG_CONFIG_HOME"); xdgConfig != "" {
		return xdgConfig
	}

	// Fall back to ~/.config on Unix-like systems
	if homeDir, err := os.UserHomeDir(); err == nil {
		return filepath.Join(homeDir, ".config")
	}

	return ""
}
