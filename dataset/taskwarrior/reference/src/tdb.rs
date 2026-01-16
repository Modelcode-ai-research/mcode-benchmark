// TDB2 - Task Database

use crate::task::{Status, Task};
use std::collections::HashMap;
use std::fs::{self, File, OpenOptions};
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};

pub struct TDB2 {
    data_dir: PathBuf,
    pending_file: PathBuf,
    completed_file: PathBuf,
    undo_file: PathBuf,

    // Cached data
    pending_tasks: Option<Vec<Task>>,
    completed_tasks: Option<Vec<Task>>,

    // Changes tracking
    changes: HashMap<String, Task>,

    // Working set (ID to UUID mapping)
    working_set: HashMap<i32, String>,
    next_id: i32,

    read_only: bool,
}

impl TDB2 {
    pub fn new() -> Self {
        TDB2 {
            data_dir: PathBuf::new(),
            pending_file: PathBuf::new(),
            completed_file: PathBuf::new(),
            undo_file: PathBuf::new(),
            pending_tasks: None,
            completed_tasks: None,
            changes: HashMap::new(),
            working_set: HashMap::new(),
            next_id: 1,
            read_only: true,
        }
    }

    pub fn open_replica(
        &mut self,
        data_dir: &Path,
        create_if_missing: bool,
        read_write: bool,
    ) -> Result<(), String> {
        self.data_dir = data_dir.to_path_buf();
        self.pending_file = data_dir.join("pending.data");
        self.completed_file = data_dir.join("completed.data");
        self.undo_file = data_dir.join("undo.data");
        self.read_only = !read_write;

        // Create data directory if needed
        if !data_dir.exists() {
            if create_if_missing {
                fs::create_dir_all(data_dir)
                    .map_err(|e| format!("Failed to create data directory: {}", e))?;
            } else {
                return Err(format!(
                    "Data directory does not exist: {}",
                    data_dir.display()
                ));
            }
        }

        // Load working set and assign IDs
        self.load_working_set()?;

        Ok(())
    }

    pub fn open_replica_in_memory(&mut self) {
        self.pending_tasks = Some(Vec::new());
        self.completed_tasks = Some(Vec::new());
        self.read_only = false;
    }

    fn load_working_set(&mut self) -> Result<(), String> {
        // Load pending tasks and assign IDs
        let pending = self.load_pending_tasks()?;
        self.next_id = 1;

        for task in &pending {
            let uuid = task.get("uuid");
            self.working_set.insert(self.next_id, uuid.clone());
            self.next_id += 1;
        }

        self.pending_tasks = Some(pending);
        Ok(())
    }

    fn load_pending_tasks(&self) -> Result<Vec<Task>, String> {
        self.load_tasks_from_file(&self.pending_file)
    }

    fn load_completed_tasks(&self) -> Result<Vec<Task>, String> {
        self.load_tasks_from_file(&self.completed_file)
    }

    fn load_tasks_from_file(&self, path: &Path) -> Result<Vec<Task>, String> {
        let mut tasks = Vec::new();

        if !path.exists() {
            return Ok(tasks);
        }

        let file =
            File::open(path).map_err(|e| format!("Failed to open {}: {}", path.display(), e))?;
        let reader = BufReader::new(file);

        for line in reader.lines() {
            let line = line.map_err(|e| format!("Failed to read line: {}", e))?;
            let line = line.trim();
            if line.is_empty() {
                continue;
            }

            match Task::from_json(line) {
                Ok(task) => tasks.push(task),
                Err(e) => {
                    // Try legacy format
                    if let Some(task) = self.parse_legacy_task(line) {
                        tasks.push(task);
                    } else {
                        eprintln!("Warning: Failed to parse task: {}", e);
                    }
                }
            }
        }

        Ok(tasks)
    }

    fn parse_legacy_task(&self, line: &str) -> Option<Task> {
        // Parse legacy format: [key:"value" key:"value" ...]
        if !line.starts_with('[') || !line.ends_with(']') {
            return None;
        }

        let content = &line[1..line.len() - 1];
        let mut task = Task::new();

        // Simple key:"value" parser
        let mut chars = content.chars().peekable();
        while chars.peek().is_some() {
            // Skip whitespace
            while chars.peek() == Some(&' ') {
                chars.next();
            }

            // Read key
            let mut key = String::new();
            while let Some(&c) = chars.peek() {
                if c == ':' {
                    chars.next();
                    break;
                }
                key.push(chars.next().unwrap());
            }

            if key.is_empty() {
                break;
            }

            // Expect quote
            if chars.next() != Some('"') {
                continue;
            }

            // Read value
            let mut value = String::new();
            while let Some(c) = chars.next() {
                if c == '"' {
                    break;
                } else if c == '\\' {
                    if let Some(escaped) = chars.next() {
                        value.push(escaped);
                    }
                } else {
                    value.push(c);
                }
            }

            task.set(&key, &value);
        }

        if task.has("uuid") {
            Some(task)
        } else {
            None
        }
    }

