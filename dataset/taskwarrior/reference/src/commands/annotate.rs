use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::{ModType, Task};

pub struct CmdAnnotate;
impl CmdAnnotate { pub fn new() -> Self { CmdAnnotate } }

impl Command for CmdAnnotate {
    fn keyword(&self) -> &str { "annotate" }
    fn usage(&self) -> &str { "task <filter> annotate <mods>" }
    fn description(&self) -> &str { "Adds an annotation to an existing task" }
    fn read_only(&self) -> bool { false }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { true }
    fn accepts_filter(&self) -> bool { true }
    fn accepts_modifications(&self) -> bool { true }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Operation }

    fn execute(&self, ctx: &mut Context, _output: &mut String) -> Result<i32, String> {
        let filtered = filter_tasks(ctx)?;
        if filtered.is_empty() {
            ctx.footnote("No tasks specified.");
            return Ok(1);
        }

        let mut count = 0;
        for mut task in filtered {
            task.modify(ctx, ModType::Annotate, true)?;
            ctx.tdb2.modify(&task)?;
            count += 1;
            if ctx.verbose("affected") {
                ctx.footnote(&format!("Annotated task {} '{}'.", task.identifier(true), task.get("description")));
            }
        }

        if ctx.verbose("affected") {
            ctx.footnote(&format!("Annotated {} task{}.", count, if count == 1 { "" } else { "s" }));
        }
        Ok(0)
    }
}

fn filter_tasks(ctx: &mut Context) -> Result<Vec<Task>, String> {
    let mut tasks = Vec::new();
    let all_tasks = ctx.tdb2.pending_tasks();
    for (start, end) in &ctx.cli.id_ranges {
        let start_id: i32 = start.parse().unwrap_or(0);
        let end_id: i32 = end.parse().unwrap_or(start_id);
        for task in &all_tasks {
            if task.id >= start_id && task.id <= end_id {
                tasks.push(task.clone());
            }
        }
    }
    for uuid in &ctx.cli.uuid_list {
        for task in &all_tasks {
            if task.get("uuid").starts_with(uuid) && !tasks.iter().any(|t: &Task| t.get("uuid") == task.get("uuid")) {
                tasks.push(task.clone());
            }
        }
    }
    Ok(tasks)
}
