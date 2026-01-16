// CLI2 - Command Line Interface parser

use crate::lexer::{Lexer, TokenType};
use std::collections::{HashMap, HashSet};

#[derive(Debug, Clone)]
pub struct Arg {
    pub raw: String,
    pub lextype: TokenType,
    pub tags: HashSet<String>,
    pub attributes: HashMap<String, String>,
}

impl Arg {
    pub fn new(raw: &str, lextype: TokenType) -> Self {
        let mut arg = Arg {
            raw: raw.to_string(),
            lextype,
            tags: HashSet::new(),
            attributes: HashMap::new(),
        };
        arg.attributes.insert("raw".to_string(), raw.to_string());
        arg.decompose();
        arg
    }

    pub fn has_tag(&self, tag: &str) -> bool {
        self.tags.contains(tag)
    }

    pub fn tag(&mut self, tag: &str) {
        self.tags.insert(tag.to_string());
    }

    pub fn untag(&mut self, tag: &str) {
        self.tags.remove(tag);
    }

    pub fn attribute(&self, key: &str) -> String {
        self.attributes.get(key).cloned().unwrap_or_default()
    }

    pub fn set_attribute(&mut self, key: &str, value: &str) {
        self.attributes.insert(key.to_string(), value.to_string());
    }

    pub fn get_token(&self) -> &str {
        &self.raw
    }

    fn decompose(&mut self) {
        match self.lextype {
            TokenType::Pair => {
                if let Some((name, modifier, sep, value)) = Lexer::decompose_pair(&self.raw) {
                    self.set_attribute("name", &name);
                    self.set_attribute("modifier", &modifier);
                    self.set_attribute("separator", &sep);
                    self.set_attribute("value", &value);
                }
            }
            TokenType::Tag => {
                if self.raw.starts_with('+') {
                    let name = self.raw[1..].to_string();
                    self.set_attribute("sign", "+");
                    self.set_attribute("name", &name);
                } else if self.raw.starts_with('-') {
                    let name = self.raw[1..].to_string();
                    self.set_attribute("sign", "-");
                    self.set_attribute("name", &name);
                }
            }
            TokenType::Substitution => {
                if let Some((from, to, flags)) = Lexer::decompose_substitution(&self.raw) {
                    self.set_attribute("from", &from);
                    self.set_attribute("to", &to);
                    self.set_attribute("flags", &flags);
                }
            }
            TokenType::Pattern => {
                if let Some((pattern, flags)) = Lexer::decompose_pattern(&self.raw) {
                    self.set_attribute("pattern", &pattern);
                    self.set_attribute("flags", &flags);
                }
            }
            _ => {}
        }
    }

    pub fn dump(&self) -> String {
        let mut result = format!("A2 '{}' {} [", self.raw, self.lextype.to_string());

        let tags: Vec<&String> = self.tags.iter().collect();
        result.push_str(&tags.iter().map(|s| s.as_str()).collect::<Vec<&str>>().join(", "));
        result.push_str("] {");

        let attrs: Vec<String> = self
            .attributes
            .iter()
            .map(|(k, v)| format!("{}:{}", k, v))
            .collect();
        result.push_str(&attrs.join(", "));
        result.push('}');
        result
    }
}

lazy_static::lazy_static! {
    pub static ref MINIMUM_MATCH_LENGTH: std::sync::RwLock<usize> = std::sync::RwLock::new(2);
}

pub struct CLI2 {
    pub entities: HashMap<String, Vec<String>>,
    pub aliases: HashMap<String, String>,
    pub canonical_cache: HashMap<String, String>,
    pub original_args: Vec<Arg>,
    pub args: Vec<Arg>,
    pub id_ranges: Vec<(String, String)>,
    pub uuid_list: Vec<String>,
    pub command: String,
    pub context_added: bool,

    // Parsed results
    pub filters: Vec<String>,
    pub modifications: Vec<String>,
    pub miscellaneous: Vec<String>,
}

impl Default for CLI2 {
    fn default() -> Self {
        Self::new()
    }
}

impl CLI2 {
    pub fn new() -> Self {
        CLI2 {
            entities: HashMap::new(),
            aliases: HashMap::new(),
            canonical_cache: HashMap::new(),
            original_args: Vec::new(),
            args: Vec::new(),
            id_ranges: Vec::new(),
            uuid_list: Vec::new(),
            command: String::new(),
            context_added: false,
            filters: Vec::new(),
            modifications: Vec::new(),
            miscellaneous: Vec::new(),
        }
    }

    pub fn alias(&mut self, name: &str, value: &str) {
        self.aliases.insert(name.to_string(), value.to_string());
    }

    pub fn entity(&mut self, category: &str, name: &str) {
        self.entities
            .entry(category.to_string())
            .or_default()
            .push(name.to_string());
    }

