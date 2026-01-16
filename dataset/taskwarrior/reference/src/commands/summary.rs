use crate::commands::{Category, Command};
use crate::context::Context;
use std::collections::HashMap;

pub struct CmdSummary;
impl CmdSummary { pub fn new() -> Self { CmdSummary } }

impl Command for CmdSummary {
    fn keyword(&self) -> &str { "summary" }
    fn usage(&self) -> &str { "task <filter> summary" }
    fn description(&self) -> &str { "Shows a report of task status by project" }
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

        // Aggregate by project
        let mut project_pending: HashMap<String, i32> = HashMap::new();
        let mut project_completed: HashMap<String, i32> = HashMap::new();

        for task in &pending {
            let project = task.get("project");
            let project = if project.is_empty() { "(none)".to_string() } else { project };
            *project_pending.entry(project).or_insert(0) += 1;
        }

        for task in &completed {
            let project = task.get("project");
            let project = if project.is_empty() { "(none)".to_string() } else { project };
            *project_completed.entry(project).or_insert(0) += 1;
        }

        // Get all unique projects
        let mut all_projects: Vec<String> = project_pending.keys()
            .chain(project_completed.keys())
            .cloned()
            .collect::<std::collections::HashSet<_>>()
            .into_iter()
            .collect();
        all_projects.sort();

        if all_projects.is_empty() {
            output.push_str("No projects.\n");
            return Ok(0);
        }

        // Calculate column widths
        let max_project_len = all_projects.iter().map(|p| p.len()).max().unwrap_or(7).max(7);

        output.push_str(&format!("{:width$}  Remaining  Complete  0%                        100%\n",
            "Project", width = max_project_len));
        output.push_str(&format!("{:-<width$}  ---------  --------  ----------------------------\n",
            "", width = max_project_len));

        for project in &all_projects {
            let pending_count = project_pending.get(project).copied().unwrap_or(0);
            let completed_count = project_completed.get(project).copied().unwrap_or(0);
            let total = pending_count + completed_count;

            let percent = if total > 0 {
                (completed_count as f64 / total as f64 * 100.0) as i32
            } else {
                0
            };

            // Create progress bar
            let bar_width = 28;
            let filled = (percent as usize * bar_width) / 100;
            let bar: String = (0..bar_width)
                .map(|i| if i < filled { '#' } else { ' ' })
                .collect();

            output.push_str(&format!("{:width$}  {:>9}  {:>8}  {}\n",
                project, pending_count, completed_count, bar,
                width = max_project_len));
        }

        Ok(0)
    }
}
