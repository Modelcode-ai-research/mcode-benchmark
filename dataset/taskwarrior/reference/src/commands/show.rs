use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdShow;
impl CmdShow { pub fn new() -> Self { CmdShow } }

impl Command for CmdShow {
    fn keyword(&self) -> &str { "show" }
    fn usage(&self) -> &str { "task show [all | substring]" }
    fn description(&self) -> &str { "Shows all configuration settings or subset" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { true }
    fn category(&self) -> Category { Category::Config }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let misc = ctx.cli.get_miscellaneous();
        let filter = misc.first().map(|a| a.raw.as_str()).unwrap_or("");
        let show_all = filter == "all";

        let mut settings: Vec<(String, String)> = ctx.config.get_all()
            .iter()
            .filter(|(key, _)| {
                if show_all || filter.is_empty() {
                    true
                } else {
                    key.contains(filter)
                }
            })
            .map(|(k, v)| (k.clone(), v.clone()))
            .collect();

        settings.sort_by(|a, b| a.0.cmp(&b.0));

        // Calculate column width
        let max_key_len = settings.iter().map(|(k, _)| k.len()).max().unwrap_or(20).max(20);

        output.push_str(&format!("{:width$}  Value\n", "Config variable", width = max_key_len));
        output.push_str(&format!("{:-<width$}  -----\n", "", width = max_key_len));

        for (key, value) in &settings {
            let display_value = if value.is_empty() { "(empty)" } else { value.as_str() };
            output.push_str(&format!("{:width$}  {}\n", key, display_value, width = max_key_len));
        }

        output.push_str(&format!("\n{} configuration variables\n", settings.len()));

        Ok(0)
    }
}
