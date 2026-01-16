// Lexer - UTF8 lexical analyzer for command line parsing

use std::collections::HashMap;

lazy_static::lazy_static! {
    pub static ref DATE_FORMAT: std::sync::RwLock<String> = std::sync::RwLock::new("Y-M-D".to_string());
    pub static ref MINIMUM_MATCH_LENGTH: std::sync::RwLock<usize> = std::sync::RwLock::new(2);
    pub static ref ATTRIBUTES: std::sync::RwLock<HashMap<String, String>> = std::sync::RwLock::new(HashMap::new());
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum TokenType {
    Uuid,
    Number,
    Hex,
    String,
    Url,
    Pair,
    Set,
    Separator,
    Tag,
    Path,
    Substitution,
    Pattern,
    Op,
    Dom,
    Identifier,
    Word,
    Date,
    Duration,
}

impl TokenType {
    pub fn to_string(&self) -> &'static str {
        match self {
            TokenType::Uuid => "uuid",
            TokenType::Number => "number",
            TokenType::Hex => "hex",
            TokenType::String => "string",
            TokenType::Url => "url",
            TokenType::Pair => "pair",
            TokenType::Set => "set",
            TokenType::Separator => "separator",
            TokenType::Tag => "tag",
            TokenType::Path => "path",
            TokenType::Substitution => "substitution",
            TokenType::Pattern => "pattern",
            TokenType::Op => "op",
            TokenType::Dom => "dom",
            TokenType::Identifier => "identifier",
            TokenType::Word => "word",
            TokenType::Date => "date",
            TokenType::Duration => "duration",
        }
    }
}

pub struct Lexer {
    text: String,
    cursor: usize,
    eos: usize,
}

impl Lexer {
    pub fn new(text: &str) -> Self {
        let text = text.to_string();
        let eos = text.len();
        Lexer {
            text,
            cursor: 0,
            eos,
        }
    }

    pub fn token(&mut self) -> Option<(String, TokenType)> {
        // Skip whitespace
        self.skip_whitespace();

        if self.is_eos() {
            return None;
        }

        // Try each token type in order of precedence
        if let Some(result) = self.is_string() {
            return Some(result);
        }
        if let Some(result) = self.is_uuid() {
            return Some(result);
        }
        if let Some(result) = self.is_date() {
            return Some(result);
        }
        if let Some(result) = self.is_duration() {
            return Some(result);
        }
        if let Some(result) = self.is_url() {
            return Some(result);
        }
        if let Some(result) = self.is_path() {
            return Some(result);
        }
        if let Some(result) = self.is_substitution() {
            return Some(result);
        }
        if let Some(result) = self.is_pattern() {
            return Some(result);
        }
        if let Some(result) = self.is_pair() {
            return Some(result);
        }
        if let Some(result) = self.is_tag() {
            return Some(result);
        }
        if let Some(result) = self.is_operator() {
            return Some(result);
        }
        if let Some(result) = self.is_set() {
            return Some(result);
        }
        if let Some(result) = self.is_hex_number() {
            return Some(result);
        }
        if let Some(result) = self.is_number() {
            return Some(result);
        }
        if let Some(result) = self.is_separator() {
            return Some(result);
        }
        if let Some(result) = self.is_dom() {
            return Some(result);
        }
        if let Some(result) = self.is_identifier() {
            return Some(result);
        }
        if let Some(result) = self.is_word() {
            return Some(result);
        }

        // If nothing matches, advance cursor and return as word
        let start = self.cursor;
        while self.cursor < self.eos {
            let c = self.peek_char();
            if c.is_whitespace() {
                break;
            }
            self.cursor += c.len_utf8();
        }
        Some((self.text[start..self.cursor].to_string(), TokenType::Word))
    }

    fn skip_whitespace(&mut self) {
        while self.cursor < self.eos {
            let c = self.peek_char();
            if !c.is_whitespace() {
                break;
            }
            self.cursor += c.len_utf8();
        }
    }

    fn is_eos(&self) -> bool {
        self.cursor >= self.eos
    }

    fn peek_char(&self) -> char {
        self.text[self.cursor..].chars().next().unwrap_or('\0')
    }

