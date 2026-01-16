// Filter system for task filtering

use crate::task::{Status, Task};
use regex::Regex;

pub struct Filter {
    expressions: Vec<FilterExpr>,
}

#[derive(Debug, Clone)]
pub enum FilterExpr {
    // Status filters
    StatusPending,
    StatusCompleted,
    StatusDeleted,
    StatusWaiting,
    StatusRecurring,

    // Attribute filters
    HasAttribute(String),
    NotHasAttribute(String),
    AttributeEquals(String, String),
    AttributeNotEquals(String, String),
    AttributeContains(String, String),
    AttributeRegex(String, String),

    // Tag filters
    HasTag(String),
    NotHasTag(String),

    // Virtual tags
    VirtualActive,
    VirtualBlocked,
    VirtualBlocking,
    VirtualOverdue,
    VirtualReady,
    VirtualScheduled,
    VirtualTagged,
    VirtualToday,
    VirtualTomorrow,
    VirtualWeek,
    VirtualMonth,
    VirtualYear,
    VirtualWaiting,
    VirtualPending,
    VirtualCompleted,
    VirtualDeleted,

    // Negation
    Not(Box<FilterExpr>),

    // Logical operators
    And(Box<FilterExpr>, Box<FilterExpr>),
    Or(Box<FilterExpr>, Box<FilterExpr>),
}

impl Filter {
    pub fn new() -> Self {
        Filter {
            expressions: Vec::new(),
        }
    }

    pub fn parse(filter_str: &str) -> Result<Self, String> {
        let mut filter = Filter::new();

        // Simple parser - split by whitespace
        for token in filter_str.split_whitespace() {
            if let Some(expr) = parse_token(token) {
                filter.expressions.push(expr);
            }
        }

        Ok(filter)
    }

    pub fn matches(&self, task: &Task) -> bool {
        if self.expressions.is_empty() {
            return true;
        }

        // All expressions must match (AND)
        for expr in &self.expressions {
            if !expr.matches(task) {
                return false;
            }
        }

        true
    }
}

impl FilterExpr {
    pub fn matches(&self, task: &Task) -> bool {
        match self {
            FilterExpr::StatusPending => task.get_status() == Status::Pending,
            FilterExpr::StatusCompleted => task.get_status() == Status::Completed,
            FilterExpr::StatusDeleted => task.get_status() == Status::Deleted,
            FilterExpr::StatusWaiting => task.get_status() == Status::Waiting,
            FilterExpr::StatusRecurring => task.get_status() == Status::Recurring,

            FilterExpr::HasAttribute(attr) => task.has(attr),
            FilterExpr::NotHasAttribute(attr) => !task.has(attr),
            FilterExpr::AttributeEquals(attr, value) => {
                task.get(attr).to_lowercase() == value.to_lowercase()
            }
            FilterExpr::AttributeNotEquals(attr, value) => {
                task.get(attr).to_lowercase() != value.to_lowercase()
            }
            FilterExpr::AttributeContains(attr, value) => {
                task.get(attr).to_lowercase().contains(&value.to_lowercase())
            }
            FilterExpr::AttributeRegex(attr, pattern) => {
                if let Ok(re) = Regex::new(pattern) {
                    re.is_match(&task.get(attr))
                } else {
                    false
                }
            }

            FilterExpr::HasTag(tag) => task.has_tag(tag),
            FilterExpr::NotHasTag(tag) => !task.has_tag(tag),

            // Virtual tags
            FilterExpr::VirtualActive => task.has("start"),
            FilterExpr::VirtualBlocked => {
                // Has dependencies that are not completed
                let deps = task.get_dependency_uuids();
                !deps.is_empty()
            }
            FilterExpr::VirtualBlocking => {
                // Other tasks depend on this one
                // This requires access to other tasks, so we can't check here
                false
            }
            FilterExpr::VirtualOverdue => task.is_overdue(),
            FilterExpr::VirtualReady => {
                task.get_status() == Status::Pending
                    && !task.is_waiting()
                    && !task.has("start")
            }
            FilterExpr::VirtualScheduled => task.has("scheduled"),
            FilterExpr::VirtualTagged => !task.get_tags().is_empty(),
            FilterExpr::VirtualToday => is_due_today(task),
            FilterExpr::VirtualTomorrow => is_due_tomorrow(task),
            FilterExpr::VirtualWeek => is_due_this_week(task),
            FilterExpr::VirtualMonth => is_due_this_month(task),
            FilterExpr::VirtualYear => is_due_this_year(task),
            FilterExpr::VirtualWaiting => task.is_waiting(),
            FilterExpr::VirtualPending => task.get_status() == Status::Pending,
            FilterExpr::VirtualCompleted => task.get_status() == Status::Completed,
            FilterExpr::VirtualDeleted => task.get_status() == Status::Deleted,

            FilterExpr::Not(inner) => !inner.matches(task),
            FilterExpr::And(left, right) => left.matches(task) && right.matches(task),
            FilterExpr::Or(left, right) => left.matches(task) || right.matches(task),
        }
    }
}

