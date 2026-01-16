use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::Task;

pub struct CmdExport;
impl CmdExport { pub fn new() -> Self { CmdExport } }

impl Command for CmdExport {
    fn keyword(&self) -> &str { "export" }
    fn usage(&self) -> &str { "task <filter> export" }
    fn description(&self) -> &str { "Exports tasks in JSON format" }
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

        output.push('[');
        let mut first = true;
        for task in &filtered {
            if !first {
                output.push(',');
            }
            first = false;
            output.push('\n');
            output.push_str(&task.to_json(true));
        }
        if !filtered.is_empty() {
            output.push('\n');
        }
        output.push_str("]\n");

        Ok(0)
    }
}
