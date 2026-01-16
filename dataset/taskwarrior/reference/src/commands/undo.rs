use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdUndo;
impl CmdUndo { pub fn new() -> Self { CmdUndo } }

impl Command for CmdUndo {
    fn keyword(&self) -> &str { "undo" }
    fn usage(&self) -> &str { "task undo" }
    fn description(&self) -> &str { "Reverts the most recent change to a task" }
    fn read_only(&self) -> bool { false }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Misc }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let reverts_possible = ctx.tdb2.num_reverts_possible();

        if reverts_possible == 0 {
            output.push_str("No changes to undo.\n");
            return Ok(1);
        }

        // For now, undo is not fully implemented (requires undo.data file support)
        output.push_str("Undo functionality is not yet fully implemented.\n");
        output.push_str(&format!("{} revert(s) available.\n", reverts_possible));

        Ok(0)
    }
}
