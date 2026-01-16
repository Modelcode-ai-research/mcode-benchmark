use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::{ModType, Status, Task};

pub struct CmdLog;
impl CmdLog { pub fn new() -> Self { CmdLog } }

impl Command for CmdLog {
    fn keyword(&self) -> &str { "log" }
    fn usage(&self) -> &str { "task          log <mods>" }
    fn description(&self) -> &str { "Adds a new task that is already completed" }
    fn read_only(&self) -> bool { false }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { true }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Operation }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let mut task = Task::new();
        task.modify(ctx, ModType::Replace, true)?;
        task.set_status(Status::Completed);
        task.set_as_now("end");
        task.validate_add()?;
        ctx.tdb2.add(&mut task)?;
        if ctx.verbose("new-uuid") {
            output.push_str(&format!("Logged task {}.\n", task.get("uuid")));
        }
        Ok(0)
    }
}
