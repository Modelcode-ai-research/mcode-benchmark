// Context - Global application state and orchestration

use crate::cli::CLI2;
use crate::columns::Column;
use crate::commands::{Command, CommandFactory};
use crate::config::Configuration;
use crate::task::Task;
use crate::tdb::TDB2;
use std::collections::{HashMap, HashSet};
use std::io::{self, IsTerminal, Write};
use std::path::PathBuf;
use std::time::Instant;

pub const VERSION: &str = "3.0.0";
pub const PACKAGE: &str = "task";

pub struct Context {
    pub cli: CLI2,
    pub home_dir: String,
    pub rc_file: PathBuf,
    pub data_dir: PathBuf,
    pub config: Configuration,
    pub tdb2: TDB2,
    pub commands: HashMap<String, Box<dyn Command>>,
    pub columns: HashMap<String, Box<dyn Column>>,

    pub determine_color_use: bool,
    pub use_color: bool,
    pub verbosity_legacy: bool,
    pub verbosity: HashSet<String>,

    pub headers: Vec<String>,
    pub footnotes: Vec<String>,
    pub errors: Vec<String>,
    pub debug_messages: Vec<String>,

    pub terminal_width: i32,
    pub terminal_height: i32,

    // Timing
    timer_start: Instant,
    pub time_total_us: i64,
    pub time_init_us: i64,
    pub time_load_us: i64,
    pub time_gc_us: i64,
    pub time_filter_us: i64,
    pub time_commit_us: i64,
    pub time_sort_us: i64,
    pub time_render_us: i64,
    pub time_hooks_us: i64,

    // Current task for DOM references
    pub current_task: Option<Task>,
}

impl Context {
    pub fn new() -> Result<Self, String> {
        let home_dir = std::env::var("HOME").unwrap_or_else(|_| ".".to_string());

        Ok(Context {
            cli: CLI2::new(),
            home_dir: home_dir.clone(),
            rc_file: PathBuf::from(format!("{}/.taskrc", home_dir)),
            data_dir: PathBuf::from(format!("{}/.task", home_dir)),
            config: Configuration::new(),
            tdb2: TDB2::new(),
            commands: HashMap::new(),
            columns: HashMap::new(),
            determine_color_use: true,
            use_color: true,
            verbosity_legacy: false,
            verbosity: HashSet::new(),
            headers: Vec::new(),
            footnotes: Vec::new(),
            errors: Vec::new(),
            debug_messages: Vec::new(),
            terminal_width: 0,
            terminal_height: 0,
            timer_start: Instant::now(),
            time_total_us: 0,
            time_init_us: 0,
            time_load_us: 0,
            time_gc_us: 0,
            time_filter_us: 0,
            time_commit_us: 0,
            time_sort_us: 0,
            time_render_us: 0,
            time_hooks_us: 0,
            current_task: None,
        })
    }

    pub fn initialize(&mut self, args: &[String]) -> Result<i32, String> {
        self.timer_start = Instant::now();

        // [1] Load configuration file
        self.load_config(args)?;

        // [2] Locate data directory
        self.setup_data_dir(args)?;

        // [3] Instantiate commands
        self.commands = CommandFactory::create_all();
        for (name, _) in &self.commands {
            self.cli.entity("cmd", name);
        }

        // [4] Instantiate columns
        self.setup_columns();

        // [5] Register modifiers and operators
        self.register_entities();

        // [6] Static initialization
        self.static_initialization();

        // [7] Parse command line
        for arg in args {
            self.cli.add(arg);
        }
        self.cli.analyze();

        // [7.5] Open replica
        let create_if_missing = !self.config.get_boolean("exit.on.missing.db");
        let command = self.cli.get_command(true);

        // Determine if we need read-write access
        let read_write = if let Some(cmd) = self.commands.get(command) {
            !cmd.read_only()
                || (self.config.get_boolean("gc")
                    && (cmd.needs_gc() || cmd.needs_recur_update()))
        } else {
            false
        };

        self.tdb2
            .open_replica(&self.data_dir, create_if_missing, read_write)?;

        self.time_init_us = self.timer_start.elapsed().as_micros() as i64;
        Ok(0)
    }