    pub fn add(&mut self, arg: &str) {
        let mut lexer = Lexer::new(arg);
        while let Some((token, lextype)) = lexer.token() {
            self.args.push(Arg::new(&token, lextype));
        }
    }

    pub fn add_vec(&mut self, args: &[String], offset: usize) {
        for arg in args.iter().skip(offset) {
            self.add(arg);
        }
    }

    pub fn analyze(&mut self) {
        if self.args.is_empty() {
            return;
        }

        self.handle_arg0();
        self.lex_arguments();
        self.demotion();
        self.alias_expansion();
        self.canonicalize_names();
        self.categorize_args();
        self.parenthesize_original_filter();
        self.find_command();
        self.desugar_filter_tags();
        self.find_stray_modifications();
        self.desugar_filter_attributes();
        self.desugar_filter_patterns();
        self.find_ids();
        self.find_uuids();
        self.insert_id_expr();
        self.lex_filter_args();
        self.desugar_filter_plain_args();
        self.insert_junctions();
        self.default_command();

        // Extract filters and modifications
        self.extract_filters_and_modifications();
    }

    fn handle_arg0(&mut self) {
        if !self.args.is_empty() {
            self.args[0].tag("BINARY");
            // Remove the binary name from processing
            if self.args.len() > 1 {
                self.args.remove(0);
            } else {
                self.args.clear();
            }
        }
    }

    fn lex_arguments(&mut self) {
        // Re-lex each argument for proper tokenization
        let mut new_args = Vec::new();
        for arg in &self.args {
            let mut lexer = Lexer::new(&arg.raw);
            while let Some((token, lextype)) = lexer.token() {
                new_args.push(Arg::new(&token, lextype));
            }
        }
        self.args = new_args;
    }

    fn demotion(&mut self) {
        // Handle edge cases and demote certain tokens
        for arg in &mut self.args {
            // If a token looks like an operator but is in a pair context, demote it
            if arg.lextype == TokenType::Op {
                // Keep operators as is for now
            }
        }
    }

    fn alias_expansion(&mut self) {
        // Expand aliases (with safety limit)
        let mut iterations = 0;
        let max_iterations = 10;

        loop {
            let mut expanded = false;
            let mut new_args = Vec::new();

            for arg in &self.args {
                if let Some(alias_value) = self.aliases.get(&arg.raw) {
                    // Expand the alias
                    let mut lexer = Lexer::new(alias_value);
                    while let Some((token, lextype)) = lexer.token() {
                        let mut new_arg = Arg::new(&token, lextype);
                        new_arg.tag("ALIAS");
                        new_args.push(new_arg);
                    }
                    expanded = true;
                } else {
                    new_args.push(arg.clone());
                }
            }

            self.args = new_args;
            iterations += 1;

            if !expanded || iterations >= max_iterations {
                break;
            }
        }
    }

    fn canonicalize_names(&mut self) {
        let min_len = *MINIMUM_MATCH_LENGTH.read().unwrap();

        // First pass: collect canonicalizations
        let canonicalizations: Vec<(usize, Option<String>, Option<String>)> = self.args
            .iter()
            .enumerate()
            .map(|(i, arg)| {
                let raw_canonical = self.find_canonical_from_entities(&arg.raw, min_len);
                let pair_canonical = if arg.lextype == TokenType::Pair {
                    let name = arg.attribute("name");
                    if !name.is_empty() {
                        self.find_canonical_from_entities(&name, min_len)
                    } else {
                        None
                    }
                } else {
                    None
                };
                (i, raw_canonical, pair_canonical)
            })
            .collect();

        // Second pass: apply canonicalizations
        for (i, raw_canonical, pair_canonical) in canonicalizations {
            if let Some(canonical) = raw_canonical {
                self.args[i].set_attribute("canonical", &canonical);
            }
            if let Some(canonical) = pair_canonical {
                self.args[i].set_attribute("canonical", &canonical);
            }
        }
    }

    fn find_canonical_from_entities(&self, name: &str, min_len: usize) -> Option<String> {
        if name.len() < min_len {
            return Some(name.to_string());
        }

        // Check each entity category
        for (_, names) in &self.entities {
            for entity_name in names {
                if entity_name == name {
                    return Some(entity_name.clone());
                }
                if entity_name.starts_with(name) && name.len() >= min_len {
                    return Some(entity_name.clone());
                }
            }
        }
        None
    }

    fn find_canonical(&self, name: &str, min_len: usize) -> Option<String> {
        if name.len() < min_len {
            return Some(name.to_string());
        }

        // Check cache first
        if let Some(cached) = self.canonical_cache.get(name) {
            return Some(cached.clone());
        }

        // Search in entities
        for (_category, names) in &self.entities {
            for entity_name in names {
                if entity_name == name {
                    return Some(entity_name.clone());
                }
                if entity_name.starts_with(name) && name.len() >= min_len {
                    return Some(entity_name.clone());
                }
            }
        }

        None
    }

