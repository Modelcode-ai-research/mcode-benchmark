package main

import (
	"path/filepath"
	"strings"
)

// LanguageType represents a programming language
type LanguageType int

const (
	Unknown LanguageType = iota
	Abap
	ABNF
	ActionScript
	Ada
	Agda
	Alex
	Alloy
	Apl
	Arduino
	ArkTS
	Arturo
	AsciiDoc
	Asn1
	Asp
	AspNet
	Assembly
	AssemblyGAS
	Astro
	Ats
	Autoconf
	Autoit
	AutoHotKey
	Automake
	AvaloniaXaml
	AWK
	Ballerina
	Bash
	Batch
	Bazel
	Bean
	Bicep
	Bitbake
	Bqn
	BrightScript
	C
	Cabal
	Cairo
	Cangjie
	Cassius
	Ceylon
	Chapel
	CHeader
	Cil
	Circom
	Clojure
	ClojureC
	ClojureScript
	CMake
	Cobol
	CodeQL
	CoffeeScript
	Cogent
	ColdFusion
	ColdFusionScript
	Coq
	Cpp
	CppHeader
	CppModule
	Crystal
	CSharp
	CShell
	Css
	Cuda
	Cue
	Cython
	D
	D2
	Daml
	Dart
	DeviceTree
	Dhall
	Dockerfile
	DotNetResource
	DreamMaker
	Dust
	Ebuild
	EdgeQL
	ESDL
	Edn
	Eighth
	Elisp
	Elixir
	Elm
	Elvish
	EmacsDevEnv
	Emojicode
	Erlang
	Factor
	FEN
	Fennel
	Fish
	FlatBuffers
	ForgeConfig
	Forth
	FortranLegacy
	FortranModern
	FreeMarker
	FSharp
	Fstar
	Futhark
	GDB
	GdScript
	Gherkin
	Gleam
	GlimmerJs
	GlimmerTs
	Glsl
	Gml
	Go
	Gohtml
	Graphql
	Groovy
	Gwion
	Haml
	Hamlet
	Happy
	Handlebars
	Haskell
	Haxe
	Hcl
	Headache
	Hex
	Hex0
	Hex1
	Hex2
	HiCad
	Hlsl
	HolyC
	Html
	Hy
	Idris
	Ini
	IntelHex
	Isabelle
	Jai
	Janet
	Java
	JavaScript
	Jinja2
	Jq
	JSLT
	Json
	Jsonnet
	Jsx
	Julia
	Julius
	Jupyter
	Just
	K
	KakouneScript
	Kaem
	Koka
	Kotlin
	Ksh
	Lalrpop
	KvLanguage
	Lean
	Hledger
	Less
	Lex
	Liquid
	LinguaFranca
	LinkerScript
	Lisp
	LiveScript
	LLVM
	Logtalk
	LolCode
	Lua
	Lucius
	M1Assembly
	M4
	Madlang
	Makefile
	Markdown
	Max
	Mdx
	Menhir
	Meson
	Metal
	Mint
	Mlatu
	Modelica
	ModuleDef
	Mojo
	MonkeyC
	MoonBit
	MoonScript
	MsBuild
	Mustache
	Nextflow
	Nim
	Nix
	NotQuitePerl
	NuGetConfig
	Nushell
	ObjectiveC
	ObjectiveCpp
	OCaml
	Odin
	OpenScad
	OpenPolicyAgent
	OpenCL
	OpenQasm
	OpenType
	Org
	Oz
	PacmanMakepkg
	Pan
	Pascal
	Perl
	Pest
	Phix
	Php
	PlantUml
	Po
	Poke
	Polly
	Pony
	PostCss
	PowerShell
	PRACTICE
	Processing
	Prolog
	PSL
	Protobuf
	Pug
	Puppet
	PureScript
	Pyret
	Python
	PRQL
	Q
	Qcl
	Qml
	R
	Racket
	Rakefile
	Raku
	Razor
	Redscript
	Renpy
	ReScript
	ReStructuredText
	Roc
	RON
	RPMSpecfile
	Ruby
	RubyHtml
	Rust
	Sass
	Scala
	Scheme
	Scons
	Sh
	ShaderLab
	SIL
	Slang
	Sml
	Smalltalk
	Snakemake
	Solidity
	SpecmanE
	Spice
	Sql
	Sqf
	SRecode
	Stan
	Stata
	Stratego
	Stylus
	Svelte
	Svg
	Swift
	Swig
	SystemVerilog
	Slint
	Tact
	Tcl
	Tera
	Templ
	Tex
	Text
	Thrift
	Toml
	Tsx
	Ttcn
	Twig
	TypeScript
	Typst
	Uiua
	UMPL
	Unison
	UnrealDeveloperMarkdown
	UnrealPlugin
	UnrealProject
	UnrealScript
	UnrealShader
	UnrealShaderHeader
	UrWeb
	UrWebProject
	Vala
	VB6
	VBScript
	Velocity
	Verilog
	VerilogArgsFile
	Vhdl
	Virgil
	VisualBasic
	VisualStudioProject
	VisualStudioSolution
	VimScript
	Vue
	WebAssembly
	WenYan
	WGSL
	Wolfram
	Xaml
	XcodeConfig
	Xml
	XSL
	Xtend
	Yaml
	ZenCode
	Zig
	Zokrates
	Zsh
	GdShader
)

