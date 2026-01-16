// Commands module - Command trait and factory

mod add;
mod annotate;
mod append;
mod calc;
mod commands;
mod config;
mod context;
mod count;
mod delete;
mod done;
mod duplicate;
mod export;
mod help;
mod ids;
mod info;
mod log;
mod logo;
mod modify;
mod prepend;
mod projects;
mod purge;
mod reports;
mod show;
mod start;
mod stats;
mod stop;
mod summary;
mod tags;
mod undo;
mod version;

pub use add::CmdAdd;
pub use annotate::CmdAnnotate;
pub use append::CmdAppend;
pub use calc::CmdCalc;
pub use commands::CmdCommands;
pub use config::CmdConfig;
pub use context::CmdContext;
pub use count::CmdCount;
pub use delete::CmdDelete;
pub use done::CmdDone;
pub use duplicate::CmdDuplicate;
pub use export::CmdExport;
pub use help::CmdHelp;
pub use ids::{CmdIDs, CmdUUIDs};
pub use info::CmdInfo;
pub use log::CmdLog;
pub use logo::CmdLogo;
pub use modify::CmdModify;
pub use prepend::CmdPrepend;
pub use projects::CmdProjects;
pub use purge::CmdPurge;
pub use reports::CmdReports;
pub use show::CmdShow;
pub use start::CmdStart;
pub use stats::CmdStats;
pub use stop::CmdStop;
pub use summary::CmdSummary;
pub use tags::CmdTags;
pub use undo::CmdUndo;
pub use version::{CmdVersion, CmdCompletionVersion};

use crate::context::Context;
use std::collections::HashMap;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Category {
    Unassigned,
    Metadata,
    Report,
    Operation,
    Context,
    Graphs,
    Config,
    Migration,
    Misc,
    Internal,
    Undocumented,
}

impl Category {
    pub fn name(&self) -> &'static str {
        match self {
            Category::Unassigned => "unassigned",
            Category::Metadata => "metadata",
            Category::Report => "report",
            Category::Operation => "operation",
            Category::Context => "context",
            Category::Graphs => "graphs",
            Category::Config => "config",
            Category::Migration => "migration",
            Category::Misc => "misc",
            Category::Internal => "internal",
            Category::Undocumented => "undocumented",
        }
    }
}

pub trait Command {
    fn keyword(&self) -> &str;
    fn usage(&self) -> &str;
    fn description(&self) -> &str;
    fn read_only(&self) -> bool;
    fn displays_id(&self) -> bool;
    fn needs_gc(&self) -> bool;
    fn needs_recur_update(&self) -> bool;
    fn uses_context(&self) -> bool;
    fn accepts_filter(&self) -> bool;
    fn accepts_modifications(&self) -> bool;
    fn accepts_miscellaneous(&self) -> bool;
    fn category(&self) -> Category;
    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String>;
}

pub struct CommandFactory;

impl CommandFactory {
    pub fn create_all() -> HashMap<String, Box<dyn Command>> {
        let mut commands: HashMap<String, Box<dyn Command>> = HashMap::new();

        // Operation commands
        commands.insert("add".to_string(), Box::new(CmdAdd::new()));
        commands.insert("annotate".to_string(), Box::new(CmdAnnotate::new()));
        commands.insert("append".to_string(), Box::new(CmdAppend::new()));
        commands.insert("delete".to_string(), Box::new(CmdDelete::new()));
        commands.insert("done".to_string(), Box::new(CmdDone::new()));
        commands.insert("duplicate".to_string(), Box::new(CmdDuplicate::new()));
        commands.insert("log".to_string(), Box::new(CmdLog::new()));
        commands.insert("modify".to_string(), Box::new(CmdModify::new()));
        commands.insert("prepend".to_string(), Box::new(CmdPrepend::new()));
        commands.insert("purge".to_string(), Box::new(CmdPurge::new()));
        commands.insert("start".to_string(), Box::new(CmdStart::new()));
        commands.insert("stop".to_string(), Box::new(CmdStop::new()));

        // Metadata commands
        commands.insert("count".to_string(), Box::new(CmdCount::new()));
        commands.insert("export".to_string(), Box::new(CmdExport::new()));
        commands.insert("ids".to_string(), Box::new(CmdIDs::new()));
        commands.insert("uuids".to_string(), Box::new(CmdUUIDs::new()));
        commands.insert("information".to_string(), Box::new(CmdInfo::new()));
        commands.insert("info".to_string(), Box::new(CmdInfo::new()));
        commands.insert("projects".to_string(), Box::new(CmdProjects::new()));
        commands.insert("tags".to_string(), Box::new(CmdTags::new()));
        commands.insert("stats".to_string(), Box::new(CmdStats::new()));
        commands.insert("summary".to_string(), Box::new(CmdSummary::new()));

        // Config commands
        commands.insert("config".to_string(), Box::new(CmdConfig::new()));
        commands.insert("show".to_string(), Box::new(CmdShow::new()));
        commands.insert("commands".to_string(), Box::new(CmdCommands::new()));
        commands.insert("reports".to_string(), Box::new(CmdReports::new()));

        // Misc commands
        commands.insert("calc".to_string(), Box::new(CmdCalc::new()));
        commands.insert("context".to_string(), Box::new(CmdContext::new()));
        commands.insert("help".to_string(), Box::new(CmdHelp::new()));
        commands.insert("logo".to_string(), Box::new(CmdLogo::new()));
        commands.insert("undo".to_string(), Box::new(CmdUndo::new()));
        commands.insert("version".to_string(), Box::new(CmdVersion::new()));
        commands.insert("_version".to_string(), Box::new(CmdCompletionVersion::new()));

        commands
    }
}