    fn load_config(&mut self, args: &[String]) -> Result<(), String> {
        // Check for XDG config
        if !self.rc_file.exists() {
            let xdg_config_home = std::env::var("XDG_CONFIG_HOME")
                .unwrap_or_else(|_| format!("{}/.config", self.home_dir));
            let xdg_rc = PathBuf::from(format!("{}/task/taskrc", xdg_config_home));
            if xdg_rc.exists() {
                self.rc_file = xdg_rc;
            }
        }

        // Check for TASKRC environment variable
        if let Ok(taskrc) = std::env::var("TASKRC") {
            self.rc_file = PathBuf::from(taskrc);
        }

        // Check for rc: override on command line
        if let Some(rc_override) = CLI2::get_override(args) {
            self.rc_file = PathBuf::from(rc_override);
        }

        // Load configuration
        self.config.load(&self.rc_file)?;

        // Apply command line overrides
        self.cli.apply_overrides(args, &mut HashMap::new());

        Ok(())
    }

    fn setup_data_dir(&mut self, args: &[String]) -> Result<(), String> {
        // Get data location from config
        let data_location = self.config.get("data.location");
        if !data_location.is_empty() {
            self.data_dir = PathBuf::from(shellexpand::tilde(&data_location).to_string());
        }

        // Check for TASKDATA environment variable
        if let Ok(taskdata) = std::env::var("TASKDATA") {
            self.data_dir = PathBuf::from(taskdata);
        }

        // Check for rc.data.location: override on command line
        if let Some(data_override) = CLI2::get_data_location(args) {
            self.data_dir = PathBuf::from(data_override);
        }

        // Expand ~ in path
        if let Some(path_str) = self.data_dir.to_str() {
            self.data_dir = PathBuf::from(shellexpand::tilde(path_str).to_string());
        }

        Ok(())
    }

    fn setup_columns(&mut self) {
        use crate::columns::*;

        // Register all column types
        self.columns.insert("id".to_string(), Box::new(ColId::new()));
        self.columns.insert("uuid".to_string(), Box::new(ColUuid::new()));
        self.columns.insert("status".to_string(), Box::new(ColStatus::new()));
        self.columns.insert("description".to_string(), Box::new(ColDescription::new()));
        self.columns.insert("project".to_string(), Box::new(ColProject::new()));
        self.columns.insert("priority".to_string(), Box::new(ColPriority::new()));
        self.columns.insert("due".to_string(), Box::new(ColDue::new()));
        self.columns.insert("entry".to_string(), Box::new(ColEntry::new()));
        self.columns.insert("start".to_string(), Box::new(ColStart::new()));
        self.columns.insert("end".to_string(), Box::new(ColEnd::new()));
        self.columns.insert("modified".to_string(), Box::new(ColModified::new()));
        self.columns.insert("scheduled".to_string(), Box::new(ColScheduled::new()));
        self.columns.insert("wait".to_string(), Box::new(ColWait::new()));
        self.columns.insert("until".to_string(), Box::new(ColUntil::new()));
        self.columns.insert("recur".to_string(), Box::new(ColRecur::new()));
        self.columns.insert("tags".to_string(), Box::new(ColTags::new()));
        self.columns.insert("depends".to_string(), Box::new(ColDepends::new()));
        self.columns.insert("urgency".to_string(), Box::new(ColUrgency::new()));
        self.columns.insert("parent".to_string(), Box::new(ColParent::new()));

        // Register column entities
        for (name, _) in &self.columns {
            self.cli.entity("attribute", name);
        }

        self.cli.entity("pseudo", "limit");
    }

    fn register_entities(&mut self) {
        // Modifiers
        let modifiers = [
            "before", "under", "below", "after", "over", "above", "by", "none", "any", "is",
            "equals", "isnt", "not", "has", "contains", "hasnt", "startswith", "left", "endswith",
            "right", "word", "noword",
        ];
        for modifier in &modifiers {
            self.cli.entity("modifier", modifier);
        }

        // Operators
        let operators = [
            "and", "or", "xor", "not", "<", "<=", "=", "==", "!=", "!==", ">=", ">", "~", "!~",
            "(", ")", "+", "-", "*", "/", "%",
        ];
        for op in &operators {
            self.cli.entity("operator", op);
        }
    }

