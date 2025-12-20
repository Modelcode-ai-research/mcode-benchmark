// CmdModify - Modify existing tasks

use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::{ModType, Task};

pub struct CmdModify;

impl CmdModify {
    pub fn new() -> Self {
        CmdModify
    }
}

impl Command for CmdModify {
    fn keyword(&self) -> &str {
        "modify"
    }

    fn usage(&self) -> &str {
        "task <filter> modify <mods>"
    }

    fn description(&self) -> &str {
        "Modifies the existing task with provided arguments."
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
        false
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

        for task in filtered {
            let before = task.clone();
            let mut task = task;

            // Apply modifications
            task.modify(ctx, ModType::Replace, false)?;

            if before != task {
                // Validate consistency
                check_consistency(&before, &task)?;

                // Update in database
                ctx.tdb2.modify(&task)?;
                count += 1;

                if ctx.verbose("affected") {
                    ctx.footnote(&format!(
                        "Modifying task {} '{}'.",
                        task.identifier(true),
                        task.get("description")
                    ));
                }
            }
        }

        if ctx.verbose("affected") {
            let msg = if count == 1 {
                format!("Modified {} task.", count)
            } else {
                format!("Modified {} tasks.", count)
            };
            ctx.footnote(&msg);
        }

        Ok(rc)
    }
}

fn check_consistency(before: &Task, after: &Task) -> Result<(), String> {
    // Check for invalid modifications
    if after.has("recur") && !after.has("due") && !before.has("due") {
        return Err("You cannot specify a recurring task without a due date.".to_string());
    }

    if before.has("recur") && before.has("due") && (!after.has("due") || after.get("due").is_empty())
    {
        return Err("You cannot remove the due date from a recurring task.".to_string());
    }

    if before.has("recur") && (!after.has("recur") || after.get("recur").is_empty()) {
        return Err("You cannot remove the recurrence from a recurring task.".to_string());
    }

    Ok(())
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