// LanguageDefinition holds the definition of a language
type LanguageDefinition struct {
	Name                 string
	LineComment          []string
	MultiLineComments    [][2]string
	NestedComments       [][2]string
	Quotes               [][2]string
	VerbatimQuotes       [][2]string
	DocQuotes            [][2]string
	Extensions           []string
	Filenames            []string
	Shebangs             []string
	Env                  []string
	Nested               bool
	Literate             bool
	Blank                bool
	ImportantSyntax      []string
}

// languageTypeNames maps LanguageType to string name
var languageTypeNames = map[LanguageType]string{
	Unknown:               "Unknown",
	Abap:                  "ABAP",
	ABNF:                  "ABNF",
	ActionScript:          "ActionScript",
	Ada:                   "Ada",
	Agda:                  "Agda",
	Alex:                  "Alex",
	Alloy:                 "Alloy",
	Apl:                   "APL",
	Arduino:               "Arduino C++",
	ArkTS:                 "Ark TypeScript",
	Arturo:                "Arturo",
	AsciiDoc:              "AsciiDoc",
	Asn1:                  "ASN.1",
	Asp:                   "ASP",
	AspNet:                "ASP.NET",
	Assembly:              "Assembly",
	AssemblyGAS:           "GNU Style Assembly",
	Astro:                 "Astro",
	Ats:                   "ATS",
	Autoconf:              "Autoconf",
	Autoit:                "Autoit",
	AutoHotKey:            "AutoHotKey",
	Automake:              "Automake",
	AvaloniaXaml:          "AXAML",
	AWK:                   "AWK",
	Ballerina:             "Ballerina",
	Bash:                  "BASH",
	Batch:                 "Batch",
	Bazel:                 "Bazel",
	Bean:                  "Bean",
	Bicep:                 "Bicep",
	Bitbake:               "Bitbake",
	Bqn:                   "BQN",
	BrightScript:          "BrightScript",
	C:                     "C",
	Cabal:                 "Cabal",
	Cairo:                 "Cairo",
	Cangjie:               "Cangjie",
	Cassius:               "Cassius",
	Ceylon:                "Ceylon",
	Chapel:                "Chapel",
	CHeader:               "C Header",
	Cil:                   "CIL (SELinux)",
	Circom:                "Circom",
	Clojure:               "Clojure",
	ClojureC:              "ClojureC",
	ClojureScript:         "ClojureScript",
	CMake:                 "CMake",
	Cobol:                 "COBOL",
	CodeQL:                "CodeQL",
	CoffeeScript:          "CoffeeScript",
	Cogent:                "Cogent",
	ColdFusion:            "ColdFusion",
	ColdFusionScript:      "ColdFusion CFScript",
	Coq:                   "Coq",
	Cpp:                   "C++",
	CppHeader:             "C++ Header",
	CppModule:             "C++ Module",
	Crystal:               "Crystal",
	CSharp:                "C#",
	CShell:                "C Shell",
	Css:                   "CSS",
	Cuda:                  "CUDA",
	Cue:                   "CUE",
	Cython:                "Cython",
	D:                     "D",
	D2:                    "D2",
	Daml:                  "DAML",
	Dart:                  "Dart",
	DeviceTree:            "Device Tree",
	Dhall:                 "Dhall",
	Dockerfile:            "Dockerfile",
	DotNetResource:        ".NET Resource",
	DreamMaker:            "Dream Maker",
	Dust:                  "Dust.js",
	Ebuild:                "Ebuild",
	EdgeQL:                "EdgeQL",
	ESDL:                  "EdgeDB Schema Definition",
	Edn:                   "Edn",
	Eighth:                "8th",
	Elisp:                 "Emacs Lisp",
	Elixir:                "Elixir",
	Elm:                   "Elm",
	Elvish:                "Elvish",
	EmacsDevEnv:           "Emacs Dev Env",
	Emojicode:             "Emojicode",
	Erlang:                "Erlang",
	Factor:                "Factor",
	FEN:                   "FEN",
	Fennel:                "Fennel",
	Fish:                  "Fish",
	FlatBuffers:           "FlatBuffers Schema",
	ForgeConfig:           "Forge Config",
	Forth:                 "Forth",
	FortranLegacy:         "FORTRAN Legacy",
	FortranModern:         "FORTRAN Modern",
	FreeMarker:            "FreeMarker",
	FSharp:                "F#",
	Fstar:                 "F*",
	Futhark:               "Futhark",
	GDB:                   "GDB Script",
	GdScript:              "GDScript",
	Gherkin:               "Gherkin (Cucumber)",
	Gleam:                 "Gleam",
	GlimmerJs:             "Glimmer JS",
	GlimmerTs:             "Glimmer TS",
	Glsl:                  "GLSL",
	Gml:                   "Gml",
	Go:                    "Go",
	Gohtml:                "Go HTML",
	Graphql:               "GraphQL",
	Groovy:                "Groovy",
	Gwion:                 "Gwion",
	Haml:                  "Haml",
	Hamlet:                "Hamlet",
	Happy:                 "Happy",
	Handlebars:            "Handlebars",
	Haskell:               "Haskell",
	Haxe:                  "Haxe",
	Hcl:                   "HCL",
	Headache:              "Headache",
	Hex:                   "HEX",
	Hex0:                  "Hex0",
	Hex1:                  "Hex1",
	Hex2:                  "Hex2",
	HiCad:                 "HICAD",
	Hlsl:                  "HLSL",
	HolyC:                 "HolyC",
	Html:                  "HTML",
	Hy:                    "Hy",
	Idris:                 "Idris",
	Ini:                   "INI",
	IntelHex:              "Intel HEX",
	Isabelle:              "Isabelle",
	Jai:                   "JAI",
	Janet:                 "Janet",
	Java:                  "Java",
	JavaScript:            "JavaScript",
	Jinja2:                "Jinja2",
	Jq:                    "jq",
	JSLT:                  "JSLT",
	Json:                  "JSON",
	Jsonnet:               "Jsonnet",
	Jsx:                   "JSX",
	Julia:                 "Julia",
	Julius:                "Julius",
	Jupyter:               "Jupyter Notebooks",
	Just:                  "Just",
	K:                     "K",
	KakouneScript:         "Kakoune script",
	Kaem:                  "Kaem",
	Koka:                  "Koka",
	Kotlin:                "Kotlin",
	Ksh:                   "Korn shell",
	Lalrpop:               "LALRPOP",
	KvLanguage:            "KV Language",
	Lean:                  "Lean",
	Hledger:               "hledger",
	Less:                  "LESS",
	Lex:                   "Lex",
	Liquid:                "Liquid",
	LinguaFranca:          "Lingua Franca",
	LinkerScript:          "LD Script",
	Lisp:                  "Common Lisp",
	LiveScript:            "LiveScript",
	LLVM:                  "LLVM",
	Logtalk:               "Logtalk",
	LolCode:               "LOLCODE",
	Lua:                   "Lua",
	Lucius:                "Lucius",
	M1Assembly:            "M1 Assembly",
	M4:                    "M4",
	Madlang:               "Madlang",
	Makefile:              "Makefile",
	Markdown:              "Markdown",
	Max:                   "Max",
	Mdx:                   "MDX",
	Menhir:                "Menhir",
	Meson:                 "Meson",
	Metal:                 "Metal Shading Language",
	Mint:                  "Mint",
	Mlatu:                 "Mlatu",
	Modelica:              "Modelica",
	ModuleDef:             "Module-Definition",
	Mojo:                  "Mojo",
	MonkeyC:               "Monkey C",
	MoonBit:               "MoonBit",
	MoonScript:            "MoonScript",
	MsBuild:               "MSBuild",
	Mustache:              "Mustache",
	Nextflow:              "Nextflow",
	Nim:                   "Nim",
	Nix:                   "Nix",
	NotQuitePerl:          "Not Quite Perl",
	NuGetConfig:           "NuGet Config",
	Nushell:               "Nushell",
	ObjectiveC:            "Objective-C",
	ObjectiveCpp:          "Objective-C++",
	OCaml:                 "OCaml",
	Odin:                  "Odin",
	OpenScad:              "OpenSCAD",
	OpenPolicyAgent:       "Open Policy Agent",
	OpenCL:                "OpenCL",
	OpenQasm:              "OpenQASM",
	OpenType:              "OpenType Feature File",
	Org:                   "Org",
	Oz:                    "Oz",
	PacmanMakepkg:         "Pacman's makepkg",
	Pan:                   "Pan",
	Pascal:                "Pascal",
	Perl:                  "Perl",
	Pest:                  "Pest",
	Phix:                  "Phix",
	Php:                   "PHP",
	PlantUml:              "PlantUML",
	Po:                    "PO File",
	Poke:                  "Poke",
	Polly:                 "Polly",
	Pony:                  "Pony",
	PostCss:               "PostCSS",
	PowerShell:            "PowerShell",
	PRACTICE:              "Lauterbach PRACTICE Script",
	Processing:            "Processing",
	Prolog:                "Prolog",
	PSL:                   "PSL Assertion",
	Protobuf:              "Protocol Buffers",
	Pug:                   "Pug",
	Puppet:                "Puppet",
	PureScript:            "PureScript",
	Pyret:                 "Pyret",
	Python:                "Python",
	PRQL:                  "PRQL",
	Q:                     "Q",
	Qcl:                   "QCL",
	Qml:                   "QML",
	R:                     "R",
	Racket:                "Racket",
	Rakefile:              "Rakefile",
	Raku:                  "Raku",
	Razor:                 "Razor",
	Redscript:             "Redscript",
	Renpy:                 "Ren'Py",
	ReScript:              "ReScript",
	ReStructuredText:      "ReStructuredText",
	Roc:                   "Roc",
	RON:                   "Rusty Object Notation",
	RPMSpecfile:           "RPM Specfile",
	Ruby:                  "Ruby",
	RubyHtml:              "Ruby HTML",
	Rust:                  "Rust",
	Sass:                  "Sass",
	Scala:                 "Scala",
	Scheme:                "Scheme",
	Scons:                 "Scons",
	Sh:                    "Shell",
	ShaderLab:             "ShaderLab",
	SIL:                   "SIL",
	Slang:                 "Slang",
	Sml:                   "Standard ML (SML)",
	Smalltalk:             "Smalltalk",
	Snakemake:             "Snakemake",
	Solidity:              "Solidity",
	SpecmanE:              "Specman e",
	Spice:                 "Spice Netlist",
	Sql:                   "SQL",
	Sqf:                   "SQF",
	SRecode:               "SRecode Template",
	Stan:                  "Stan",
	Stata:                 "Stata",
	Stratego:              "Stratego/XT",
	Stylus:                "Stylus",
	Svelte:                "Svelte",
	Svg:                   "SVG",
	Swift:                 "Swift",
	Swig:                  "SWIG",
	SystemVerilog:         "SystemVerilog",
	Slint:                 "Slint",
	Tact:                  "Tact",
	Tcl:                   "TCL",
	Tera:                  "Tera",
	Templ:                 "Templ",
	Tex:                   "TeX",
	Text:                  "Plain Text",
	Thrift:                "Thrift",
	Toml:                  "TOML",
	Tsx:                   "TSX",
	Ttcn:                  "TTCN-3",
	Twig:                  "Twig",
	TypeScript:            "TypeScript",
	Typst:                 "Typst",
	Uiua:                  "Uiua",
	UMPL:                  "UMPL",
	Unison:                "Unison",
	UnrealDeveloperMarkdown: "Unreal Markdown",
	UnrealPlugin:          "Unreal Plugin",
	UnrealProject:         "Unreal Project",
	UnrealScript:          "Unreal Script",
	UnrealShader:          "Unreal Shader",
	UnrealShaderHeader:    "Unreal Shader Header",
	UrWeb:                 "Ur/Web",
	UrWebProject:          "Ur/Web Project",
	Vala:                  "Vala",
	VB6:                   "VB6/VBA",
	VBScript:              "VBScript",
	Velocity:              "Apache Velocity",
	Verilog:               "Verilog",
	VerilogArgsFile:       "Verilog Args File",
	Vhdl:                  "VHDL",
	Virgil:                "Virgil",
	VisualBasic:           "Visual Basic",
	VisualStudioProject:   "Visual Studio Project",
	VisualStudioSolution:  "Visual Studio Solution",
	VimScript:             "Vim Script",
	Vue:                   "Vue",
	WebAssembly:           "WebAssembly",
	WenYan:                "The WenYan Programming Language",
	WGSL:                  "WebGPU Shader Language",
	Wolfram:               "Wolfram",
	Xaml:                  "XAML",
	XcodeConfig:           "Xcode Config",
	Xml:                   "XML",
	XSL:                   "XSL",
	Xtend:                 "Xtend",
	Yaml:                  "YAML",
	ZenCode:               "ZenCode",
	Zig:                   "Zig",
	Zokrates:              "ZoKrates",
	Zsh:                   "Zsh",
	GdShader:              "GDShader",
}

