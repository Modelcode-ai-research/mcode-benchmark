use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::Status;

pub struct CmdStats;
impl CmdStats { pub fn new() -> Self { CmdStats } }

impl Command for CmdStats {
    fn keyword(&self) -> &str { "stats" }
    fn usage(&self) -> &str { "task <filter> stats" }
    fn description(&self) -> &str { "Shows task database statistics" }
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
        let pending = ctx.tdb2.pending_tasks();
        let completed = ctx.tdb2.completed_tasks();

        let pending_count = pending.len();
        let completed_count = completed.iter().filter(|t| t.get_status() == Status::Completed).count();
        let deleted_count = completed.iter().filter(|t| t.get_status() == Status::Deleted).count();
        let recurring_count = pending.iter().filter(|t| t.has("recur")).count();
        let waiting_count = pending.iter().filter(|t| t.get_status() == Status::Waiting).count();

        // Calculate statistics
        let total = pending_count + completed_count + deleted_count;

        // Get unique tags
        let mut tags = std::collections::HashSet::new();
        for task in pending.iter().chain(completed.iter()) {
            for tag in task.get_tags() {
                tags.insert(tag);
            }
        }

        // Get unique projects
        let mut projects = std::collections::HashSet::new();
        for task in pending.iter().chain(completed.iter()) {
            let project = task.get("project");
            if !project.is_empty() {
                projects.insert(project);
            }
        }

        output.push_str("Category                   Data\n");
        output.push_str("-----------                ----\n");
        output.push_str(&format!("Pending                    {}\n", pending_count));
        output.push_str(&format!("Waiting                    {}\n", waiting_count));
        output.push_str(&format!("Recurring                  {}\n", recurring_count));
        output.push_str(&format!("Completed                  {}\n", completed_count));
        output.push_str(&format!("Deleted                    {}\n", deleted_count));
        output.push_str(&format!("Total                      {}\n", total));
        output.push_str(&format!("Unique tags                {}\n", tags.len()));
        output.push_str(&format!("Projects                   {}\n", projects.len()));

        Ok(0)
    }
}
