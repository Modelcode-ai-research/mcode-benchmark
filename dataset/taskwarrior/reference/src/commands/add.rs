// CmdAdd - Add a new task

use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::{ModType, Task};

pub struct CmdAdd;

impl CmdAdd {
    pub fn new() -> Self {
        CmdAdd
    }
}

impl Command for CmdAdd {
    fn keyword(&self) -> &str {
        "add"
    }

    fn usage(&self) -> &str {
        "task          add <mods>"
    }

    fn description(&self) -> &str {
        "Adds a new task"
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
        false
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
        let mut task = Task::new();

        // Apply modifications from command line
        task.modify(ctx, ModType::Replace, true)?;

        // Validate for add
        task.validate_add()?;

        // Add to database
        ctx.tdb2.add(&mut task)?;

        // Generate output
        let status = task.get_status();

        if ctx.verbose("new-uuid") && status == crate::task::Status::Recurring {
            output.push_str(&format!(
                "Created task {} (recurrence template).\n",
                task.get("uuid")
            ));
        } else if ctx.verbose("new-uuid")
            || (ctx.verbose("new-id")
                && (status == crate::task::Status::Completed
                    || status == crate::task::Status::Deleted))
        {
            output.push_str(&format!("Created task {}.\n", task.get("uuid")));
        } else if ctx.verbose("new-id")
            && (status == crate::task::Status::Pending || status == crate::task::Status::Waiting)
        {
            output.push_str(&format!("Created task {}.\n", task.id));
        } else if ctx.verbose("new-id") && status == crate::task::Status::Recurring {
            output.push_str(&format!(
                "Created task {} (recurrence template).\n",
                task.id
            ));
        }

        Ok(0)
    }
}