    fn static_initialization(&mut self) {
        // Update CLI minimum match length
        let min_len = self.config.get_integer("abbreviation.minimum") as usize;
        *crate::cli::MINIMUM_MATCH_LENGTH.write().unwrap() = min_len;
        *crate::lexer::MINIMUM_MATCH_LENGTH.write().unwrap() = min_len;

        // Update task defaults
        *crate::task::DEFAULT_PROJECT.write().unwrap() = self.config.get("default.project");
        *crate::task::DEFAULT_DUE.write().unwrap() = self.config.get("default.due");
        *crate::task::DEFAULT_SCHEDULED.write().unwrap() = self.config.get("default.scheduled");

        // Update search settings
        *crate::task::SEARCH_CASE_SENSITIVE.write().unwrap() =
            self.config.get_boolean("search.case.sensitive");
        *crate::task::REGEX_ENABLED.write().unwrap() = self.config.get_boolean("regex");

        // Update datetime settings
        *crate::datetime::DATE_FORMAT.write().unwrap() = self.config.get("dateformat");
        *crate::datetime::ISO_ENABLED.write().unwrap() = self.config.get_boolean("date.iso");

        let weekstart = self.config.get("weekstart").to_lowercase();
        *crate::datetime::WEEKSTART.write().unwrap() = if weekstart == "monday" { 1 } else { 0 };

        // Update urgency coefficients
        *crate::task::URGENCY_PROJECT_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.project.coefficient") as f32;
        *crate::task::URGENCY_ACTIVE_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.active.coefficient") as f32;
        *crate::task::URGENCY_SCHEDULED_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.scheduled.coefficient") as f32;
        *crate::task::URGENCY_WAITING_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.waiting.coefficient") as f32;
        *crate::task::URGENCY_BLOCKED_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.blocked.coefficient") as f32;
        *crate::task::URGENCY_ANNOTATIONS_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.annotations.coefficient") as f32;
        *crate::task::URGENCY_TAGS_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.tags.coefficient") as f32;
        *crate::task::URGENCY_DUE_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.due.coefficient") as f32;
        *crate::task::URGENCY_BLOCKING_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.blocking.coefficient") as f32;
        *crate::task::URGENCY_AGE_COEFFICIENT.write().unwrap() =
            self.config.get_real("urgency.age.coefficient") as f32;
        *crate::task::URGENCY_AGE_MAX.write().unwrap() =
            self.config.get_real("urgency.age.max") as f32;

        // Load aliases
        for (key, value) in self.config.iter() {
            if key.starts_with("alias.") {
                let alias_name = &key[6..];
                self.cli.alias(alias_name, value);
            }
        }

        // Update verbosity
        self.update_verbosity();
    }

    fn update_verbosity(&mut self) {
        let verbose_str = self.config.get("verbose");
        self.verbosity_legacy = self.config.get_boolean("verbose");

        for token in verbose_str.split(',') {
            let token = token.trim();
            if !token.is_empty() {
                self.verbosity.insert(token.to_string());
            }
        }

        // Some flags imply footnote verbosity
        let implies_footnote = ["affected", "new-id", "new-uuid", "project", "override", "recur"];
        if !self.verbosity.contains("footnote") {
            for flag in &implies_footnote {
                if self.verbosity.contains(*flag) {
                    self.verbosity.insert("footnote".to_string());
                    break;
                }
            }
        }

        // Some flags imply header verbosity
        if !self.verbosity.contains("header") {
            if self.verbosity.contains("default") {
                self.verbosity.insert("header".to_string());
            }
        }
    }

    pub fn run(&mut self) -> Result<i32, String> {
        let mut output = String::new();
        let rc = self.dispatch(&mut output)?;

        // Pre-calculate color setting
        let use_color = self.color();
        let verbose_header = self.verbose("header");
        let verbose_footnote = self.verbose("footnote");
        let debug_enabled = self.config.get_boolean("debug");

        // Output debug messages
        if debug_enabled {
            for msg in &self.debug_messages {
                if use_color {
                    eprintln!("\x1b[34m{}\x1b[0m", msg);
                } else {
                    eprintln!("{}", msg);
                }
            }
        }

        // Output headers
        if verbose_header {
            for header in &self.headers {
                if use_color {
                    eprintln!("\x1b[33m{}\x1b[0m", header);
                } else {
                    eprintln!("{}", header);
                }
            }
        }

        // Output main content
        print!("{}", output);
        io::stdout().flush().ok();

        // Output footnotes
        if verbose_footnote {
            for footnote in &self.footnotes {
                if use_color {
                    eprintln!("\x1b[33m{}\x1b[0m", footnote);
                } else {
                    eprintln!("{}", footnote);
                }
            }
        }

        // Output errors
        for error in &self.errors {
            if use_color {
                eprintln!("\x1b[31m{}\x1b[0m", error);
            } else {
                eprintln!("{}", error);
            }
        }

        Ok(rc)
    }