    fn categorize_args(&mut self) {
        let mut found_command = false;

        for arg in &mut self.args {
            // Check if this is a command
            if !found_command {
                let canonical = arg.attribute("canonical");
                let name = if canonical.is_empty() {
                    &arg.raw
                } else {
                    &canonical
                };

                if let Some(cmds) = self.entities.get("cmd") {
                    if cmds.contains(&name.to_string()) {
                        arg.tag("CMD");
                        found_command = true;
                        continue;
                    }
                }
            }

            // Categorize based on token type
            match arg.lextype {
                TokenType::Pair | TokenType::Tag | TokenType::Pattern | TokenType::Uuid | TokenType::Set => {
                    // Could be filter or modification - need more context
                    if found_command {
                        arg.tag("MODIFICATION");
                    } else {
                        arg.tag("FILTER");
                    }
                }
                TokenType::Op => {
                    arg.tag("FILTER");
                }
                _ => {
                    if found_command {
                        arg.tag("MODIFICATION");
                    } else {
                        arg.tag("FILTER");
                    }
                }
            }
        }
    }

    fn parenthesize_original_filter(&mut self) {
        // Group filter expressions with implicit parentheses
    }

    fn find_command(&mut self) -> bool {
        for arg in &self.args {
            if arg.has_tag("CMD") {
                let canonical = arg.attribute("canonical");
                self.command = if canonical.is_empty() {
                    arg.raw.clone()
                } else {
                    canonical
                };
                return true;
            }
        }
        false
    }

    fn desugar_filter_tags(&mut self) {
        // Convert +tag to tags.contains:tag
        for arg in &mut self.args {
            if arg.has_tag("FILTER") && arg.lextype == TokenType::Tag {
                let sign = arg.attribute("sign");
                let name = arg.attribute("name");

                if sign == "+" {
                    // +tag -> tags.contains:name
                    arg.set_attribute("name", "tags");
                    arg.set_attribute("modifier", "contains");
                    arg.set_attribute("value", &name);
                } else if sign == "-" {
                    // -tag -> tags.not:name
                    arg.set_attribute("name", "tags");
                    arg.set_attribute("modifier", "not");
                    arg.set_attribute("value", &name);
                }
            }
        }
    }

    fn find_stray_modifications(&mut self) {
        // Find modifications that were incorrectly tagged as filters
    }

    fn desugar_filter_attributes(&mut self) {
        // Convert attribute modifiers to expressions
    }

    fn desugar_filter_patterns(&mut self) {
        // Convert /pattern/ to description ~ pattern
    }

    fn find_ids(&mut self) {
        for arg in &self.args {
            if arg.lextype == TokenType::Number || arg.lextype == TokenType::Set {
                let raw = &arg.raw;
                // Check if it's an ID or range
                if Lexer::is_all_digits(raw) {
                    self.id_ranges.push((raw.clone(), raw.clone()));
                } else if raw.contains('-') || raw.contains(',') {
                    // Parse ranges like 1-5 or 1,2,3
                    for part in raw.split(',') {
                        if let Some(dash_pos) = part.find('-') {
                            let start = &part[..dash_pos];
                            let end = &part[dash_pos + 1..];
                            if Lexer::is_all_digits(start) && Lexer::is_all_digits(end) {
                                self.id_ranges.push((start.to_string(), end.to_string()));
                            }
                        } else if Lexer::is_all_digits(part) {
                            self.id_ranges.push((part.to_string(), part.to_string()));
                        }
                    }
                }
            }
        }
    }

    fn find_uuids(&mut self) {
        for arg in &self.args {
            if arg.lextype == TokenType::Uuid {
                self.uuid_list.push(arg.raw.clone());
            }
        }
    }

    fn insert_id_expr(&mut self) {
        // Convert ID filters to expressions
    }

    fn lex_filter_args(&mut self) {
        // Re-lex filter arguments
    }

    fn desugar_filter_plain_args(&mut self) {
        // Convert plain words in filter context to description contains
    }

    fn insert_junctions(&mut self) {
        // Add implicit AND operators between filter elements
    }

    fn default_command(&mut self) {
        if self.command.is_empty() {
            // Default to "next" if there are no arguments
            // or "information" if there are filters
            if self.args.is_empty() || self.args.iter().all(|a| a.has_tag("FILTER")) {
                if self.id_ranges.is_empty() && self.uuid_list.is_empty() {
                    self.command = "next".to_string();
                } else {
                    self.command = "information".to_string();
                }
            }
        }
    }