fn parse_token(token: &str) -> Option<FilterExpr> {
    // Handle status:value
    if token.starts_with("status:") {
        let value = &token[7..];
        return match value.to_lowercase().as_str() {
            "pending" => Some(FilterExpr::StatusPending),
            "completed" => Some(FilterExpr::StatusCompleted),
            "deleted" => Some(FilterExpr::StatusDeleted),
            "waiting" => Some(FilterExpr::StatusWaiting),
            "recurring" => Some(FilterExpr::StatusRecurring),
            _ => None,
        };
    }

    // Handle +tag
    if token.starts_with('+') && token.len() > 1 {
        return Some(FilterExpr::HasTag(token[1..].to_string()));
    }

    // Handle -tag
    if token.starts_with('-') && token.len() > 1 {
        // Check for virtual tags
        let tag = &token[1..];
        match tag.to_uppercase().as_str() {
            "ACTIVE" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualActive))),
            "BLOCKED" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualBlocked))),
            "BLOCKING" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualBlocking))),
            "OVERDUE" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualOverdue))),
            "READY" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualReady))),
            "SCHEDULED" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualScheduled))),
            "TAGGED" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualTagged))),
            "TODAY" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualToday))),
            "TOMORROW" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualTomorrow))),
            "WEEK" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualWeek))),
            "MONTH" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualMonth))),
            "YEAR" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualYear))),
            "WAITING" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualWaiting))),
            "PENDING" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualPending))),
            "COMPLETED" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualCompleted))),
            "DELETED" => return Some(FilterExpr::Not(Box::new(FilterExpr::VirtualDeleted))),
            _ => return Some(FilterExpr::NotHasTag(tag.to_string())),
        }
    }

    // Handle attribute:value
    if let Some(colon_pos) = token.find(':') {
        let attr = &token[..colon_pos];
        let value = &token[colon_pos + 1..];

        if value.is_empty() {
            return Some(FilterExpr::NotHasAttribute(attr.to_string()));
        }

        // Check for operators in value
        if value.starts_with('~') {
            return Some(FilterExpr::AttributeRegex(
                attr.to_string(),
                value[1..].to_string(),
            ));
        }

        if value.starts_with("!=") || value.starts_with(".not:") {
            let actual_value = if value.starts_with("!=") {
                &value[2..]
            } else {
                &value[5..]
            };
            return Some(FilterExpr::AttributeNotEquals(
                attr.to_string(),
                actual_value.to_string(),
            ));
        }

        return Some(FilterExpr::AttributeEquals(
            attr.to_string(),
            value.to_string(),
        ));
    }

    // Handle virtual tags (uppercase)
    match token.to_uppercase().as_str() {
        "ACTIVE" => Some(FilterExpr::VirtualActive),
        "BLOCKED" => Some(FilterExpr::VirtualBlocked),
        "BLOCKING" => Some(FilterExpr::VirtualBlocking),
        "OVERDUE" => Some(FilterExpr::VirtualOverdue),
        "READY" => Some(FilterExpr::VirtualReady),
        "SCHEDULED" => Some(FilterExpr::VirtualScheduled),
        "TAGGED" => Some(FilterExpr::VirtualTagged),
        "TODAY" => Some(FilterExpr::VirtualToday),
        "TOMORROW" => Some(FilterExpr::VirtualTomorrow),
        "WEEK" => Some(FilterExpr::VirtualWeek),
        "MONTH" => Some(FilterExpr::VirtualMonth),
        "YEAR" => Some(FilterExpr::VirtualYear),
        "WAITING" => Some(FilterExpr::VirtualWaiting),
        "PENDING" => Some(FilterExpr::VirtualPending),
        "COMPLETED" => Some(FilterExpr::VirtualCompleted),
        "DELETED" => Some(FilterExpr::VirtualDeleted),
        _ => None,
    }
}

// Helper functions for date comparisons
fn is_due_today(task: &Task) -> bool {
    if let Some(due) = task.data.get("due") {
        if let Ok(timestamp) = due.parse::<i64>() {
            use chrono::{TimeZone, Local, Datelike};
            let due_date = Local.timestamp_opt(timestamp, 0);
            let today = Local::now();
            if let chrono::LocalResult::Single(due) = due_date {
                return due.year() == today.year()
                    && due.month() == today.month()
                    && due.day() == today.day();
            }
        }
    }
    false
}

fn is_due_tomorrow(task: &Task) -> bool {
    if let Some(due) = task.data.get("due") {
        if let Ok(timestamp) = due.parse::<i64>() {
            use chrono::{TimeZone, Local, Datelike, Duration};
            let due_date = Local.timestamp_opt(timestamp, 0);
            let tomorrow = Local::now() + Duration::days(1);
            if let chrono::LocalResult::Single(due) = due_date {
                return due.year() == tomorrow.year()
                    && due.month() == tomorrow.month()
                    && due.day() == tomorrow.day();
            }
        }
    }
    false
}

fn is_due_this_week(task: &Task) -> bool {
    if let Some(due) = task.data.get("due") {
        if let Ok(timestamp) = due.parse::<i64>() {
            let now = chrono::Utc::now().timestamp();
            let week_seconds = 7 * 24 * 60 * 60;
            return timestamp <= now + week_seconds;
        }
    }
    false
}

fn is_due_this_month(task: &Task) -> bool {
    if let Some(due) = task.data.get("due") {
        if let Ok(timestamp) = due.parse::<i64>() {
            use chrono::{TimeZone, Local, Datelike};
            let due_date = Local.timestamp_opt(timestamp, 0);
            let today = Local::now();
            if let chrono::LocalResult::Single(due) = due_date {
                return due.year() == today.year() && due.month() == today.month();
            }
        }
    }
    false
}

fn is_due_this_year(task: &Task) -> bool {
    if let Some(due) = task.data.get("due") {
        if let Ok(timestamp) = due.parse::<i64>() {
            use chrono::{TimeZone, Local, Datelike};
            let due_date = Local.timestamp_opt(timestamp, 0);
            let today = Local::now();
            if let chrono::LocalResult::Single(due) = due_date {
                return due.year() == today.year();
            }
        }
    }
    false
}

impl Default for Filter {
    fn default() -> Self {
        Self::new()
    }
}
