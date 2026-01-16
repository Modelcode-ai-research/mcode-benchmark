use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdCount;
impl CmdCount { pub fn new() -> Self { CmdCount } }

impl Command for CmdCount {
    fn keyword(&self) -> &str { "count" }
    fn usage(&self) -> &str { "task <filter> count" }
    fn description(&self) -> &str { "Counts matching tasks" }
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
        output.push_str(&format!("{}\n", tasks.len()));
        Ok(0)
    }
}