    fn extract_filters_and_modifications(&mut self) {
        for arg in &self.args {
            if arg.has_tag("FILTER") {
                self.filters.push(arg.raw.clone());
            } else if arg.has_tag("MODIFICATION") {
                self.modifications.push(arg.raw.clone());
            } else if arg.has_tag("MISC") {
                self.miscellaneous.push(arg.raw.clone());
            }
        }
    }

    pub fn add_filter(&mut self, arg: &str) {
        let mut new_arg = Arg::new(arg, TokenType::Word);
        new_arg.tag("FILTER");
        self.args.push(new_arg);
        self.filters.push(arg.to_string());
    }

    pub fn add_modification(&mut self, arg: &str) {
        let mut new_arg = Arg::new(arg, TokenType::Word);
        new_arg.tag("MODIFICATION");
        self.args.push(new_arg);
        self.modifications.push(arg.to_string());
    }

    pub fn prepare_filter(&mut self) {
        // Prepare filter for execution
    }

    pub fn get_words(&self) -> Vec<String> {
        self.miscellaneous.clone()
    }

    pub fn get_miscellaneous(&self) -> Vec<Arg> {
        self.args
            .iter()
            .filter(|a| a.has_tag("MISC"))
            .cloned()
            .collect()
    }

    pub fn get_filter(&self) -> Vec<Arg> {
        self.args
            .iter()
            .filter(|a| a.has_tag("FILTER"))
            .cloned()
            .collect()
    }

    pub fn get_modifications(&self) -> Vec<Arg> {
        self.args
            .iter()
            .filter(|a| a.has_tag("MODIFICATION"))
            .cloned()
            .collect()
    }

    pub fn canonicalize(&self, name: &str, category: &str) -> Option<String> {
        let min_len = *MINIMUM_MATCH_LENGTH.read().unwrap();

        if let Some(names) = self.entities.get(category) {
            for entity_name in names {
                if entity_name == name {
                    return Some(entity_name.clone());
                }
                if entity_name.starts_with(name) && name.len() >= min_len {
                    return Some(entity_name.clone());
                }
            }
        }
        None
    }

    pub fn get_binary(&self) -> String {
        for arg in &self.original_args {
            if arg.has_tag("BINARY") {
                return arg.raw.clone();
            }
        }
        "task".to_string()
    }

    pub fn get_command(&self, canonical: bool) -> &str {
        &self.command
    }

    pub fn dump(&self, title: &str) -> String {
        let mut result = format!("--- {} ---\n", title);

        for (i, arg) in self.args.iter().enumerate() {
            result.push_str(&format!("[{}] {}\n", i, arg.dump()));
        }

        if !self.command.is_empty() {
            result.push_str(&format!("Command: {}\n", self.command));
        }

        if !self.id_ranges.is_empty() {
            result.push_str("ID Ranges: ");
            for (start, end) in &self.id_ranges {
                result.push_str(&format!("{}-{} ", start, end));
            }
            result.push('\n');
        }

        if !self.uuid_list.is_empty() {
            result.push_str(&format!("UUIDs: {:?}\n", self.uuid_list));
        }

        result
    }

    pub fn get_override(args: &[String]) -> Option<String> {
        // Look for rc:<file> override
        for arg in args {
            if arg.starts_with("rc:") {
                return Some(arg[3..].to_string());
            }
        }
        None
    }

    pub fn get_data_location(args: &[String]) -> Option<String> {
        // Look for rc.data.location:<path> override
        for arg in args {
            if arg.starts_with("rc.data.location:") {
                return Some(arg[17..].to_string());
            }
        }
        None
    }

    pub fn apply_overrides(&mut self, args: &[String], config: &mut HashMap<String, String>) {
        // Apply rc.* overrides from command line
        for arg in args {
            if arg.starts_with("rc.") {
                if let Some(eq_pos) = arg.find('=') {
                    let key = &arg[3..eq_pos];
                    let value = &arg[eq_pos + 1..];
                    config.insert(key.to_string(), value.to_string());
                } else if let Some(colon_pos) = arg.find(':') {
                    let key = &arg[3..colon_pos];
                    let value = &arg[colon_pos + 1..];
                    config.insert(key.to_string(), value.to_string());
                }
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_basic_parsing() {
        let mut cli = CLI2::new();
        cli.entity("cmd", "add");
        cli.entity("cmd", "list");
        cli.entity("cmd", "done");

        cli.add("task");
        cli.add("add");
        cli.add("hello world");
        cli.analyze();

        assert_eq!(cli.command, "add");
    }

    #[test]
    fn test_filter_parsing() {
        let mut cli = CLI2::new();
        cli.entity("cmd", "list");
        cli.entity("attribute", "project");
        cli.entity("attribute", "due");

        cli.add("task");
        cli.add("project:home");
        cli.add("list");
        cli.analyze();

        assert_eq!(cli.command, "list");
    }
}
