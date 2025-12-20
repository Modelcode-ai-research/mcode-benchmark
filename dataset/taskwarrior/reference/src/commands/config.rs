use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdConfig;
impl CmdConfig { pub fn new() -> Self { CmdConfig } }

impl Command for CmdConfig {
    fn keyword(&self) -> &str { "config" }
    fn usage(&self) -> &str { "task          config [name [value | '']]" }
    fn description(&self) -> &str { "Change settings in the task configuration" }
    fn read_only(&self) -> bool { false }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { true }
    fn category(&self) -> Category { Category::Config }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let words = ctx.cli.get_words();
        if words.is_empty() {
            output.push_str("Specify a configuration variable name.\n");
            return Ok(1);
        }
        let name = &words[0];
        let value = if words.len() > 1 { words[1..].join(" ") } else { String::new() };

        if value.is_empty() {
            // Show current value
            let current = ctx.config.get(name);
            output.push_str(&format!("{} = {}\n", name, current));
        } else {
            // Set value
            ctx.config.set(name, &value);
            output.push_str(&format!("Config variable '{}' set to '{}'.\n", name, value));
        }
        Ok(0)
    }
}