    fn peek_chars(&self, n: usize) -> &str {
        let end = (self.cursor + n).min(self.eos);
        &self.text[self.cursor..end]
    }

    fn is_string(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;
        let first = self.peek_char();

        if first == '"' || first == '\'' {
            let quote = first;
            self.cursor += 1;
            let mut result = String::new();

            while self.cursor < self.eos {
                let c = self.peek_char();
                if c == quote {
                    self.cursor += 1;
                    return Some((result, TokenType::String));
                } else if c == '\\' {
                    self.cursor += 1;
                    if self.cursor < self.eos {
                        let escaped = self.peek_char();
                        match escaped {
                            'n' => result.push('\n'),
                            't' => result.push('\t'),
                            'r' => result.push('\r'),
                            '\\' => result.push('\\'),
                            '"' => result.push('"'),
                            '\'' => result.push('\''),
                            _ => result.push(escaped),
                        }
                        self.cursor += escaped.len_utf8();
                    }
                } else {
                    result.push(c);
                    self.cursor += c.len_utf8();
                }
            }
        }

        self.cursor = start;
        None
    }

    fn is_uuid(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // UUID format: 8-4-4-4-12 or just 8+ hex chars
        let mut hex_count = 0;
        let mut dash_count = 0;

        while self.cursor < self.eos {
            let c = self.peek_char();
            if c.is_ascii_hexdigit() {
                hex_count += 1;
                self.cursor += 1;
            } else if c == '-' && hex_count > 0 {
                dash_count += 1;
                self.cursor += 1;
            } else {
                break;
            }
        }

        // Full UUID: 8-4-4-4-12 = 32 hex + 4 dashes
        // Short UUID: at least 8 chars
        if (hex_count == 32 && dash_count == 4) || (hex_count >= 8 && dash_count == 0) {
            return Some((self.text[start..self.cursor].to_string(), TokenType::Uuid));
        }

        self.cursor = start;
        None
    }

    fn is_number(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;
        let mut has_digit = false;
        let mut has_dot = false;

        // Optional negative sign
        if self.peek_char() == '-' {
            self.cursor += 1;
        }

        while self.cursor < self.eos {
            let c = self.peek_char();
            if c.is_ascii_digit() {
                has_digit = true;
                self.cursor += 1;
            } else if c == '.' && !has_dot {
                has_dot = true;
                self.cursor += 1;
            } else {
                break;
            }
        }

        if has_digit {
            // Make sure it's not followed by letters (would be identifier/word)
            if self.cursor < self.eos {
                let next = self.peek_char();
                if next.is_alphabetic() || next == '_' {
                    self.cursor = start;
                    return None;
                }
            }
            return Some((self.text[start..self.cursor].to_string(), TokenType::Number));
        }

        self.cursor = start;
        None
    }

    fn is_hex_number(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        if self.peek_chars(2) == "0x" || self.peek_chars(2) == "0X" {
            self.cursor += 2;
            let hex_start = self.cursor;

            while self.cursor < self.eos {
                let c = self.peek_char();
                if c.is_ascii_hexdigit() {
                    self.cursor += 1;
                } else {
                    break;
                }
            }

            if self.cursor > hex_start {
                return Some((self.text[start..self.cursor].to_string(), TokenType::Hex));
            }
        }

        self.cursor = start;
        None
    }

    fn is_url(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // Look for protocol
        let protocols = ["http://", "https://", "ftp://", "file://"];
        for proto in &protocols {
            if self.text[self.cursor..].starts_with(proto) {
                self.cursor += proto.len();

                // Consume until whitespace or end
                while self.cursor < self.eos {
                    let c = self.peek_char();
                    if c.is_whitespace() {
                        break;
                    }
                    self.cursor += c.len_utf8();
                }

                return Some((self.text[start..self.cursor].to_string(), TokenType::Url));
            }
        }

        self.cursor = start;
        None
    }

