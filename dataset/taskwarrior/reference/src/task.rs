// Task data structure - core task representation

use chrono::{DateTime, Duration as ChronoDuration, Local, TimeZone, Utc};
use serde::{Deserialize, Serialize};
use std::collections::HashMap;
use uuid::Uuid;

use crate::context::Context;
use crate::datetime::Datetime;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum Status {
    Pending,
    Completed,
    Deleted,
    Recurring,
    Waiting,
}

impl Status {
    pub fn from_str(s: &str) -> Option<Status> {
        match s.to_lowercase().as_str() {
            "pending" => Some(Status::Pending),
            "completed" => Some(Status::Completed),
            "deleted" => Some(Status::Deleted),
            "recurring" => Some(Status::Recurring),
            "waiting" => Some(Status::Waiting),
            _ => None,
        }
    }

    pub fn to_str(&self) -> &'static str {
        match self {
            Status::Pending => "pending",
            Status::Completed => "completed",
            Status::Deleted => "deleted",
            Status::Recurring => "recurring",
            Status::Waiting => "waiting",
        }
    }

    pub fn to_short(&self) -> &'static str {
        match self {
            Status::Pending => "P",
            Status::Completed => "C",
            Status::Deleted => "D",
            Status::Recurring => "R",
            Status::Waiting => "W",
        }
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum DateState {
    NotDue,
    AfterToday,
    LaterToday,
    EarlierToday,
    BeforeToday,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ModType {
    Replace,
    Prepend,
    Append,
    Annotate,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Task {
    #[serde(flatten)]
    pub data: HashMap<String, String>,

    #[serde(skip)]
    pub id: i32,

    #[serde(skip)]
    pub urgency_value: f32,

    #[serde(skip)]
    pub recalc_urgency: bool,

    #[serde(skip)]
    pub is_blocked: bool,

    #[serde(skip)]
    pub is_blocking: bool,

    #[serde(skip)]
    pub annotation_count: i32,
}

// Static configuration values
lazy_static::lazy_static! {
    pub static ref DEFAULT_PROJECT: std::sync::RwLock<String> = std::sync::RwLock::new(String::new());
    pub static ref DEFAULT_DUE: std::sync::RwLock<String> = std::sync::RwLock::new(String::new());
    pub static ref DEFAULT_SCHEDULED: std::sync::RwLock<String> = std::sync::RwLock::new(String::new());
    pub static ref SEARCH_CASE_SENSITIVE: std::sync::RwLock<bool> = std::sync::RwLock::new(true);
    pub static ref REGEX_ENABLED: std::sync::RwLock<bool> = std::sync::RwLock::new(true);
    pub static ref ATTRIBUTES: std::sync::RwLock<HashMap<String, String>> = std::sync::RwLock::new(HashMap::new());
    pub static ref COEFFICIENTS: std::sync::RwLock<HashMap<String, f32>> = std::sync::RwLock::new(HashMap::new());
    pub static ref CUSTOM_ORDER: std::sync::RwLock<HashMap<String, Vec<String>>> = std::sync::RwLock::new(HashMap::new());

    pub static ref URGENCY_PROJECT_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(1.0);
    pub static ref URGENCY_ACTIVE_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(4.0);
    pub static ref URGENCY_SCHEDULED_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(5.0);
    pub static ref URGENCY_WAITING_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(-3.0);
    pub static ref URGENCY_BLOCKED_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(-5.0);
    pub static ref URGENCY_ANNOTATIONS_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(1.0);
    pub static ref URGENCY_TAGS_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(1.0);
    pub static ref URGENCY_DUE_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(12.0);
    pub static ref URGENCY_BLOCKING_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(8.0);
    pub static ref URGENCY_AGE_COEFFICIENT: std::sync::RwLock<f32> = std::sync::RwLock::new(2.0);
    pub static ref URGENCY_AGE_MAX: std::sync::RwLock<f32> = std::sync::RwLock::new(365.0);
}

impl Default for Task {
    fn default() -> Self {
        Self::new()
    }
}

impl PartialEq for Task {
    fn eq(&self, other: &Self) -> bool {
        self.data == other.data
    }
}

impl Task {
    pub fn new() -> Self {
        let mut task = Task {
            data: HashMap::new(),
            id: 0,
            urgency_value: 0.0,
            recalc_urgency: true,
            is_blocked: false,
            is_blocking: false,
            annotation_count: 0,
        };

        // Set default values
        let uuid = Uuid::new_v4().to_string();
        task.set("uuid", &uuid);
        task.set("status", "pending");

        let now = Utc::now().timestamp();
        task.set("entry", &now.to_string());

        task
    }

    pub fn from_json(json_str: &str) -> Result<Self, String> {
        let mut task: Task =
            serde_json::from_str(json_str).map_err(|e| format!("JSON parse error: {}", e))?;
        task.recalc_urgency = true;
        task.annotation_count = task.get_annotation_count();
        Ok(task)
    }

    pub fn to_json(&self, decorate: bool) -> String {
        if decorate {
            serde_json::to_string_pretty(&self.data).unwrap_or_default()
        } else {
            serde_json::to_string(&self.data).unwrap_or_default()
        }
    }

    pub fn has(&self, key: &str) -> bool {
        self.data.contains_key(key) && !self.data.get(key).map_or(true, |v| v.is_empty())
    }

    pub fn get(&self, key: &str) -> String {
        self.data.get(key).cloned().unwrap_or_default()
    }

    pub fn get_ref(&self, key: &str) -> &str {
        self.data.get(key).map(|s| s.as_str()).unwrap_or("")
    }

    pub fn get_int(&self, key: &str) -> i64 {
        self.data
            .get(key)
            .and_then(|v| v.parse().ok())
            .unwrap_or(0)
    }

    pub fn get_float(&self, key: &str) -> f32 {
        self.data
            .get(key)
            .and_then(|v| v.parse().ok())
            .unwrap_or(0.0)
    }

    pub fn get_date(&self, key: &str) -> i64 {
        self.get_int(key)
    }

    pub fn set(&mut self, key: &str, value: &str) {
        if value.is_empty() {
            self.data.remove(key);
        } else {
            self.data.insert(key.to_string(), value.to_string());
        }
        self.recalc_urgency = true;
    }

    pub fn set_int(&mut self, key: &str, value: i64) {
        self.set(key, &value.to_string());
    }

    pub fn remove(&mut self, key: &str) {
        self.data.remove(key);
        self.recalc_urgency = true;
    }

    pub fn is_empty(&self) -> bool {
        self.data.is_empty()
    }

    pub fn all(&self) -> Vec<String> {
        self.data.keys().cloned().collect()
    }

    pub fn identifier(&self, shortened: bool) -> String {
        if self.id > 0 {
            self.id.to_string()
        } else if shortened {
            self.get("uuid").chars().take(8).collect()
        } else {
            self.get("uuid")
        }
    }

    pub fn set_as_now(&mut self, key: &str) {
        let now = Utc::now().timestamp();
        self.set(key, &now.to_string());
    }

    // Status methods
    pub fn get_status(&self) -> Status {
        Status::from_str(&self.get("status")).unwrap_or(Status::Pending)
    }

    pub fn set_status(&mut self, status: Status) {
        self.set("status", status.to_str());
    }

    pub fn is_waiting(&self) -> bool {
        if let Some(wait) = self.data.get("wait") {
            if let Ok(wait_time) = wait.parse::<i64>() {
                return wait_time > Utc::now().timestamp();
            }
        }
        false
    }

    // Tag methods
    pub fn get_tag_count(&self) -> i32 {
        self.get_tags().len() as i32
    }

    pub fn has_tag(&self, tag: &str) -> bool {
        self.get_tags().contains(&tag.to_string())
    }

    pub fn get_tags(&self) -> Vec<String> {
        let mut tags = Vec::new();
        for (key, value) in &self.data {
            if key.starts_with("tag_") {
                tags.push(value.clone());
            }
        }

        // Also check the legacy 'tags' field
        if let Some(tags_str) = self.data.get("tags") {
            for tag in tags_str.split(',') {
                let tag = tag.trim();
                if !tag.is_empty() && !tags.contains(&tag.to_string()) {
                    tags.push(tag.to_string());
                }
            }
        }

        tags
    }

    pub fn add_tag(&mut self, tag: &str) {
        if !self.has_tag(tag) {
            let index = self.get_tag_count();
            self.set(&format!("tag_{}", index), tag);
        }
    }

    pub fn remove_tag(&mut self, tag: &str) {
        let mut to_remove = Vec::new();
        for (key, value) in &self.data {
            if key.starts_with("tag_") && value == tag {
                to_remove.push(key.clone());
            }
        }
        for key in to_remove {
            self.data.remove(&key);
        }
    }

    pub fn set_tags(&mut self, tags: &[String]) {
        // Remove existing tags
        let keys_to_remove: Vec<String> = self
            .data
            .keys()
            .filter(|k| k.starts_with("tag_"))
            .cloned()
            .collect();
        for key in keys_to_remove {
            self.data.remove(&key);
        }

        // Add new tags
        for (i, tag) in tags.iter().enumerate() {
            self.set(&format!("tag_{}", i), tag);
        }
    }

    // Annotation methods
    pub fn get_annotation_count(&self) -> i32 {
        self.data
            .keys()
            .filter(|k| k.starts_with("annotation_"))
            .filter(|k| k.ends_with(".description"))
            .count() as i32
    }

    pub fn has_annotations(&self) -> bool {
        self.get_annotation_count() > 0
    }

    pub fn get_annotations(&self) -> HashMap<String, String> {
        let mut annotations = HashMap::new();
        for (key, value) in &self.data {
            if key.starts_with("annotation_") && key.ends_with(".description") {
                let entry_key = key.replace(".description", ".entry");
                if let Some(entry) = self.data.get(&entry_key) {
                    annotations.insert(entry.clone(), value.clone());
                }
            }
        }
        annotations
    }

    pub fn add_annotation(&mut self, description: &str) {
        let now = Utc::now().timestamp();
        let count = self.get_annotation_count();
        self.set(&format!("annotation_{}.entry", count), &now.to_string());
        self.set(&format!("annotation_{}.description", count), description);
        self.annotation_count = count + 1;
    }

    pub fn remove_annotations(&mut self) {
        let keys_to_remove: Vec<String> = self
            .data
            .keys()
            .filter(|k| k.starts_with("annotation_"))
            .cloned()
            .collect();
        for key in keys_to_remove {
            self.data.remove(&key);
        }
        self.annotation_count = 0;
    }

    // Dependency methods
    pub fn get_dependency_uuids(&self) -> Vec<String> {
        let mut deps = Vec::new();
        if let Some(depends) = self.data.get("depends") {
            for dep in depends.split(',') {
                let dep = dep.trim();
                if !dep.is_empty() {
                    deps.push(dep.to_string());
                }
            }
        }
        deps
    }

    pub fn add_dependency(&mut self, uuid: &str) {
        let mut deps = self.get_dependency_uuids();
        if !deps.contains(&uuid.to_string()) {
            deps.push(uuid.to_string());
            self.set("depends", &deps.join(","));
        }
    }

    pub fn remove_dependency(&mut self, uuid: &str) {
        let deps: Vec<String> = self
            .get_dependency_uuids()
            .into_iter()
            .filter(|d| d != uuid)
            .collect();
        if deps.is_empty() {
            self.remove("depends");
        } else {
            self.set("depends", &deps.join(","));
        }
    }

    pub fn has_dependency(&self, uuid: &str) -> bool {
        self.get_dependency_uuids().contains(&uuid.to_string())
    }

    // Date state methods
    pub fn get_date_state(&self, key: &str) -> DateState {
        if let Some(date_str) = self.data.get(key) {
            if let Ok(timestamp) = date_str.parse::<i64>() {
                let now = Utc::now();
                let date = Utc.timestamp_opt(timestamp, 0).single();

                if let Some(date) = date {
                    let today_start = now.date_naive().and_hms_opt(0, 0, 0).unwrap();
                    let today_end = now.date_naive().and_hms_opt(23, 59, 59).unwrap();

                    if date.naive_utc() < today_start {
                        return DateState::BeforeToday;
                    } else if date.naive_utc() > today_end {
                        return DateState::AfterToday;
                    } else if date.naive_utc() < now.naive_utc() {
                        return DateState::EarlierToday;
                    } else {
                        return DateState::LaterToday;
                    }
                }
            }
        }
        DateState::NotDue
    }

    // Due date checking methods
    pub fn is_ready(&self) -> bool {
        let status = self.get_status();
        if status != Status::Pending {
            return false;
        }

        // Check if waiting
        if self.is_waiting() {
            return false;
        }

        // Check if blocked
        if self.is_blocked {
            return false;
        }

        // Check scheduled
        if let Some(scheduled) = self.data.get("scheduled") {
            if let Ok(sched_time) = scheduled.parse::<i64>() {
                if sched_time > Utc::now().timestamp() {
                    return false;
                }
            }
        }

        true
    }

    pub fn is_due(&self) -> bool {
        if let Some(due) = self.data.get("due") {
            if let Ok(due_time) = due.parse::<i64>() {
                let now = Utc::now().timestamp();
                let due_days = 7 * 24 * 60 * 60; // 7 days in seconds
                return due_time <= now + due_days;
            }
        }
        false
    }

    pub fn is_overdue(&self) -> bool {
        if let Some(due) = self.data.get("due") {
            if let Ok(due_time) = due.parse::<i64>() {
                return due_time < Utc::now().timestamp();
            }
        }
        false
    }

    pub fn is_duetoday(&self) -> bool {
        self.get_date_state("due") == DateState::EarlierToday
            || self.get_date_state("due") == DateState::LaterToday
    }

    // Urgency calculation
    pub fn urgency(&mut self) -> f32 {
        if self.recalc_urgency {
            self.urgency_value = self.urgency_c();
            self.recalc_urgency = false;
        }
        self.urgency_value
    }

    pub fn urgency_c(&self) -> f32 {
        let mut urgency = 0.0;

        urgency += self.urgency_project();
        urgency += self.urgency_active();
        urgency += self.urgency_scheduled();
        urgency += self.urgency_waiting();
        urgency += self.urgency_blocked();
        urgency += self.urgency_annotations();
        urgency += self.urgency_tags();
        urgency += self.urgency_due();
        urgency += self.urgency_blocking();
        urgency += self.urgency_age();

        // Add user-defined coefficients
        if let Ok(coefficients) = COEFFICIENTS.read() {
            for (key, coeff) in coefficients.iter() {
                if key.starts_with("urgency.user.tag.") {
                    let tag = key.trim_start_matches("urgency.user.tag.");
                    let tag = tag.trim_end_matches(".coefficient");
                    if self.has_tag(tag) {
                        urgency += coeff;
                    }
                } else if key.starts_with("urgency.user.project.") {
                    let project = key.trim_start_matches("urgency.user.project.");
                    let project = project.trim_end_matches(".coefficient");
                    if self.get("project") == project {
                        urgency += coeff;
                    }
                }
            }
        }

        urgency
    }

    pub fn urgency_project(&self) -> f32 {
        if self.has("project") {
            *URGENCY_PROJECT_COEFFICIENT.read().unwrap()
        } else {
            0.0
        }
    }

    pub fn urgency_active(&self) -> f32 {
        if self.has("start") {
            *URGENCY_ACTIVE_COEFFICIENT.read().unwrap()
        } else {
            0.0
        }
    }

    pub fn urgency_scheduled(&self) -> f32 {
        if let Some(scheduled) = self.data.get("scheduled") {
            if let Ok(sched_time) = scheduled.parse::<i64>() {
                if sched_time <= Utc::now().timestamp() {
                    return *URGENCY_SCHEDULED_COEFFICIENT.read().unwrap();
                }
            }
        }
        0.0
    }

    pub fn urgency_waiting(&self) -> f32 {
        if self.is_waiting() {
            *URGENCY_WAITING_COEFFICIENT.read().unwrap()
        } else {
            0.0
        }
    }

    pub fn urgency_blocked(&self) -> f32 {
        if self.is_blocked {
            *URGENCY_BLOCKED_COEFFICIENT.read().unwrap()
        } else {
            0.0
        }
    }

    pub fn urgency_annotations(&self) -> f32 {
        let count = self.get_annotation_count();
        if count > 0 {
            let coeff = *URGENCY_ANNOTATIONS_COEFFICIENT.read().unwrap();
            (count as f32).min(3.0) * coeff
        } else {
            0.0
        }
    }

    pub fn urgency_tags(&self) -> f32 {
        let count = self.get_tag_count();
        if count > 0 {
            let coeff = *URGENCY_TAGS_COEFFICIENT.read().unwrap();
            (count as f32).min(3.0) * coeff
        } else {
            0.0
        }
    }

    pub fn urgency_due(&self) -> f32 {
        if let Some(due) = self.data.get("due") {
            if let Ok(due_time) = due.parse::<i64>() {
                let now = Utc::now().timestamp();
                let days_overdue = (now - due_time) as f32 / (24.0 * 60.0 * 60.0);

                let coeff = *URGENCY_DUE_COEFFICIENT.read().unwrap();

                // Scale from 0.0 to 1.0 based on how close/overdue
                let factor = if days_overdue >= 7.0 {
                    1.0 // Very overdue
                } else if days_overdue >= 0.0 {
                    0.8 + 0.2 * (days_overdue / 7.0) // Overdue
                } else if days_overdue >= -14.0 {
                    0.2 + 0.6 * (1.0 + days_overdue / 14.0) // Due soon
                } else {
                    0.0 // Not due soon
                };

                return factor * coeff;
            }
        }
        0.0
    }

    pub fn urgency_blocking(&self) -> f32 {
        if self.is_blocking {
            *URGENCY_BLOCKING_COEFFICIENT.read().unwrap()
        } else {
            0.0
        }
    }

    pub fn urgency_age(&self) -> f32 {
        if let Some(entry) = self.data.get("entry") {
            if let Ok(entry_time) = entry.parse::<i64>() {
                let now = Utc::now().timestamp();
                let age_days = (now - entry_time) as f32 / (24.0 * 60.0 * 60.0);
                let max_age = *URGENCY_AGE_MAX.read().unwrap();
                let coeff = *URGENCY_AGE_COEFFICIENT.read().unwrap();

                let factor = (age_days / max_age).min(1.0);
                return factor * coeff;
            }
        }
        0.0
    }

    pub fn urgency_inherit(&self) -> f32 {
        // Would need context to get blocking tasks
        0.0
    }

    // Validation
    pub fn validate(&mut self, apply_default: bool) -> Result<(), String> {
        // Ensure UUID exists
        if !self.has("uuid") {
            let uuid = Uuid::new_v4().to_string();
            self.set("uuid", &uuid);
        }

        // Ensure entry exists
        if !self.has("entry") {
            self.set_as_now("entry");
        }

        // Ensure status exists
        if !self.has("status") {
            self.set("status", "pending");
        }

        // Apply defaults if requested
        if apply_default {
            if !self.has("project") {
                if let Ok(default_project) = DEFAULT_PROJECT.read() {
                    if !default_project.is_empty() {
                        self.set("project", &default_project);
                    }
                }
            }

            if !self.has("due") {
                if let Ok(default_due) = DEFAULT_DUE.read() {
                    if !default_due.is_empty() {
                        // Parse and set default due date
                        self.set("due", &default_due);
                    }
                }
            }
        }

        // Validate recurring task requirements
        if self.has("recur") && !self.has("due") {
            return Err("A recurring task must have a due date.".to_string());
        }

        Ok(())
    }

    pub fn validate_add(&mut self) -> Result<(), String> {
        self.validate(true)?;

        // Additional validation for add
        if !self.has("description") {
            return Err("A task must have a description.".to_string());
        }

        Ok(())
    }

    // Modification
    pub fn modify(&mut self, ctx: &Context, mod_type: ModType, text_required: bool) -> Result<(), String> {
        // Apply modifications from CLI
        for arg in &ctx.cli.modifications {
            if let Some((name, value)) = arg.split_once(':') {
                match mod_type {
                    ModType::Prepend => {
                        if name == "description" {
                            let current = self.get("description");
                            self.set("description", &format!("{} {}", value, current));
                        } else {
                            self.set(name, value);
                        }
                    }
                    ModType::Append => {
                        if name == "description" {
                            let current = self.get("description");
                            self.set("description", &format!("{} {}", current, value));
                        } else {
                            self.set(name, value);
                        }
                    }
                    ModType::Annotate => {
                        if name == "description" {
                            self.add_annotation(value);
                        } else {
                            self.set(name, value);
                        }
                    }
                    ModType::Replace => {
                        self.set(name, value);
                    }
                }
            } else if arg.starts_with('+') {
                // Add tag
                self.add_tag(&arg[1..]);
            } else if arg.starts_with('-') {
                // Remove tag
                self.remove_tag(&arg[1..]);
            } else if !arg.contains(':') {
                // Plain text - treat as description
                match mod_type {
                    ModType::Prepend => {
                        let current = self.get("description");
                        self.set("description", &format!("{} {}", arg, current));
                    }
                    ModType::Append | ModType::Replace => {
                        let current = self.get("description");
                        if current.is_empty() {
                            self.set("description", arg);
                        } else {
                            self.set("description", &format!("{} {}", current, arg));
                        }
                    }
                    ModType::Annotate => {
                        self.add_annotation(arg);
                    }
                }
            }
        }

        if text_required && !self.has("description") {
            return Err("A task must have a description.".to_string());
        }

        Ok(())
    }

    // Diff generation for confirmation
    pub fn diff(&self, after: &Task) -> String {
        let mut diff = String::new();

        // Find changed fields
        for (key, new_value) in &after.data {
            let old_value = self.data.get(key).map(|s| s.as_str()).unwrap_or("");
            if old_value != new_value {
                diff.push_str(&format!(
                    "  - {} will be changed from '{}' to '{}'\n",
                    key, old_value, new_value
                ));
            }
        }

        // Find removed fields
        for (key, old_value) in &self.data {
            if !after.data.contains_key(key) {
                diff.push_str(&format!("  - {} will be removed (was '{}')\n", key, old_value));
            }
        }

        diff
    }

    // Helper methods for tag/dep attribute conversion
    pub fn tag_to_attr(tag: &str) -> String {
        format!("tag_{}", tag)
    }

    pub fn attr_to_tag(attr: &str) -> String {
        attr.trim_start_matches("tag_").to_string()
    }

    pub fn dep_to_attr(dep: &str) -> String {
        format!("dep_{}", dep)
    }

    pub fn attr_to_dep(attr: &str) -> String {
        attr.trim_start_matches("dep_").to_string()
    }

    pub fn is_tag_attr(attr: &str) -> bool {
        attr.starts_with("tag_")
    }

    pub fn is_dep_attr(attr: &str) -> bool {
        attr.starts_with("dep_")
    }

    pub fn is_annotation_attr(attr: &str) -> bool {
        attr.starts_with("annotation_")
    }
}
