use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::Task;

pub struct CmdIDs;
impl CmdIDs { pub fn new() -> Self { CmdIDs } }

impl Command for CmdIDs {
    fn keyword(&self) -> &str { "ids" }
    fn usage(&self) -> &str { "task <filter> ids" }
    fn description(&self) -> &str { "Shows the IDs of matching tasks, as a range" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { true }
    fn needs_recur_update(&self) -> bool { true }
    fn uses_context(&self) -> bool { true }
    fn accepts_filter(&self) -> bool { true }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Metadata }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let tasks = ctx.tdb2.pending_tasks();
        let filtered = ctx.filter_tasks(tasks);

        let mut ids: Vec<i32> = filtered.iter().filter(|t| t.id > 0).map(|t| t.id).collect();
        ids.sort();

        // Format as ranges
        let result = format_id_ranges(&ids);
        output.push_str(&result);
        output.push('\n');

        Ok(0)
    }
}

pub struct CmdUUIDs;
impl CmdUUIDs { pub fn new() -> Self { CmdUUIDs } }

impl Command for CmdUUIDs {
    fn keyword(&self) -> &str { "uuids" }
    fn usage(&self) -> &str { "task <filter> uuids" }
    fn description(&self) -> &str { "Shows the UUIDs of matching tasks" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { true }
    fn needs_recur_update(&self) -> bool { true }
    fn uses_context(&self) -> bool { true }
    fn accepts_filter(&self) -> bool { true }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Metadata }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let tasks = ctx.tdb2.pending_tasks();
        let filtered = ctx.filter_tasks(tasks);

        for task in &filtered {
            output.push_str(&task.get("uuid"));
            output.push('\n');
        }

        Ok(0)
    }
}

fn format_id_ranges(ids: &[i32]) -> String {
    if ids.is_empty() {
        return String::new();
    }

    let mut result = String::new();
    let mut i = 0;

    while i < ids.len() {
        let start = ids[i];
        let mut end = start;

        // Find consecutive sequence
        while i + 1 < ids.len() && ids[i + 1] == end + 1 {
            i += 1;
            end = ids[i];
        }

        if !result.is_empty() {
            result.push(',');
        }

        if start == end {
            result.push_str(&start.to_string());
        } else if end == start + 1 {
            result.push_str(&format!("{},{}", start, end));
        } else {
            result.push_str(&format!("{}-{}", start, end));
        }

        i += 1;
    }

    result
}
