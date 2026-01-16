// Column system for reports

use crate::context::Context;
use crate::task::Task;

pub trait Column {
    fn name(&self) -> &str;
    fn label(&self) -> &str;
    fn modifiable(&self) -> bool { true }
    fn default_format(&self) -> &str { "" }
    fn validate(&self, value: &str) -> bool { true }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String;
    fn measure(&self, task: &Task, ctx: &Context, format: &str) -> usize {
        self.render(task, ctx, format).len()
    }
}

// Column implementations

pub struct ColId;
impl ColId { pub fn new() -> Self { ColId } }
impl Column for ColId {
    fn name(&self) -> &str { "id" }
    fn label(&self) -> &str { "ID" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, _ctx: &Context, _format: &str) -> String {
        if task.id > 0 { task.id.to_string() } else { "-".to_string() }
    }
}

pub struct ColUuid;
impl ColUuid { pub fn new() -> Self { ColUuid } }
impl Column for ColUuid {
    fn name(&self) -> &str { "uuid" }
    fn label(&self) -> &str { "UUID" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let uuid = task.get("uuid");
        match format {
            "short" => uuid.chars().take(8).collect(),
            _ => uuid,
        }
    }
}

pub struct ColStatus;
impl ColStatus { pub fn new() -> Self { ColStatus } }
impl Column for ColStatus {
    fn name(&self) -> &str { "status" }
    fn label(&self) -> &str { "Status" }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let status = task.get_status();
        match format {
            "short" => match status {
                crate::task::Status::Pending => "P",
                crate::task::Status::Completed => "C",
                crate::task::Status::Deleted => "D",
                crate::task::Status::Recurring => "R",
                crate::task::Status::Waiting => "W",
            }.to_string(),
            _ => match status {
                crate::task::Status::Pending => "Pending",
                crate::task::Status::Completed => "Completed",
                crate::task::Status::Deleted => "Deleted",
                crate::task::Status::Recurring => "Recurring",
                crate::task::Status::Waiting => "Waiting",
            }.to_string(),
        }
    }
}

pub struct ColDescription;
impl ColDescription { pub fn new() -> Self { ColDescription } }
impl Column for ColDescription {
    fn name(&self) -> &str { "description" }
    fn label(&self) -> &str { "Description" }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let desc = task.get("description");
        match format {
            "count" => {
                let ann_count = task.get_annotations().len();
                if ann_count > 0 {
                    format!("{} [{}]", desc, ann_count)
                } else {
                    desc
                }
            }
            "truncated" => {
                if desc.len() > 40 {
                    format!("{}...", &desc[..37])
                } else {
                    desc
                }
            }
            _ => desc,
        }
    }
}

pub struct ColProject;
impl ColProject { pub fn new() -> Self { ColProject } }
impl Column for ColProject {
    fn name(&self) -> &str { "project" }
    fn label(&self) -> &str { "Project" }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let project = task.get("project");
        match format {
            "parent" => {
                // Get parent project (before first dot)
                if let Some(idx) = project.find('.') {
                    project[..idx].to_string()
                } else {
                    project
                }
            }
            "indented" => {
                let depth = project.matches('.').count();
                format!("{}{}", "  ".repeat(depth),
                    project.rsplit('.').next().unwrap_or(&project))
            }
            _ => project,
        }
    }
}

pub struct ColPriority;
impl ColPriority { pub fn new() -> Self { ColPriority } }
impl Column for ColPriority {
    fn name(&self) -> &str { "priority" }
    fn label(&self) -> &str { "Pri" }
    fn render(&self, task: &Task, _ctx: &Context, _format: &str) -> String {
        task.get("priority")
    }
}

pub struct ColDue;
impl ColDue { pub fn new() -> Self { ColDue } }
impl Column for ColDue {
    fn name(&self) -> &str { "due" }
    fn label(&self) -> &str { "Due" }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "due", ctx, format)
    }
}

pub struct ColEntry;
impl ColEntry { pub fn new() -> Self { ColEntry } }
impl Column for ColEntry {
    fn name(&self) -> &str { "entry" }
    fn label(&self) -> &str { "Added" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "entry", ctx, format)
    }
}

pub struct ColStart;
impl ColStart { pub fn new() -> Self { ColStart } }
impl Column for ColStart {
    fn name(&self) -> &str { "start" }
    fn label(&self) -> &str { "Started" }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "start", ctx, format)
    }
}

pub struct ColEnd;
impl ColEnd { pub fn new() -> Self { ColEnd } }
impl Column for ColEnd {
    fn name(&self) -> &str { "end" }
    fn label(&self) -> &str { "Completed" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "end", ctx, format)
    }
}

pub struct ColModified;
impl ColModified { pub fn new() -> Self { ColModified } }
impl Column for ColModified {
    fn name(&self) -> &str { "modified" }
    fn label(&self) -> &str { "Modified" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "modified", ctx, format)
    }
}

pub struct ColScheduled;
impl ColScheduled { pub fn new() -> Self { ColScheduled } }
impl Column for ColScheduled {
    fn name(&self) -> &str { "scheduled" }
    fn label(&self) -> &str { "Sched" }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "scheduled", ctx, format)
    }
}

pub struct ColWait;
impl ColWait { pub fn new() -> Self { ColWait } }
impl Column for ColWait {
    fn name(&self) -> &str { "wait" }
    fn label(&self) -> &str { "Wait" }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "wait", ctx, format)
    }
}

pub struct ColUntil;
impl ColUntil { pub fn new() -> Self { ColUntil } }
impl Column for ColUntil {
    fn name(&self) -> &str { "until" }
    fn label(&self) -> &str { "Until" }
    fn render(&self, task: &Task, ctx: &Context, format: &str) -> String {
        render_date(task, "until", ctx, format)
    }
}

