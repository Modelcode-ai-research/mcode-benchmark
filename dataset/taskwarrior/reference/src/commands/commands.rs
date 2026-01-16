use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdCommands;
impl CmdCommands { pub fn new() -> Self { CmdCommands } }

impl Command for CmdCommands {
    fn keyword(&self) -> &str { "commands" }
    fn usage(&self) -> &str { "task          commands" }
    fn description(&self) -> &str { "Lists all supported commands" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Config }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let mut commands: Vec<(&String, &Box<dyn Command>)> = ctx.commands.iter().collect();
        commands.sort_by(|a, b| a.0.cmp(b.0));

        output.push_str(&format!("{:<20} {:<12} {:<}\n", "Command", "Category", "Description"));
        output.push_str(&format!("{:-<20} {:-<12} {:-<}\n", "", "", ""));

        for (name, cmd) in commands {
            if !name.starts_with('_') {
                output.push_str(&format!("{:<20} {:<12} {}\n", name, cmd.category().name(), cmd.description()));
            }
        }
        Ok(0)
    }
}
