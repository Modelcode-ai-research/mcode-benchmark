use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdReports;
impl CmdReports { pub fn new() -> Self { CmdReports } }

impl Command for CmdReports {
    fn keyword(&self) -> &str { "reports" }
    fn usage(&self) -> &str { "task reports" }
    fn description(&self) -> &str { "Lists all supported reports" }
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
        // Get list of reports from configuration
        let reports = get_report_list(ctx);

        output.push_str("Report  Description\n");
        output.push_str("------  -----------\n");

        for (name, description) in &reports {
            output.push_str(&format!("{:<6}  {}\n", name, description));
        }

        output.push_str(&format!("\n{} reports\n", reports.len()));

        Ok(0)
    }
}

fn get_report_list(ctx: &Context) -> Vec<(String, String)> {
    // Standard reports
    vec![
        ("active".to_string(), "Lists active tasks".to_string()),
        ("all".to_string(), "Lists all tasks".to_string()),
        ("blocked".to_string(), "Lists blocked tasks".to_string()),
        ("blocking".to_string(), "Lists blocking tasks".to_string()),
        ("completed".to_string(), "Lists completed tasks".to_string()),
        ("list".to_string(), "Lists pending tasks".to_string()),
        ("long".to_string(), "Lists all task details".to_string()),
        ("ls".to_string(), "Short listing".to_string()),
        ("minimal".to_string(), "Minimal listing".to_string()),
        ("newest".to_string(), "Lists newest tasks".to_string()),
        ("next".to_string(), "Lists most urgent tasks".to_string()),
        ("oldest".to_string(), "Lists oldest tasks".to_string()),
        ("overdue".to_string(), "Lists overdue tasks".to_string()),
        ("ready".to_string(), "Lists ready tasks".to_string()),
        ("recurring".to_string(), "Lists recurring tasks".to_string()),
        ("unblocked".to_string(), "Lists unblocked tasks".to_string()),
        ("waiting".to_string(), "Lists waiting tasks".to_string()),
    ]
}