// Name returns the display name of the language type
func (lt LanguageType) Name() string {
	if name, ok := languageTypeNames[lt]; ok {
		return name
	}
	return "Unknown"
}

// LanguageTypeFromName returns the LanguageType from a name string
func LanguageTypeFromName(name string) LanguageType {
	nameLower := strings.ToLower(name)
	for lt, n := range languageTypeNames {
		if strings.ToLower(n) == nameLower {
			return lt
		}
	}
	// Also check internal names
	for internalName, def := range languageDefinitions {
		if strings.ToLower(internalName) == nameLower || strings.ToLower(def.Name) == nameLower {
			return languageNameToType[internalName]
		}
	}
	return Unknown
}

// LanguageTypeFromPath determines the language type from a file path
func LanguageTypeFromPath(path string, config *Config) LanguageType {
	filename := strings.ToLower(filepath.Base(path))
	ext := strings.ToLower(strings.TrimPrefix(filepath.Ext(path), "."))

	// Check by filename first
	for name, def := range languageDefinitions {
		for _, fn := range def.Filenames {
			if strings.ToLower(fn) == filename {
				return languageNameToType[name]
			}
		}
	}

	// Check by extension
	for name, def := range languageDefinitions {
		for _, e := range def.Extensions {
			if e == ext {
				return languageNameToType[name]
			}
		}
	}

	return Unknown
}

