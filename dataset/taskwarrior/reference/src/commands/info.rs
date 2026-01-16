use crate::commands::{Category, Command};
use crate::context::Context;
use crate::datetime::{format_age, Datetime};
use crate::task::Task;

pub struct CmdInfo;
impl CmdInfo { pub fn new() -> Self { CmdInfo } }

impl Command for CmdInfo {
    fn keyword(&self) -> &str { "information" }
    fn usage(&self) -> &str { "task <filter> information" }
    fn description(&self) -> &str { "Shows all data and metadata" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { true }
    fn needs_gc(&self) -> bool { true }
    fn needs_recur_update(&self) -> bool { true }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { true }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Metadata }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let filtered = filter_tasks(ctx)?;
        if filtered.is_empty() { ctx.footnote("No tasks specified."); return Ok(1); }

        for task in &filtered {
            output.push('\n');
            output.push_str(&format!("Name                Value\n"));
            output.push_str(&format!("------------------- ------------------------------\n"));

            output.push_str(&format!("ID                  {}\n", task.id));
            output.push_str(&format!("Description         {}\n", task.get("description")));
            output.push_str(&format!("Status              {}\n", task.get("status")));

            if task.has("project") { output.push_str(&format!("Project             {}\n", task.get("project"))); }
            if task.has("priority") { output.push_str(&format!("Priority            {}\n", task.get("priority"))); }

            if task.has("entry") {
                let entry = task.get_date("entry");
                let dt = Datetime::from_timestamp(entry);
                output.push_str(&format!("Entered             {} ({})\n", dt.format("Y-M-D H:N:S"), format_age(dt.age())));
            }

            if task.has("start") {
                let start = task.get_date("start");
                let dt = Datetime::from_timestamp(start);
                output.push_str(&format!("Started             {} ({})\n", dt.format("Y-M-D H:N:S"), format_age(dt.age())));
            }

            if task.has("due") {
                let due = task.get_date("due");
                let dt = Datetime::from_timestamp(due);
                output.push_str(&format!("Due                 {}\n", dt.format("Y-M-D H:N:S")));
            }

            if task.has("end") {
                let end = task.get_date("end");
                let dt = Datetime::from_timestamp(end);
                output.push_str(&format!("End                 {}\n", dt.format("Y-M-D H:N:S")));
            }

            let tags = task.get_tags();
            if !tags.is_empty() { output.push_str(&format!("Tags                {}\n", tags.join(" "))); }

            output.push_str(&format!("UUID                {}\n", task.get("uuid")));

            let mut task_clone = task.clone();
            output.push_str(&format!("Urgency             {:.2}\n", task_clone.urgency()));
            output.push('\n');
        }

        if ctx.verbose("affected") { ctx.footnote(&format!("{} task{}.", filtered.len(), if filtered.len() == 1 { "" } else { "s" })); }
        Ok(0)
    }
}

fn filter_tasks(ctx: &mut Context) -> Result<Vec<Task>, String> {
    let mut tasks = Vec::new();
    let all_tasks = ctx.tdb2.all_tasks();
    for (start, end) in &ctx.cli.id_ranges {
        let start_id: i32 = start.parse().unwrap_or(0);
        let end_id: i32 = end.parse().unwrap_or(start_id);
        for task in &all_tasks { if task.id >= start_id && task.id <= end_id { tasks.push(task.clone()); } }
    }
    for uuid in &ctx.cli.uuid_list {
        for task in &all_tasks {
            if task.get("uuid").starts_with(uuid) && !tasks.iter().any(|t: &Task| t.get("uuid") == task.get("uuid")) { tasks.push(task.clone()); }
        }
    }
    Ok(tasks)
}