    pub fn dispatch(&mut self, output: &mut String) -> Result<i32, String> {
        let command = self.cli.get_command(true).to_string();

        if command.is_empty() {
            // No command - run default (help or list)
            return self.execute_command("help", output);
        }

        // GC if needed
        let needs_gc = self.commands.get(&command).map(|c| c.needs_gc()).unwrap_or(false);
        if needs_gc && self.config.get_boolean("gc") {
            self.tdb2.gc()?;
        }

        // Check for custom report
        let report_columns = self.config.get(&format!("report.{}.columns", command));
        if !report_columns.is_empty() {
            // It's a custom report
            return self.execute_custom_report(&command, output);
        }

        // Execute the command
        self.execute_command(&command, output)
    }

    fn execute_command(&mut self, name: &str, output: &mut String) -> Result<i32, String> {
        // Take the command out temporarily to avoid borrow issues
        if let Some(cmd) = self.commands.remove(name) {
            let result = cmd.execute(self, output);
            self.commands.insert(name.to_string(), cmd);
            result
        } else {
            Err(format!("Unknown command: {}", name))
        }
    }

    fn execute_custom_report(&mut self, report_name: &str, output: &mut String) -> Result<i32, String> {
        // Get report configuration
        let columns_str = self.config.get(&format!("report.{}.columns", report_name));
        let labels_str = self.config.get(&format!("report.{}.labels", report_name));
        let filter_str = self.config.get(&format!("report.{}.filter", report_name));
        let sort_str = self.config.get(&format!("report.{}.sort", report_name));

        // Parse columns
        let columns: Vec<&str> = columns_str.split(',').map(|s| s.trim()).collect();
        let labels: Vec<&str> = labels_str.split(',').map(|s| s.trim()).collect();

        // Get tasks
        let mut tasks = self.tdb2.pending_tasks();

        // Apply filter (simplified)
        if !filter_str.is_empty() {
            // Parse and apply filter
            // For now, apply basic status filter
            if filter_str.contains("status:pending") {
                tasks.retain(|t| t.get_status() == crate::task::Status::Pending);
            }
            if filter_str.contains("-WAITING") {
                tasks.retain(|t| !t.is_waiting());
            }
        }

        // Sort tasks (simplified - by urgency descending)
        tasks.sort_by(|a, b| {
            let mut a_clone = a.clone();
            let mut b_clone = b.clone();
            b_clone
                .urgency()
                .partial_cmp(&a_clone.urgency())
                .unwrap_or(std::cmp::Ordering::Equal)
        });

        // Render table
        let table = crate::table::Table::render_report(self, &tasks, &columns, &labels);
        *output = table;

        // Add task count
        if self.verbose("affected") {
            self.footnote(&format!("{} task{}", tasks.len(), if tasks.len() == 1 { "" } else { "s" }));
        }

        Ok(0)
    }

    pub fn get_width(&mut self) -> i32 {
        if self.terminal_width > 0 {
            return self.terminal_width;
        }

        let default_width = self.config.get_integer("defaultwidth") as i32;

        if default_width == 0 {
            return 65536; // "infinity"
        }

        if self.config.get_boolean("detection") {
            if let Some((w, h)) = term_size::dimensions() {
                self.terminal_width = w as i32;
                self.terminal_height = h as i32;
            }
        }

        if self.terminal_width == 0 {
            self.terminal_width = default_width;
        }

        if self.config.get_boolean("avoidlastcolumn") {
            self.terminal_width -= 1;
        }

        self.terminal_width
    }

    pub fn get_height(&mut self) -> i32 {
        if self.terminal_height > 0 {
            return self.terminal_height;
        }

        let default_height = self.config.get_integer("defaultheight") as i32;

        if default_height == 0 {
            return 65536; // "infinity"
        }

        if self.config.get_boolean("detection") {
            if let Some((w, h)) = term_size::dimensions() {
                self.terminal_width = w as i32;
                self.terminal_height = h as i32;
            }
        }

        if self.terminal_height == 0 {
            self.terminal_height = default_height;
        }

        self.terminal_height
    }

