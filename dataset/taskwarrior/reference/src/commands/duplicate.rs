use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::Task;

pub struct CmdDuplicate;
impl CmdDuplicate { pub fn new() -> Self { CmdDuplicate } }

impl Command for CmdDuplicate {
    fn keyword(&self) -> &str { "duplicate" }
    fn usage(&self) -> &str { "task <filter> duplicate <mods>" }
    fn description(&self) -> &str { "Duplicates the specified task" }
    fn read_only(&self) -> bool { false }
    fn displays_id(&self) -> bool { true }
    fn needs_gc(&self) -> bool { true }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { true }
    fn accepts_filter(&self) -> bool { true }
    fn accepts_modifications(&self) -> bool { true }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Operation }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let filtered = filter_tasks(ctx)?;
        if filtered.is_empty() { ctx.footnote("No tasks specified."); return Ok(1); }
        let mut count = 0;
        for task in filtered {
            let mut new_task = Task::new();
            for key in task.all() {
                if key != "uuid" && key != "id" && key != "entry" && key != "end" && key != "start" {
                    new_task.set(&key, &task.get(&key));
                }
            }
            new_task.set("status", "pending");
            ctx.tdb2.add(&mut new_task)?;
            count += 1;
            if ctx.verbose("new-id") {
                output.push_str(&format!("Duplicated task {} '{}'.\n", new_task.id, new_task.get("description")));
            }
        }
        if ctx.verbose("affected") { ctx.footnote(&format!("Duplicated {} task{}.", count, if count == 1 { "" } else { "s" })); }
        Ok(0)
    }
}

fn filter_tasks(ctx: &mut Context) -> Result<Vec<Task>, String> {
    let mut tasks = Vec::new();
    let all_tasks = ctx.tdb2.pending_tasks();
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
