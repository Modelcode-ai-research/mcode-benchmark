// CmdDone - Mark tasks as completed

use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::{ModType, Status, Task};

pub struct CmdDone;

impl CmdDone {
    pub fn new() -> Self {
        CmdDone
    }
}

impl Command for CmdDone {
    fn keyword(&self) -> &str {
        "done"
    }

    fn usage(&self) -> &str {
        "task <filter> done <mods>"
    }

    fn description(&self) -> &str {
        "Marks the specified task as completed"
    }

    fn read_only(&self) -> bool {
        false
    }

    fn displays_id(&self) -> bool {
        false
    }

    fn needs_gc(&self) -> bool {
        false
    }

    fn needs_recur_update(&self) -> bool {
        false
    }

    fn uses_context(&self) -> bool {
        true
    }

    fn accepts_filter(&self) -> bool {
        true
    }

    fn accepts_modifications(&self) -> bool {
        true
    }

    fn accepts_miscellaneous(&self) -> bool {
        false
    }

    fn category(&self) -> Category {
        Category::Operation
    }

    fn execute(&self, ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        let mut rc = 0;
        let mut count = 0;

        // Get filtered tasks
        let filtered = filter_tasks(ctx)?;

        if filtered.is_empty() {
            ctx.footnote("No tasks specified.");
            return Ok(1);
        }

        if filtered.len() > 1 && ctx.verbose("affected") {
            ctx.footnote(&format!("This command will alter {} tasks.", filtered.len()));
        }

        for mut task in filtered {
            let status = task.get_status();

            if status == Status::Pending || status == Status::Waiting {
                // Apply modifications
                task.modify(ctx, ModType::Annotate, false)?;

                // Set completed status
                task.set_status(Status::Completed);
                if !task.has("end") {
                    task.set_as_now("end");
                }

                // Stop the task if started
                if task.has("start") {
                    task.remove("start");
                    if ctx.config.get_boolean("journal.time") {
                        task.add_annotation(&ctx.config.get("journal.time.stop.annotation"));
                    }
                }

                // Update in database
                ctx.tdb2.modify(&task)?;
                count += 1;

                if ctx.verbose("affected") {
                    ctx.footnote(&format!(
                        "Completed task {} '{}'.",
                        task.identifier(true),
                        task.get("description")
                    ));
                }
            } else {
                output.push_str(&format!(
                    "Task {} '{}' is neither pending nor waiting.\n",
                    task.identifier(true),
                    task.get("description")
                ));
                rc = 1;
            }
        }

        if ctx.verbose("affected") {
            let msg = if count == 1 {
                format!("Completed {} task.", count)
            } else {
                format!("Completed {} tasks.", count)
            };
            ctx.footnote(&msg);
        }

        Ok(rc)
    }
}

fn filter_tasks(ctx: &mut Context) -> Result<Vec<Task>, String> {
    let mut tasks = Vec::new();

    // Get all pending tasks
    let all_tasks = ctx.tdb2.pending_tasks();

    // Apply ID filters
    if !ctx.cli.id_ranges.is_empty() {
        for (start, end) in &ctx.cli.id_ranges {
            let start_id: i32 = start.parse().unwrap_or(0);
            let end_id: i32 = end.parse().unwrap_or(start_id);

            for task in &all_tasks {
                if task.id >= start_id && task.id <= end_id {
                    tasks.push(task.clone());
                }
            }
        }
    }

    // Apply UUID filters
    if !ctx.cli.uuid_list.is_empty() {
        for uuid in &ctx.cli.uuid_list {
            for task in &all_tasks {
                if task.get("uuid").starts_with(uuid) {
                    if !tasks.iter().any(|t: &Task| t.get("uuid") == task.get("uuid")) {
                        tasks.push(task.clone());
                    }
                }
            }
        }
    }

    // If no specific filters, return empty (require explicit selection)
    if tasks.is_empty() && ctx.cli.id_ranges.is_empty() && ctx.cli.uuid_list.is_empty() {
        // Apply filter expressions from CLI
        for filter in &ctx.cli.filters {
            // Simple filter matching
            for task in &all_tasks {
                if matches_filter(task, filter) {
                    if !tasks.iter().any(|t: &Task| t.get("uuid") == task.get("uuid")) {
                        tasks.push(task.clone());
                    }
                }
            }
        }
    }

    Ok(tasks)
}

fn matches_filter(task: &Task, filter: &str) -> bool {
    // Simple filter matching
    if filter.starts_with("project:") {
        let value = &filter[8..];
        return task.get("project") == value;
    }
    if filter.starts_with("status:") {
        let value = &filter[7..];
        return task.get("status") == value;
    }
    if filter.starts_with('+') {
        let tag = &filter[1..];
        return task.has_tag(tag);
    }
    if filter.starts_with('-') {
        let tag = &filter[1..];
        return !task.has_tag(tag);
    }

    // Default: check description
    let desc = task.get("description").to_lowercase();
    desc.contains(&filter.to_lowercase())
}