    fn is_pair(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // Look for name:value or name.mod:value
        let mut name_end = self.cursor;
        while name_end < self.eos {
            let c = self.text[name_end..].chars().next().unwrap_or('\0');
            if c == ':' {
                break;
            }
            if c.is_whitespace() || c == '(' || c == ')' {
                name_end = start;
                break;
            }
            name_end += c.len_utf8();
        }

        if name_end > start && name_end < self.eos {
            let next = self.text[name_end..].chars().next().unwrap_or('\0');
            if next == ':' {
                // Found a pair
                self.cursor = name_end + 1;

                // Consume value - could be quoted or unquoted
                if self.peek_char() == '"' || self.peek_char() == '\'' {
                    // Quoted value
                    let quote = self.peek_char();
                    self.cursor += 1;
                    while self.cursor < self.eos {
                        let c = self.peek_char();
                        if c == quote {
                            self.cursor += 1;
                            break;
                        } else if c == '\\' {
                            self.cursor += 1;
                            if self.cursor < self.eos {
                                self.cursor += self.peek_char().len_utf8();
                            }
                        } else {
                            self.cursor += c.len_utf8();
                        }
                    }
                } else {
                    // Unquoted value - consume until whitespace or special char
                    while self.cursor < self.eos {
                        let c = self.peek_char();
                        if c.is_whitespace() || c == ')' {
                            break;
                        }
                        self.cursor += c.len_utf8();
                    }
                }

                return Some((self.text[start..self.cursor].to_string(), TokenType::Pair));
            }
        }

        self.cursor = start;
        None
    }

    fn is_set(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // Number range: 1-5 or 1,2,3,4,5 or 1-3,5,7-9
        let mut found_digit = false;
        let mut found_separator = false;

        while self.cursor < self.eos {
            let c = self.peek_char();
            if c.is_ascii_digit() {
                found_digit = true;
                self.cursor += 1;
            } else if (c == '-' || c == ',') && found_digit {
                found_separator = true;
                self.cursor += 1;
            } else {
                break;
            }
        }

        if found_digit && found_separator && !self.text[start..self.cursor].ends_with(|c| c == '-' || c == ',') {
            return Some((self.text[start..self.cursor].to_string(), TokenType::Set));
        }

        self.cursor = start;
        None
    }

    fn is_separator(&mut self) -> Option<(String, TokenType)> {
        // Check for -- first
        if self.peek_chars(2) == "--" {
            self.cursor += 2;
            return Some(("--".to_string(), TokenType::Separator));
        }

        let c = self.peek_char();
        if c == '(' || c == ')' {
            self.cursor += c.len_utf8();
            return Some((c.to_string(), TokenType::Separator));
        }

        None
    }

    fn is_tag(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;
        let first = self.peek_char();

        if first == '+' || first == '-' {
            self.cursor += 1;

            // Must be followed by identifier chars
            if self.cursor < self.eos {
                let next = self.peek_char();
                if Self::is_identifier_start(next) {
                    while self.cursor < self.eos {
                        let c = self.peek_char();
                        if Self::is_identifier_next(c) {
                            self.cursor += c.len_utf8();
                        } else {
                            break;
                        }
                    }
                    return Some((self.text[start..self.cursor].to_string(), TokenType::Tag));
                }
            }
        }

        self.cursor = start;
        None
    }

    fn is_path(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // Paths start with / or ./ or ../
        if self.peek_char() == '/' || self.peek_chars(2) == "./" || self.peek_chars(3) == "../" {
            while self.cursor < self.eos {
                let c = self.peek_char();
                if c.is_whitespace() {
                    break;
                }
                self.cursor += c.len_utf8();
            }
            return Some((self.text[start..self.cursor].to_string(), TokenType::Path));
        }

        self.cursor = start;
        None
    }

    fn is_substitution(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        if self.peek_char() == '/' {
            self.cursor += 1;
            let mut slash_count = 1;

            while self.cursor < self.eos {
                let c = self.peek_char();
                if c == '/' {
                    slash_count += 1;
                    self.cursor += 1;
                    if slash_count >= 3 {
                        // Check for optional 'g' flag
                        if self.cursor < self.eos && self.peek_char() == 'g' {
                            self.cursor += 1;
                        }
                        return Some((
                            self.text[start..self.cursor].to_string(),
                            TokenType::Substitution,
                        ));
                    }
                } else if c == '\\' {
                    self.cursor += 1;
                    if self.cursor < self.eos {
                        self.cursor += self.peek_char().len_utf8();
                    }
                } else {
                    self.cursor += c.len_utf8();
                }
            }
        }

        self.cursor = start;
        None
    }

