// CmdDelete - Delete tasks

use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::{Status, Task};

pub struct CmdDelete;

impl CmdDelete {
    pub fn new() -> Self {
        CmdDelete
    }
}

impl Command for CmdDelete {
    fn keyword(&self) -> &str {
        "delete"
    }

    fn usage(&self) -> &str {
        "task <filter> delete <mods>"
    }

    fn description(&self) -> &str {
        "Deletes the specified task"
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
        false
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
                // Set deleted status
                task.set_status(Status::Deleted);
                if !task.has("end") {
                    task.set_as_now("end");
                }

                // Update in database
                ctx.tdb2.modify(&task)?;
                count += 1;

                if ctx.verbose("affected") {
                    ctx.footnote(&format!(
                        "Deleted task {} '{}'.",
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
                format!("Deleted {} task.", count)
            } else {
                format!("Deleted {} tasks.", count)
            };
            ctx.footnote(&msg);
        }

        Ok(rc)
    }
}

fn filter_tasks(ctx: &mut Context) -> Result<Vec<Task>, String> {
    let mut tasks = Vec::new();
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

    Ok(tasks)
}
