// CmdVersion - Show version information

use crate::commands::{Category, Command};
use crate::context::{Context, PACKAGE, VERSION};

pub struct CmdVersion;

impl CmdVersion {
    pub fn new() -> Self {
        CmdVersion
    }
}

impl Command for CmdVersion {
    fn keyword(&self) -> &str { "version" }
    fn usage(&self) -> &str { "task          version" }
    fn description(&self) -> &str { "Shows the Taskwarrior version number" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Misc }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let year = chrono::Utc::now().format("%Y");
        let os_name = os_name();

        let bold_on = if ctx.color() { "\x1b[1m" } else { "" };
        let bold_off = if ctx.color() { "\x1b[0m" } else { "" };

        output.push('\n');
        output.push_str(&format!(
            "{}{}{} {}{}{} built for {}\n",
            bold_on, PACKAGE, bold_off,
            bold_on, VERSION, bold_off,
            os_name
        ));
        output.push_str(&format!(
            "Copyright (C) 2006 - {} T. Babej, P. Beckingham, F. Hernandez.\n",
            year
        ));
        output.push('\n');
        output.push_str(
            "Taskwarrior may be copied only under the terms of the MIT license, which may be\n\
             found in the Taskwarrior source kit.\n"
        );
        output.push('\n');
        output.push_str(
            "Documentation for Taskwarrior can be found using 'man task', 'man taskrc', 'man\n\
             task-color', 'man task-sync' or at https://taskwarrior.org\n"
        );
        output.push('\n');

        Ok(0)
    }
}

pub struct CmdCompletionVersion;

impl CmdCompletionVersion {
    pub fn new() -> Self {
        CmdCompletionVersion
    }
}

impl Command for CmdCompletionVersion {
    fn keyword(&self) -> &str { "_version" }
    fn usage(&self) -> &str { "task          _version" }
    fn description(&self) -> &str { "Shows only the Taskwarrior version number" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Internal }

    fn execute(&self, _ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        output.push_str(VERSION);
        output.push('\n');
        Ok(0)
    }
}

fn os_name() -> &'static str {
    #[cfg(target_os = "linux")]
    { "linux" }
    #[cfg(target_os = "macos")]
    { "darwin" }
    #[cfg(target_os = "windows")]
    { "windows" }
    #[cfg(not(any(target_os = "linux", target_os = "macos", target_os = "windows")))]
    { "unknown" }
}