    fn is_pattern(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        if self.peek_char() == '/' {
            self.cursor += 1;

            while self.cursor < self.eos {
                let c = self.peek_char();
                if c == '/' {
                    self.cursor += 1;
                    return Some((self.text[start..self.cursor].to_string(), TokenType::Pattern));
                } else if c == '\\' {
                    self.cursor += 1;
                    if self.cursor < self.eos {
                        self.cursor += self.peek_char().len_utf8();
                    }
                } else {
                    self.cursor += c.len_utf8();
                }
            }
        }

        self.cursor = start;
        None
    }

    fn is_operator(&mut self) -> Option<(String, TokenType)> {
        // Three-char operators
        let ops3 = ["!==", "===", "and", "xor", "not"];
        for op in &ops3 {
            if self.text[self.cursor..].to_lowercase().starts_with(op) {
                // Check it's a word boundary
                let end = self.cursor + op.len();
                if end >= self.eos || !Self::is_identifier_next(self.text[end..].chars().next().unwrap_or('\0')) {
                    self.cursor = end;
                    return Some((op.to_string(), TokenType::Op));
                }
            }
        }

        // Two-char operators
        let ops2 = ["<=", ">=", "==", "!=", "!~", "=~", "&&", "||", "or"];
        for op in &ops2 {
            if self.text[self.cursor..].starts_with(op) {
                self.cursor += op.len();
                return Some((op.to_string(), TokenType::Op));
            }
        }

        // Single-char operators
        let c = self.peek_char();
        if matches!(c, '<' | '>' | '=' | '!' | '(' | ')' | '+' | '-' | '*' | '/' | '%' | '^') {
            // Special case: + and - can be tags
            if c == '+' || c == '-' {
                let next_idx = self.cursor + 1;
                if next_idx < self.eos {
                    let next = self.text[next_idx..].chars().next().unwrap_or('\0');
                    if Self::is_identifier_start(next) {
                        return None; // It's a tag, not an operator
                    }
                }
            }
            self.cursor += 1;
            return Some((c.to_string(), TokenType::Op));
        }

        None
    }

    fn is_dom(&mut self) -> Option<(String, TokenType)> {
        // DOM references like system.os, rc.name, etc.
        let start = self.cursor;

        if let Some(result) = self.is_identifier() {
            if result.0.contains('.') && Self::is_dom_string(&result.0) {
                return Some((result.0, TokenType::Dom));
            }
            // Reset if not a DOM
            self.cursor = start;
        }

        None
    }

    fn is_identifier(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        if !Self::is_identifier_start(self.peek_char()) {
            return None;
        }

        while self.cursor < self.eos {
            let c = self.peek_char();
            if Self::is_identifier_next(c) {
                self.cursor += c.len_utf8();
            } else {
                break;
            }
        }

        if self.cursor > start {
            return Some((
                self.text[start..self.cursor].to_string(),
                TokenType::Identifier,
            ));
        }

        self.cursor = start;
        None
    }

    fn is_word(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        while self.cursor < self.eos {
            let c = self.peek_char();
            if c.is_whitespace() {
                break;
            }
            self.cursor += c.len_utf8();
        }

        if self.cursor > start {
            return Some((self.text[start..self.cursor].to_string(), TokenType::Word));
        }

        None
    }