// GetDefinition returns the language definition for this type
func (lt LanguageType) GetDefinition() *LanguageDefinition {
	for name, langType := range languageNameToType {
		if langType == lt {
			if def, ok := languageDefinitions[name]; ok {
				return def
			}
		}
	}
	return nil
}

// IsLiterate returns whether this is a literate programming language
func (lt LanguageType) IsLiterate() bool {
	def := lt.GetDefinition()
	return def != nil && def.Literate
}

// AllowsNested returns whether this language allows nested comments
func (lt LanguageType) AllowsNested() bool {
	def := lt.GetDefinition()
	return def != nil && def.Nested
}

// IsBlank returns whether this language should skip counting
func (lt LanguageType) IsBlank() bool {
	def := lt.GetDefinition()
	return def != nil && def.Blank
}

// languageNameToType maps internal names to LanguageType
var languageNameToType = map[string]LanguageType{
	"Abap": Abap,
	"ABNF": ABNF,
	"ActionScript": ActionScript,
	"Ada": Ada,
	"Agda": Agda,
	"Alex": Alex,
	"Alloy": Alloy,
	"Apl": Apl,
	"Arduino": Arduino,
	"ArkTS": ArkTS,
	"Arturo": Arturo,
	"AsciiDoc": AsciiDoc,
	"Asn1": Asn1,
	"Asp": Asp,
	"AspNet": AspNet,
	"Assembly": Assembly,
	"AssemblyGAS": AssemblyGAS,
	"Astro": Astro,
	"Ats": Ats,
	"Autoconf": Autoconf,
	"Autoit": Autoit,
	"AutoHotKey": AutoHotKey,
	"Automake": Automake,
	"AvaloniaXaml": AvaloniaXaml,
	"AWK": AWK,
	"Ballerina": Ballerina,
	"Bash": Bash,
	"Batch": Batch,
	"Bazel": Bazel,
	"Bean": Bean,
	"Bicep": Bicep,
	"Bitbake": Bitbake,
	"Bqn": Bqn,
	"BrightScript": BrightScript,
	"C": C,
	"Cabal": Cabal,
	"Cairo": Cairo,
	"Cangjie": Cangjie,
	"Cassius": Cassius,
	"Ceylon": Ceylon,
	"Chapel": Chapel,
	"CHeader": CHeader,
	"Cil": Cil,
	"Circom": Circom,
	"Clojure": Clojure,
	"ClojureC": ClojureC,
	"ClojureScript": ClojureScript,
	"CMake": CMake,
	"Cobol": Cobol,
	"CodeQL": CodeQL,
	"CoffeeScript": CoffeeScript,
	"Cogent": Cogent,
	"ColdFusion": ColdFusion,
	"ColdFusionScript": ColdFusionScript,
	"Coq": Coq,
	"Cpp": Cpp,
	"CppHeader": CppHeader,
	"CppModule": CppModule,
	"Crystal": Crystal,
	"CSharp": CSharp,
	"CShell": CShell,
	"Css": Css,
	"Cuda": Cuda,
	"Cue": Cue,
	"Cython": Cython,
	"D": D,
	"D2": D2,
	"Daml": Daml,
	"Dart": Dart,
	"DeviceTree": DeviceTree,
	"Dhall": Dhall,
	"Dockerfile": Dockerfile,
	"DotNetResource": DotNetResource,
	"DreamMaker": DreamMaker,
	"Dust": Dust,
	"Ebuild": Ebuild,
	"EdgeQL": EdgeQL,
	"ESDL": ESDL,
	"Edn": Edn,
	"Eighth": Eighth,
	"Elisp": Elisp,
	"Elixir": Elixir,
	"Elm": Elm,
	"Elvish": Elvish,
	"EmacsDevEnv": EmacsDevEnv,
	"Emojicode": Emojicode,
	"Erlang": Erlang,
	"Factor": Factor,
	"FEN": FEN,
	"Fennel": Fennel,
	"Fish": Fish,
	"FlatBuffers": FlatBuffers,
	"ForgeConfig": ForgeConfig,
	"Forth": Forth,
	"FortranLegacy": FortranLegacy,
	"FortranModern": FortranModern,
	"FreeMarker": FreeMarker,
	"FSharp": FSharp,
	"Fstar": Fstar,
	"Futhark": Futhark,
	"GDB": GDB,
	"GdScript": GdScript,
	"Gherkin": Gherkin,
	"Gleam": Gleam,
	"GlimmerJs": GlimmerJs,
	"GlimmerTs": GlimmerTs,
	"Glsl": Glsl,
	"Gml": Gml,
	"Go": Go,
	"Gohtml": Gohtml,
	"Graphql": Graphql,
	"Groovy": Groovy,
	"Gwion": Gwion,
	"Haml": Haml,
	"Hamlet": Hamlet,
	"Happy": Happy,
	"Handlebars": Handlebars,
	"Haskell": Haskell,
	"Haxe": Haxe,
	"Hcl": Hcl,
	"Headache": Headache,
	"Hex": Hex,
	"Hex0": Hex0,
	"Hex1": Hex1,
	"Hex2": Hex2,
	"HiCad": HiCad,
	"Hlsl": Hlsl,
	"HolyC": HolyC,
	"Html": Html,
	"Hy": Hy,
	"Idris": Idris,
	"Ini": Ini,
	"IntelHex": IntelHex,
	"Isabelle": Isabelle,
	"Jai": Jai,
	"Janet": Janet,
	"Java": Java,
	"JavaScript": JavaScript,
	"Jinja2": Jinja2,
	"Jq": Jq,
	"JSLT": JSLT,
	"Json": Json,
	"Jsonnet": Jsonnet,
	"Jsx": Jsx,
	"Julia": Julia,
	"Julius": Julius,
	"Jupyter": Jupyter,
	"Just": Just,
	"K": K,
	"KakouneScript": KakouneScript,
	"Kaem": Kaem,
	"Koka": Koka,
	"Kotlin": Kotlin,
	"Ksh": Ksh,
	"Lalrpop": Lalrpop,
	"KvLanguage": KvLanguage,
	"Lean": Lean,
	"Hledger": Hledger,
	"Less": Less,
	"Lex": Lex,
	"Liquid": Liquid,
	"LinguaFranca": LinguaFranca,
	"LinkerScript": LinkerScript,
	"Lisp": Lisp,
	"LiveScript": LiveScript,
	"LLVM": LLVM,
	"Logtalk": Logtalk,
	"LolCode": LolCode,
	"Lua": Lua,
	"Lucius": Lucius,
	"M1Assembly": M1Assembly,
	"M4": M4,
	"Madlang": Madlang,
	"Makefile": Makefile,
	"Markdown": Markdown,
	"Max": Max,
	"Mdx": Mdx,
	"Menhir": Menhir,
	"Meson": Meson,
	"Metal": Metal,
	"Mint": Mint,
	"Mlatu": Mlatu,
	"Modelica": Modelica,
	"ModuleDef": ModuleDef,
	"Mojo": Mojo,
	"MonkeyC": MonkeyC,
	"MoonBit": MoonBit,
	"MoonScript": MoonScript,
	"MsBuild": MsBuild,
	"Mustache": Mustache,
	"Nextflow": Nextflow,
	"Nim": Nim,
	"Nix": Nix,
	"NotQuitePerl": NotQuitePerl,
	"NuGetConfig": NuGetConfig,
	"Nushell": Nushell,
	"ObjectiveC": ObjectiveC,
	"ObjectiveCpp": ObjectiveCpp,
	"OCaml": OCaml,
	"Odin": Odin,
	"OpenScad": OpenScad,
	"OpenPolicyAgent": OpenPolicyAgent,
	"OpenCL": OpenCL,
	"OpenQasm": OpenQasm,
	"OpenType": OpenType,
	"Org": Org,
	"Oz": Oz,
	"PacmanMakepkg": PacmanMakepkg,
	"Pan": Pan,
	"Pascal": Pascal,
	"Perl": Perl,
	"Pest": Pest,
	"Phix": Phix,
	"Php": Php,
	"PlantUml": PlantUml,
	"Po": Po,
	"Poke": Poke,
	"Polly": Polly,
	"Pony": Pony,
	"PostCss": PostCss,
	"PowerShell": PowerShell,
	"PRACTICE": PRACTICE,
	"Processing": Processing,
	"Prolog": Prolog,
	"PSL": PSL,
	"Protobuf": Protobuf,
	"Pug": Pug,
	"Puppet": Puppet,
	"PureScript": PureScript,
	"Pyret": Pyret,
	"Python": Python,
	"PRQL": PRQL,
	"Q": Q,
	"Qcl": Qcl,
	"Qml": Qml,
	"R": R,
	"Racket": Racket,
	"Rakefile": Rakefile,
	"Raku": Raku,
	"Razor": Razor,
	"Redscript": Redscript,
	"Renpy": Renpy,
	"ReScript": ReScript,
	"ReStructuredText": ReStructuredText,
	"Roc": Roc,
	"RON": RON,
	"RPMSpecfile": RPMSpecfile,
	"Ruby": Ruby,
	"RubyHtml": RubyHtml,
	"Rust": Rust,
	"Sass": Sass,
	"Scala": Scala,
	"Scheme": Scheme,
	"Scons": Scons,
	"Sh": Sh,
	"ShaderLab": ShaderLab,
	"SIL": SIL,
	"Slang": Slang,
	"Sml": Sml,
	"Smalltalk": Smalltalk,
	"Snakemake": Snakemake,
	"Solidity": Solidity,
	"SpecmanE": SpecmanE,
	"Spice": Spice,
	"Sql": Sql,
	"Sqf": Sqf,
	"SRecode": SRecode,
	"Stan": Stan,
	"Stata": Stata,
	"Stratego": Stratego,
	"Stylus": Stylus,
	"Svelte": Svelte,
	"Svg": Svg,
	"Swift": Swift,
	"Swig": Swig,
	"SystemVerilog": SystemVerilog,
	"Slint": Slint,
	"Tact": Tact,
	"Tcl": Tcl,
	"Tera": Tera,
	"Templ": Templ,
	"Tex": Tex,
	"Text": Text,
	"Thrift": Thrift,
	"Toml": Toml,
	"Tsx": Tsx,
	"Ttcn": Ttcn,
	"Twig": Twig,
	"TypeScript": TypeScript,
	"Typst": Typst,
	"Uiua": Uiua,
	"UMPL": UMPL,
	"Unison": Unison,
	"UnrealDeveloperMarkdown": UnrealDeveloperMarkdown,
	"UnrealPlugin": UnrealPlugin,
	"UnrealProject": UnrealProject,
	"UnrealScript": UnrealScript,
	"UnrealShader": UnrealShader,
	"UnrealShaderHeader": UnrealShaderHeader,
	"UrWeb": UrWeb,
	"UrWebProject": UrWebProject,
	"Vala": Vala,
	"VB6": VB6,
	"VBScript": VBScript,
	"Velocity": Velocity,
	"Verilog": Verilog,
	"VerilogArgsFile": VerilogArgsFile,
	"Vhdl": Vhdl,
	"Virgil": Virgil,
	"VisualBasic": VisualBasic,
	"VisualStudioProject": VisualStudioProject,
	"VisualStudioSolution": VisualStudioSolution,
	"VimScript": VimScript,
	"Vue": Vue,
	"WebAssembly": WebAssembly,
	"WenYan": WenYan,
	"WGSL": WGSL,
	"Wolfram": Wolfram,
	"Xaml": Xaml,
	"XcodeConfig": XcodeConfig,
	"Xml": Xml,
	"XSL": XSL,
	"Xtend": Xtend,
	"Yaml": Yaml,
	"ZenCode": ZenCode,
	"Zig": Zig,
	"Zokrates": Zokrates,
	"Zsh": Zsh,
	"GdShader": GdShader,
}
