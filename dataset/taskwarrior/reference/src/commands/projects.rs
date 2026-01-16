use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::Task;
use std::collections::HashMap;

pub struct CmdProjects;
impl CmdProjects { pub fn new() -> Self { CmdProjects } }

impl Command for CmdProjects {
    fn keyword(&self) -> &str { "projects" }
    fn usage(&self) -> &str { "task <filter> projects" }
    fn description(&self) -> &str { "Shows all project names used" }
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
        let tasks = ctx.tdb2.pending_tasks();
        let filtered = ctx.filter_tasks(tasks);

        // Count tasks per project
        let mut project_counts: HashMap<String, i32> = HashMap::new();

        for task in &filtered {
            let project = task.get("project");
            if !project.is_empty() {
                *project_counts.entry(project).or_insert(0) += 1;
            }
        }

        if project_counts.is_empty() {
            output.push_str("No projects.\n");
            return Ok(0);
        }

        // Sort by project name
        let mut projects: Vec<_> = project_counts.into_iter().collect();
        projects.sort_by(|a, b| a.0.cmp(&b.0));

        // Calculate column widths
        let max_project_len = projects.iter().map(|(p, _)| p.len()).max().unwrap_or(7).max(7);
        let max_count_len = projects.iter().map(|(_, c)| c.to_string().len()).max().unwrap_or(5).max(5);

        // Header
        output.push_str(&format!("{:width$}  {:>count_width$}\n",
            "Project", "Tasks",
            width = max_project_len,
            count_width = max_count_len));

        // Separator
        output.push_str(&format!("{:-<width$}  {:-<count_width$}\n",
            "", "",
            width = max_project_len,
            count_width = max_count_len));

        // Data rows
        let mut total = 0;
        for (project, count) in &projects {
            output.push_str(&format!("{:width$}  {:>count_width$}\n",
                project, count,
                width = max_project_len,
                count_width = max_count_len));
            total += count;
        }

        // Footer
        output.push_str(&format!("\n{} projects ({} tasks)\n", projects.len(), total));

        Ok(0)
    }
}