    fn is_date(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // Try to parse date-like patterns
        // ISO format: 2021-01-15, 2021-01-15T12:30:00
        // Named dates: today, tomorrow, monday, etc.

        // Check for named dates first
        let named_dates = [
            "now",
            "today",
            "yesterday",
            "tomorrow",
            "monday",
            "tuesday",
            "wednesday",
            "thursday",
            "friday",
            "saturday",
            "sunday",
            "mon",
            "tue",
            "wed",
            "thu",
            "fri",
            "sat",
            "sun",
            "eod",
            "eow",
            "eom",
            "eoq",
            "eoy",
            "sod",
            "sow",
            "som",
            "soq",
            "soy",
        ];

        for name in &named_dates {
            if self.text[self.cursor..].to_lowercase().starts_with(name) {
                let end = self.cursor + name.len();
                if end >= self.eos
                    || !Self::is_identifier_next(self.text[end..].chars().next().unwrap_or('\0'))
                {
                    self.cursor = end;
                    return Some((self.text[start..self.cursor].to_string(), TokenType::Date));
                }
            }
        }

        // ISO date format: YYYY-MM-DD
        if self.eos - self.cursor >= 10 {
            let potential = &self.text[self.cursor..self.cursor + 10];
            if potential.chars().enumerate().all(|(i, c)| {
                match i {
                    0..=3 => c.is_ascii_digit(),
                    4 => c == '-',
                    5..=6 => c.is_ascii_digit(),
                    7 => c == '-',
                    8..=9 => c.is_ascii_digit(),
                    _ => false,
                }
            }) {
                self.cursor += 10;
                // Check for time portion
                if self.cursor < self.eos && self.peek_char() == 'T' {
                    self.cursor += 1;
                    while self.cursor < self.eos {
                        let c = self.peek_char();
                        if c.is_ascii_digit() || c == ':' || c == 'Z' || c == '+' || c == '-' {
                            self.cursor += 1;
                        } else {
                            break;
                        }
                    }
                }
                return Some((self.text[start..self.cursor].to_string(), TokenType::Date));
            }
        }

        self.cursor = start;
        None
    }

    fn is_duration(&mut self) -> Option<(String, TokenType)> {
        let start = self.cursor;

        // Duration patterns: 1d, 2w, 3mo, 1y, PT1H30M
        let mut has_number = false;
        let mut has_unit = false;

        // Optional negative sign
        if self.peek_char() == '-' {
            self.cursor += 1;
        }

        // Number part
        while self.cursor < self.eos {
            let c = self.peek_char();
            if c.is_ascii_digit() {
                has_number = true;
                self.cursor += 1;
            } else {
                break;
            }
        }

        // Unit part
        if has_number && self.cursor < self.eos {
            let unit_start = self.cursor;
            while self.cursor < self.eos {
                let c = self.peek_char();
                if c.is_alphabetic() {
                    self.cursor += c.len_utf8();
                } else {
                    break;
                }
            }

            if self.cursor > unit_start {
                let unit = &self.text[unit_start..self.cursor].to_lowercase();
                let valid_units = [
                    "s", "sec", "second", "seconds", "min", "minute", "minutes", "h", "hr", "hour",
                    "hours", "d", "day", "days", "w", "wk", "week", "weeks", "m", "mo", "month",
                    "months", "q", "qtr", "quarter", "quarters", "y", "yr", "year", "years",
                ];
                if valid_units.contains(&unit.as_str()) {
                    has_unit = true;
                }
            }
        }

        if has_number && has_unit {
            return Some((
                self.text[start..self.cursor].to_string(),
                TokenType::Duration,
            ));
        }

        self.cursor = start;
        None
    }

    // Static helper functions
    pub fn is_identifier_start(c: char) -> bool {
        c.is_alphabetic() || c == '_'
    }

    pub fn is_identifier_next(c: char) -> bool {
        c.is_alphanumeric() || c == '_' || c == '.'
    }

    pub fn is_dom_string(s: &str) -> bool {
        // DOM references include system., rc., context.
        s.starts_with("system.")
            || s.starts_with("rc.")
            || s.starts_with("context.")
            || s.contains(".entry")
            || s.contains(".description")
            || s.contains(".status")
            || s.contains(".due")
            || s.contains(".urgency")
    }

    pub fn is_all_digits(s: &str) -> bool {
        !s.is_empty() && s.chars().all(|c| c.is_ascii_digit())
    }

    pub fn dequote(s: &str) -> String {
        let s = s.trim();
        if s.len() >= 2 {
            let first = s.chars().next().unwrap();
            let last = s.chars().last().unwrap();
            if (first == '"' && last == '"') || (first == '\'' && last == '\'') {
                return s[1..s.len() - 1].to_string();
            }
        }
        s.to_string()
    }