pub struct ColRecur;
impl ColRecur { pub fn new() -> Self { ColRecur } }
impl Column for ColRecur {
    fn name(&self) -> &str { "recur" }
    fn label(&self) -> &str { "Recur" }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let recur = task.get("recur");
        match format {
            "indicator" => if recur.is_empty() { "" } else { "R" }.to_string(),
            _ => recur,
        }
    }
}

pub struct ColTags;
impl ColTags { pub fn new() -> Self { ColTags } }
impl Column for ColTags {
    fn name(&self) -> &str { "tags" }
    fn label(&self) -> &str { "Tags" }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let tags = task.get_tags();
        match format {
            "count" => tags.len().to_string(),
            "indicator" => if tags.is_empty() { "" } else { "+" }.to_string(),
            _ => tags.join(" "),
        }
    }
}

pub struct ColDepends;
impl ColDepends { pub fn new() -> Self { ColDepends } }
impl Column for ColDepends {
    fn name(&self) -> &str { "depends" }
    fn label(&self) -> &str { "Deps" }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let deps = task.get_dependency_uuids();
        match format {
            "count" => deps.len().to_string(),
            "indicator" => if deps.is_empty() { "" } else { "D" }.to_string(),
            _ => deps.join(" "),
        }
    }
}

pub struct ColUrgency;
impl ColUrgency { pub fn new() -> Self { ColUrgency } }
impl Column for ColUrgency {
    fn name(&self) -> &str { "urgency" }
    fn label(&self) -> &str { "Urg" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let mut task_clone = task.clone();
        let urgency = task_clone.urgency();
        match format {
            "integer" => (urgency as i32).to_string(),
            _ => format!("{:.2}", urgency),
        }
    }
}

pub struct ColParent;
impl ColParent { pub fn new() -> Self { ColParent } }
impl Column for ColParent {
    fn name(&self) -> &str { "parent" }
    fn label(&self) -> &str { "Parent" }
    fn modifiable(&self) -> bool { false }
    fn render(&self, task: &Task, _ctx: &Context, format: &str) -> String {
        let parent = task.get("parent");
        match format {
            "short" => parent.chars().take(8).collect(),
            _ => parent,
        }
    }
}

// Helper function to render dates
fn render_date(task: &Task, field: &str, ctx: &Context, format: &str) -> String {
    let value = task.get(field);
    if value.is_empty() {
        return String::new();
    }

    // Parse timestamp
    let timestamp: i64 = match value.parse() {
        Ok(t) => t,
        Err(_) => return value,
    };

    use chrono::{TimeZone, Local, Datelike, Timelike};
    let dt = match Local.timestamp_opt(timestamp, 0) {
        chrono::LocalResult::Single(dt) => dt,
        _ => return value,
    };

    match format {
        "julian" => {
            // Julian day number
            let jd = timestamp / 86400 + 2440588;
            jd.to_string()
        }
        "epoch" => timestamp.to_string(),
        "iso" => dt.format("%Y-%m-%dT%H:%M:%S").to_string(),
        "age" => format_age(timestamp),
        "relative" => format_relative(timestamp),
        "remaining" => format_remaining(timestamp),
        "countdown" => format_countdown(timestamp),
        _ => {
            // Default format from config or standard format
            let date_format = ctx.config.get("dateformat.report");
            if date_format.is_empty() {
                dt.format("%Y-%m-%d").to_string()
            } else {
                format_with_pattern(&dt, &date_format)
            }
        }
    }
}

fn format_age(timestamp: i64) -> String {
    let now = chrono::Utc::now().timestamp();
    let diff = now - timestamp;
    format_duration_short(diff)
}

fn format_relative(timestamp: i64) -> String {
    let now = chrono::Utc::now().timestamp();
    let diff = timestamp - now;
    if diff < 0 {
        format!("{} ago", format_duration_short(-diff))
    } else {
        format!("in {}", format_duration_short(diff))
    }
}

fn format_remaining(timestamp: i64) -> String {
    let now = chrono::Utc::now().timestamp();
    let diff = timestamp - now;
    if diff < 0 {
        String::new()
    } else {
        format_duration_short(diff)
    }
}

fn format_countdown(timestamp: i64) -> String {
    let now = chrono::Utc::now().timestamp();
    let diff = timestamp - now;
    format_duration_short(diff.abs())
}

fn format_duration_short(seconds: i64) -> String {
    let days = seconds.abs() / 86400;
    let hours = (seconds.abs() % 86400) / 3600;
    let minutes = (seconds.abs() % 3600) / 60;

    if days > 365 {
        format!("{}y", days / 365)
    } else if days > 30 {
        format!("{}mo", days / 30)
    } else if days > 7 {
        format!("{}w", days / 7)
    } else if days > 0 {
        format!("{}d", days)
    } else if hours > 0 {
        format!("{}h", hours)
    } else if minutes > 0 {
        format!("{}min", minutes)
    } else {
        format!("{}s", seconds.abs())
    }
}

fn format_with_pattern<T: chrono::Datelike + chrono::Timelike>(dt: &T, pattern: &str) -> String {
    // Simple pattern replacement (subset of strftime)
    let mut result = pattern.to_string();
    result = result.replace("%Y", &format!("{:04}", dt.year()));
    result = result.replace("%m", &format!("{:02}", dt.month()));
    result = result.replace("%d", &format!("{:02}", dt.day()));
    result = result.replace("%H", &format!("{:02}", dt.hour()));
    result = result.replace("%M", &format!("{:02}", dt.minute()));
    result = result.replace("%S", &format!("{:02}", dt.second()));
    result = result.replace("%y", &format!("{:02}", dt.year() % 100));
    result
}