    pub fn color(&mut self) -> bool {
        if self.determine_color_use {
            self.use_color = self.config.get_boolean("color");

            // Only TTYs support color
            if !std::io::stdout().is_terminal() {
                self.use_color = false;
            }

            // Force color override
            if self.config.get_boolean("_forcecolor") {
                self.use_color = true;
            }

            self.determine_color_use = false;
        }

        self.use_color
    }

    pub fn verbose(&self, token: &str) -> bool {
        if self.verbosity_legacy {
            return true;
        }

        if self.verbosity.len() == 1 && self.verbosity.contains("nothing") {
            return false;
        }

        self.verbosity.contains(token)
    }

    pub fn header(&mut self, message: &str) {
        if !message.is_empty() && !self.headers.contains(&message.to_string()) {
            self.headers.push(message.to_string());
        }
    }

    pub fn footnote(&mut self, message: &str) {
        if !message.is_empty() && !self.footnotes.contains(&message.to_string()) {
            self.footnotes.push(message.to_string());
        }
    }

    pub fn error(&mut self, message: &str) {
        if !message.is_empty() && !self.errors.contains(&message.to_string()) {
            self.errors.push(message.to_string());
        }
    }

    pub fn debug(&mut self, message: &str) {
        if !message.is_empty() {
            self.debug_messages.push(message.to_string());
        }
    }

    pub fn get_columns(&self) -> Vec<String> {
        self.columns.keys().cloned().collect()
    }

    pub fn get_limits(&self) -> (i32, i32) {
        let limit = self.config.get("limit");
        if limit.is_empty() {
            return (0, 0);
        }

        if limit == "page" {
            let mut ctx = Context::new().unwrap();
            (0, ctx.get_height())
        } else {
            (limit.parse().unwrap_or(0), 0)
        }
    }

    pub fn filter_tasks(&self, tasks: Vec<Task>) -> Vec<Task> {
        // Get filter from CLI
        let filter_args = self.cli.get_filter();
        if filter_args.is_empty() {
            return tasks;
        }

        // Build filter string
        let filter_str: String = filter_args
            .iter()
            .map(|arg| arg.raw.clone())
            .collect::<Vec<_>>()
            .join(" ");

        // Parse filter
        match crate::filter::Filter::parse(&filter_str) {
            Ok(filter) => tasks.into_iter().filter(|t| filter.matches(t)).collect(),
            Err(_) => tasks,
        }
    }
}

// Shell expansion helper
mod shellexpand {
    pub fn tilde(path: &str) -> std::borrow::Cow<str> {
        if path.starts_with("~/") {
            if let Ok(home) = std::env::var("HOME") {
                return std::borrow::Cow::Owned(format!("{}{}", home, &path[1..]));
            }
        }
        std::borrow::Cow::Borrowed(path)
    }
}

// Terminal size helper
mod term_size {
    #[cfg(unix)]
    use std::os::raw::{c_int, c_ulong, c_ushort};

    #[cfg(unix)]
    const STDOUT_FILENO: c_int = 1;

    #[cfg(all(unix, target_os = "linux"))]
    const TIOCGWINSZ: c_ulong = 0x5413;
    #[cfg(all(unix, target_os = "macos"))]
    const TIOCGWINSZ: c_ulong = 0x40087468;
    #[cfg(all(unix, not(any(target_os = "linux", target_os = "macos"))))]
    const TIOCGWINSZ: c_ulong = 0x5413;

    #[cfg(unix)]
    #[repr(C)]
    struct winsize {
        ws_row: c_ushort,
        ws_col: c_ushort,
        ws_xpixel: c_ushort,
        ws_ypixel: c_ushort,
    }

    #[cfg(unix)]
    extern "C" {
        fn ioctl(fd: c_int, request: c_ulong, ...) -> c_int;
    }

    pub fn dimensions() -> Option<(usize, usize)> {
        #[cfg(unix)]
        {
            use std::mem::zeroed;
            unsafe {
                let mut size: winsize = zeroed();
                if ioctl(STDOUT_FILENO, TIOCGWINSZ, &mut size) == 0 {
                    return Some((size.ws_col as usize, size.ws_row as usize));
                }
            }
        }
        None
    }
}
