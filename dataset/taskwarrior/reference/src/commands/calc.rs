use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdCalc;
impl CmdCalc { pub fn new() -> Self { CmdCalc } }

impl Command for CmdCalc {
    fn keyword(&self) -> &str { "calc" }
    fn usage(&self) -> &str { "task          calc <expression>" }
    fn description(&self) -> &str { "Evaluates an expression" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { true }
    fn category(&self) -> Category { Category::Misc }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let words = ctx.cli.get_words();
        if words.is_empty() {
            output.push_str("No expression to evaluate.\n");
            return Ok(1);
        }
        let expr = words.join(" ");
        // Simple numeric evaluation
        if let Ok(val) = expr.parse::<f64>() {
            output.push_str(&format!("{}\n", val));
        } else {
            output.push_str(&format!("{}\n", expr));
        }
        Ok(0)
    }
}