    fn save_tasks_to_file(&self, path: &Path, tasks: &[Task]) -> Result<(), String> {
        if self.read_only {
            return Ok(());
        }

        let mut file = OpenOptions::new()
            .write(true)
            .create(true)
            .truncate(true)
            .open(path)
            .map_err(|e| format!("Failed to open {} for writing: {}", path.display(), e))?;

        for task in tasks {
            let json = task.to_json(false);
            writeln!(file, "{}", json)
                .map_err(|e| format!("Failed to write task: {}", e))?;
        }

        Ok(())
    }

    pub fn add(&mut self, task: &mut Task) -> Result<(), String> {
        if self.read_only {
            return Err("Database is read-only".to_string());
        }

        // Assign ID if pending
        let status = task.get_status();
        if status == Status::Pending || status == Status::Waiting {
            task.id = self.next_id;
            self.working_set
                .insert(self.next_id, task.get("uuid"));
            self.next_id += 1;
        }

        // Add to pending tasks
        if let Some(ref mut pending) = self.pending_tasks {
            pending.push(task.clone());
        } else {
            self.pending_tasks = Some(vec![task.clone()]);
        }

        // Track change
        self.changes.insert(task.get("uuid"), task.clone());

        // Save to file
        self.commit()?;

        Ok(())
    }

    pub fn modify(&mut self, task: &Task) -> Result<(), String> {
        if self.read_only {
            return Err("Database is read-only".to_string());
        }

        let uuid = task.get("uuid");

        // Update in pending tasks
        if let Some(ref mut pending) = self.pending_tasks {
            for t in pending.iter_mut() {
                if t.get("uuid") == uuid {
                    *t = task.clone();
                    break;
                }
            }
        }

        // Update in completed tasks if status changed
        let status = task.get_status();
        if status == Status::Completed || status == Status::Deleted {
            // Move from pending to completed
            if let Some(ref mut pending) = self.pending_tasks {
                pending.retain(|t| t.get("uuid") != uuid);
            }

            if let Some(ref mut completed) = self.completed_tasks {
                // Remove old version if exists
                completed.retain(|t| t.get("uuid") != uuid);
                completed.push(task.clone());
            } else {
                self.completed_tasks = Some(vec![task.clone()]);
            }

            // Remove from working set
            let id_to_remove: Option<i32> = self
                .working_set
                .iter()
                .find(|(_, v)| *v == &uuid)
                .map(|(k, _)| *k);
            if let Some(id) = id_to_remove {
                self.working_set.remove(&id);
            }
        }

        // Track change
        self.changes.insert(uuid, task.clone());

        // Save to file
        self.commit()?;

        Ok(())
    }

    pub fn purge(&mut self, task: &Task) -> Result<(), String> {
        if self.read_only {
            return Err("Database is read-only".to_string());
        }

        let uuid = task.get("uuid");

        // Remove from all lists
        if let Some(ref mut pending) = self.pending_tasks {
            pending.retain(|t| t.get("uuid") != uuid);
        }

        if let Some(ref mut completed) = self.completed_tasks {
            completed.retain(|t| t.get("uuid") != uuid);
        }

        // Remove from working set
        let id_to_remove: Option<i32> = self
            .working_set
            .iter()
            .find(|(_, v)| *v == &uuid)
            .map(|(k, _)| *k);
        if let Some(id) = id_to_remove {
            self.working_set.remove(&id);
        }

        // Save to file
        self.commit()?;

        Ok(())
    }

    fn commit(&self) -> Result<(), String> {
        if self.read_only {
            return Ok(());
        }

        if let Some(ref pending) = self.pending_tasks {
            self.save_tasks_to_file(&self.pending_file, pending)?;
        }

        if let Some(ref completed) = self.completed_tasks {
            self.save_tasks_to_file(&self.completed_file, completed)?;
        }

        Ok(())
    }

    pub fn all_tasks(&mut self) -> Vec<Task> {
        let mut all = Vec::new();

        if let Some(ref pending) = self.pending_tasks {
            all.extend(pending.clone());
        }

        if self.completed_tasks.is_none() {
            if let Ok(completed) = self.load_completed_tasks() {
                self.completed_tasks = Some(completed);
            }
        }

        if let Some(ref completed) = self.completed_tasks {
            all.extend(completed.clone());
        }

        // Assign IDs
        for task in &mut all {
            if let Some(id) = self
                .working_set
                .iter()
                .find(|(_, v)| *v == &task.get("uuid"))
                .map(|(k, _)| *k)
            {
                task.id = id;
            }
        }

        all
    }

