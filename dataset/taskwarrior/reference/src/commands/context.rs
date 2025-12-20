use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdContext;
impl CmdContext { pub fn new() -> Self { CmdContext } }

impl Command for CmdContext {
    fn keyword(&self) -> &str { "context" }
    fn usage(&self) -> &str { "task          context [<name> | none]" }
    fn description(&self) -> &str { "Set and define contexts (named filters)" }
    fn read_only(&self) -> bool { false }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { true }
    fn category(&self) -> Category { Category::Context }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let words = ctx.cli.get_words();
        if words.is_empty() {
            let current = ctx.config.get("context");
            if current.is_empty() {
                output.push_str("No context is currently active.\n");
            } else {
                output.push_str(&format!("Context '{}' is currently active.\n", current));
            }
        } else if words[0] == "none" {
            ctx.config.set("context", "");
            output.push_str("Context unset.\n");
        } else {
            ctx.config.set("context", &words[0]);
            output.push_str(&format!("Context '{}' set.\n", words[0]));
        }
        Ok(0)
    }
}
