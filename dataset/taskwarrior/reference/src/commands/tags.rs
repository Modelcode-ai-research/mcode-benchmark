use crate::commands::{Category, Command};
use crate::context::Context;
use crate::task::Task;
use std::collections::HashMap;

pub struct CmdTags;
impl CmdTags { pub fn new() -> Self { CmdTags } }

impl Command for CmdTags {
    fn keyword(&self) -> &str { "tags" }
    fn usage(&self) -> &str { "task <filter> tags" }
    fn description(&self) -> &str { "Shows a list of all tags used" }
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
        let filtered: Vec<Task> = ctx.filter_tasks(tasks);

        // Count tags
        let mut tag_counts: HashMap<String, i32> = HashMap::new();

        for task in &filtered {
            for tag in task.get_tags() {
                *tag_counts.entry(tag).or_insert(0) += 1;
            }
        }

        if tag_counts.is_empty() {
            output.push_str("No tags.\n");
            return Ok(0);
        }

        // Sort by tag name
        let mut tags: Vec<_> = tag_counts.into_iter().collect();
        tags.sort_by(|a, b| a.0.cmp(&b.0));

        // Calculate column widths
        let max_tag_len = tags.iter().map(|(t, _)| t.len()).max().unwrap_or(3).max(3);
        let max_count_len = tags.iter().map(|(_, c)| c.to_string().len()).max().unwrap_or(5).max(5);

        output.push_str(&format!("{:width$}  {:>count_width$}\n",
            "Tag", "Count",
            width = max_tag_len,
            count_width = max_count_len));
        output.push_str(&format!("{:-<width$}  {:-<count_width$}\n",
            "", "",
            width = max_tag_len,
            count_width = max_count_len));

        for (tag, count) in &tags {
            output.push_str(&format!("{:width$}  {:>count_width$}\n",
                tag, count,
                width = max_tag_len,
                count_width = max_count_len));
        }

        output.push_str(&format!("\n{} tags\n", tags.len()));

        Ok(0)
    }
}
