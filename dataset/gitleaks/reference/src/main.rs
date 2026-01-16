use anyhow::{Context, Result};
use clap::{Parser, Subcommand};
use regex::Regex;
use serde::{Deserialize, Serialize};
use std::fs;
use std::path::{Path, PathBuf};
use std::process;
use walkdir::WalkDir;

const VERSION: &str = "1.0.0";

#[derive(Parser)]
#[command(name = "gitleaks")]
#[command(about = "Gitleaks - Secret detection tool", long_about = None)]
struct Cli {
    #[command(subcommand)]
    command: Option<Commands>,
}

#[derive(Subcommand)]
enum Commands {
    /// Scan a directory for secrets
    #[command(alias = "file")]
    Dir {
        /// Path to scan
        path: PathBuf,

        /// Report format (only json supported)
        #[arg(long, default_value = "json")]
        report_format: String,

        /// Report output path (use '-' for stdout)
        #[arg(long)]
        report_path: Option<String>,
    },
    /// Print version information
    Version,
}

#[derive(Debug, Serialize, Deserialize)]
struct Finding {
    #[serde(rename = "RuleID")]
    rule_id: String,

    #[serde(rename = "Description")]
    description: String,

    #[serde(rename = "Secret")]
    secret: String,

    #[serde(rename = "File")]
    file: String,

    #[serde(rename = "StartLine")]
    start_line: usize,

    #[serde(rename = "EndLine")]
    end_line: usize,

    #[serde(rename = "StartColumn")]
    start_column: usize,

    #[serde(rename = "EndColumn")]
    end_column: usize,
}

struct Detector {
    aws_pattern: Regex,
}

impl Detector {
    fn new() -> Self {
        Self {
            aws_pattern: Regex::new(r"AKIA[0-9A-Z]{16}").expect("Invalid regex pattern"),
        }
    }

    fn scan_directory(&self, path: &Path) -> Result<Vec<Finding>> {
        let mut findings = Vec::new();

        for entry in WalkDir::new(path)
            .follow_links(false)
            .into_iter()
            .filter_map(|e| e.ok())
        {
            if entry.file_type().is_file() {
                if let Ok(content) = fs::read_to_string(entry.path()) {
                    let file_path = entry.path().to_string_lossy().to_string();
                    findings.extend(self.scan_content(&content, &file_path));
                }
            }
        }

        Ok(findings)
    }

    fn scan_content(&self, content: &str, file_path: &str) -> Vec<Finding> {
        let mut findings = Vec::new();

        for (line_num, line) in content.lines().enumerate() {
            let line_number = line_num + 1; // Lines are 1-indexed

            for mat in self.aws_pattern.find_iter(line) {
                let start_col = mat.start() + 1; // Columns are 1-indexed
                let end_col = mat.end();
                let secret = mat.as_str().to_string();

                findings.push(Finding {
                    rule_id: "aws-access-token".to_string(),
                    description: "AWS Access Key".to_string(),
                    secret,
                    file: file_path.to_string(),
                    start_line: line_number,
                    end_line: line_number,
                    start_column: start_col,
                    end_column: end_col,
                });
            }
        }

        findings
    }
}

fn write_report(findings: &[Finding], report_path: Option<&str>) -> Result<()> {
    let json = serde_json::to_string_pretty(findings)
        .context("Failed to serialize findings to JSON")?;

    match report_path {
        Some("-") | None => {
            // Write to stdout
            println!("{}", json);
        }
        Some(path) => {
            // Write to file
            fs::write(path, json)
                .with_context(|| format!("Failed to write report to {}", path))?;
        }
    }

    Ok(())
}

fn main() {
    let cli = Cli::parse();

    match cli.command {
        Some(Commands::Version) => {
            println!("gitleaks {}", VERSION);
            process::exit(0);
        }
        Some(Commands::Dir {
            path,
            report_format,
            report_path,
        }) => {
            if report_format != "json" {
                eprintln!("Error: Only 'json' report format is supported");
                process::exit(1);
            }

            let detector = Detector::new();

            match detector.scan_directory(&path) {
                Ok(findings) => {
                    let has_findings = !findings.is_empty();

                    // Write report
                    if let Err(e) = write_report(&findings, report_path.as_deref()) {
                        eprintln!("Error writing report: {}", e);
                        process::exit(1);
                    }

                    // Exit with appropriate code
                    if has_findings {
                        process::exit(1);
                    } else {
                        process::exit(0);
                    }
                }
                Err(e) => {
                    eprintln!("Error scanning directory: {}", e);
                    process::exit(1);
                }
            }
        }
        None => {
            // No command provided, show help
            println!("gitleaks {}", VERSION);
            println!("\nUSAGE:");
            println!("    gitleaks <COMMAND>");
            println!("\nCOMMANDS:");
            println!("    dir        Scan a directory for secrets");
            println!("    version    Print version information");
            println!("    help       Print this message or the help of the given subcommand(s)");
            println!("\nOPTIONS:");
            println!("    -h, --help    Print help information");
            process::exit(0);
        }
    };
}