    pub fn was_quoted(s: &str) -> bool {
        let s = s.trim();
        if s.len() >= 2 {
            let first = s.chars().next().unwrap();
            let last = s.chars().last().unwrap();
            return (first == '"' && last == '"') || (first == '\'' && last == '\'');
        }
        false
    }

    pub fn decompose_pair(s: &str) -> Option<(String, String, String, String)> {
        // Returns (name, modifier, separator, value)
        if let Some(colon_pos) = s.find(':') {
            let name_part = &s[..colon_pos];
            let value = &s[colon_pos + 1..];

            // Check for modifier (name.modifier:value)
            if let Some(dot_pos) = name_part.rfind('.') {
                let name = &name_part[..dot_pos];
                let modifier = &name_part[dot_pos + 1..];
                return Some((
                    name.to_string(),
                    modifier.to_string(),
                    ":".to_string(),
                    Self::dequote(value),
                ));
            }

            return Some((
                name_part.to_string(),
                String::new(),
                ":".to_string(),
                Self::dequote(value),
            ));
        }
        None
    }

    pub fn decompose_substitution(s: &str) -> Option<(String, String, String)> {
        // Returns (from, to, flags)
        if s.starts_with('/') {
            let parts: Vec<&str> = s[1..].split('/').collect();
            if parts.len() >= 2 {
                let from = parts[0].to_string();
                let to = parts[1].to_string();
                let flags = if parts.len() > 2 { parts[2].to_string() } else { String::new() };
                return Some((from, to, flags));
            }
        }
        None
    }

    pub fn decompose_pattern(s: &str) -> Option<(String, String)> {
        // Returns (pattern, flags)
        if s.starts_with('/') && s.len() > 2 {
            if let Some(end) = s[1..].find('/') {
                let pattern = s[1..end + 1].to_string();
                let flags = s[end + 2..].to_string();
                return Some((pattern, flags));
            }
        }
        None
    }

    pub fn lower_case(s: &str) -> String {
        s.to_lowercase()
    }

    pub fn trim(s: &str) -> String {
        s.trim().to_string()
    }

    pub fn trim_left(s: &str) -> String {
        s.trim_start().to_string()
    }

    pub fn trim_right(s: &str) -> String {
        s.trim_end().to_string()
    }

    pub fn commify(s: &str) -> String {
        // Add commas to numbers: 1234567 -> 1,234,567
        let s = s.trim();
        if let Ok(n) = s.parse::<i64>() {
            let negative = n < 0;
            let n = n.abs();
            let s = n.to_string();
            let mut result = String::new();
            for (i, c) in s.chars().rev().enumerate() {
                if i > 0 && i % 3 == 0 {
                    result.push(',');
                }
                result.push(c);
            }
            let result: String = result.chars().rev().collect();
            if negative {
                format!("-{}", result)
            } else {
                result
            }
        } else {
            s.to_string()
        }
    }

    pub fn common_length(a: &str, b: &str) -> usize {
        a.chars()
            .zip(b.chars())
            .take_while(|(a, b)| a == b)
            .count()
    }

    pub fn split(s: &str) -> Vec<String> {
        let mut result = Vec::new();
        let mut lexer = Lexer::new(s);
        while let Some((token, _)) = lexer.token() {
            result.push(token);
        }
        result
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_basic_tokens() {
        let mut lexer = Lexer::new("add hello world");
        assert_eq!(lexer.token(), Some(("add".to_string(), TokenType::Identifier)));
        assert_eq!(lexer.token(), Some(("hello".to_string(), TokenType::Identifier)));
        assert_eq!(lexer.token(), Some(("world".to_string(), TokenType::Identifier)));
        assert_eq!(lexer.token(), None);
    }

    #[test]
    fn test_pairs() {
        let mut lexer = Lexer::new("project:home due:tomorrow");
        assert_eq!(lexer.token(), Some(("project:home".to_string(), TokenType::Pair)));
        assert_eq!(lexer.token(), Some(("due:tomorrow".to_string(), TokenType::Pair)));
    }

    #[test]
    fn test_tags() {
        let mut lexer = Lexer::new("+home -work");
        assert_eq!(lexer.token(), Some(("+home".to_string(), TokenType::Tag)));
        assert_eq!(lexer.token(), Some(("-work".to_string(), TokenType::Tag)));
    }
}