    pub fn pending_tasks(&mut self) -> Vec<Task> {
        if self.pending_tasks.is_none() {
            if let Ok(pending) = self.load_pending_tasks() {
                self.pending_tasks = Some(pending);
            }
        }

        let mut tasks = self.pending_tasks.clone().unwrap_or_default();

        // Assign IDs
        for task in &mut tasks {
            if let Some(id) = self
                .working_set
                .iter()
                .find(|(_, v)| *v == &task.get("uuid"))
                .map(|(k, _)| *k)
            {
                task.id = id;
            }
        }

        tasks
    }

    pub fn completed_tasks(&mut self) -> Vec<Task> {
        if self.completed_tasks.is_none() {
            if let Ok(completed) = self.load_completed_tasks() {
                self.completed_tasks = Some(completed);
            }
        }

        self.completed_tasks.clone().unwrap_or_default()
    }

    pub fn get_by_id(&mut self, id: i32) -> Option<Task> {
        let uuid = self.working_set.get(&id).cloned();
        if let Some(uuid) = uuid {
            return self.get_by_uuid(&uuid);
        }
        None
    }

    pub fn get_by_uuid(&mut self, uuid: &str) -> Option<Task> {
        // Check pending tasks
        if let Some(ref pending) = self.pending_tasks {
            for task in pending {
                if task.get("uuid") == uuid {
                    let mut task = task.clone();
                    if let Some(id) = self
                        .working_set
                        .iter()
                        .find(|(_, v)| *v == uuid)
                        .map(|(k, _)| *k)
                    {
                        task.id = id;
                    }
                    return Some(task);
                }
            }
        }

        // Check completed tasks
        if self.completed_tasks.is_none() {
            if let Ok(completed) = self.load_completed_tasks() {
                self.completed_tasks = Some(completed);
            }
        }

        if let Some(ref completed) = self.completed_tasks {
            for task in completed {
                if task.get("uuid") == uuid {
                    return Some(task.clone());
                }
            }
        }

        None
    }

    pub fn has(&self, uuid: &str) -> bool {
        if let Some(ref pending) = self.pending_tasks {
            if pending.iter().any(|t| t.get("uuid") == uuid) {
                return true;
            }
        }

        if let Some(ref completed) = self.completed_tasks {
            if completed.iter().any(|t| t.get("uuid") == uuid) {
                return true;
            }
        }

        false
    }

    pub fn uuid(&self, id: i32) -> Option<String> {
        self.working_set.get(&id).cloned()
    }

    pub fn id(&self, uuid: &str) -> Option<i32> {
        self.working_set
            .iter()
            .find(|(_, v)| *v == uuid)
            .map(|(k, _)| *k)
    }

    pub fn latest_id(&self) -> i32 {
        self.next_id - 1
    }

    pub fn gc(&mut self) -> Result<(), String> {
        // Garbage collection - reassign IDs
        if self.read_only {
            return Ok(());
        }

        // Rebuild working set
        self.working_set.clear();
        self.next_id = 1;

        if let Some(ref pending) = self.pending_tasks {
            for task in pending {
                let status = task.get_status();
                if status == Status::Pending || status == Status::Waiting {
                    self.working_set.insert(self.next_id, task.get("uuid"));
                    self.next_id += 1;
                }
            }
        }

        Ok(())
    }

    pub fn siblings(&mut self, task: &Task) -> Vec<Task> {
        let parent = task.get("parent");
        if parent.is_empty() {
            return Vec::new();
        }

        let uuid = task.get("uuid");
        let mut siblings = Vec::new();

        for t in self.pending_tasks() {
            if t.get("parent") == parent && t.get("uuid") != uuid {
                siblings.push(t);
            }
        }

        siblings
    }

    pub fn children(&mut self, task: &Task) -> Vec<Task> {
        let uuid = task.get("uuid");
        let mut children = Vec::new();

        for t in self.pending_tasks() {
            if t.get("parent") == uuid {
                children.push(t);
            }
        }

        children
    }

    pub fn get_changes(&self) -> Vec<Task> {
        self.changes.values().cloned().collect()
    }

    pub fn num_local_changes(&self) -> i32 {
        self.changes.len() as i32
    }

    pub fn num_reverts_possible(&self) -> i32 {
        // Count undo entries
        0
    }

    pub fn invalidate_cached_info(&mut self) {
        self.pending_tasks = None;
        self.completed_tasks = None;
    }

    pub fn expire_tasks(&mut self) -> Result<(), String> {
        // Remove expired tasks (past until date)
        if self.read_only {
            return Ok(());
        }

        let now = chrono::Utc::now().timestamp();
        let mut modified = false;

        if let Some(ref mut pending) = self.pending_tasks {
            let original_len = pending.len();
            pending.retain(|t| {
                if let Some(until) = t.data.get("until") {
                    if let Ok(until_time) = until.parse::<i64>() {
                        return until_time > now;
                    }
                }
                true
            });
            modified = pending.len() != original_len;
        }

        if modified {
            self.commit()?;
        }

        Ok(())
    }
}

impl Default for TDB2 {
    fn default() -> Self {
        Self::new()
    }
}
