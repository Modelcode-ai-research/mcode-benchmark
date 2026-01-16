// Variant - Polymorphic value type for expressions

use chrono::{TimeZone, Utc};
use regex::Regex;
use std::cmp::Ordering;

lazy_static::lazy_static! {
    pub static ref SEARCH_CASE_SENSITIVE: std::sync::RwLock<bool> = std::sync::RwLock::new(true);
    pub static ref SEARCH_USING_REGEX: std::sync::RwLock<bool> = std::sync::RwLock::new(true);
    pub static ref DATE_FORMAT: std::sync::RwLock<String> = std::sync::RwLock::new("Y-M-D".to_string());
}

#[derive(Debug, Clone)]
pub enum Variant {
    Boolean(bool),
    Integer(i64),
    Real(f64),
    String(String),
    Date(i64),    // Unix timestamp
    Duration(i64), // Seconds
}

impl Default for Variant {
    fn default() -> Self {
        Variant::Boolean(false)
    }
}

impl From<bool> for Variant {
    fn from(value: bool) -> Self {
        Variant::Boolean(value)
    }
}

impl From<i64> for Variant {
    fn from(value: i64) -> Self {
        Variant::Integer(value)
    }
}

impl From<f64> for Variant {
    fn from(value: f64) -> Self {
        Variant::Real(value)
    }
}

impl From<&str> for Variant {
    fn from(value: &str) -> Self {
        Variant::String(value.to_string())
    }
}

impl From<String> for Variant {
    fn from(value: String) -> Self {
        Variant::String(value)
    }
}

impl PartialEq for Variant {
    fn eq(&self, other: &Self) -> bool {
        match (self, other) {
            (Variant::Boolean(a), Variant::Boolean(b)) => a == b,
            (Variant::Integer(a), Variant::Integer(b)) => a == b,
            (Variant::Real(a), Variant::Real(b)) => (a - b).abs() < f64::EPSILON,
            (Variant::String(a), Variant::String(b)) => {
                let case_sensitive = *SEARCH_CASE_SENSITIVE.read().unwrap();
                if case_sensitive {
                    a == b
                } else {
                    a.to_lowercase() == b.to_lowercase()
                }
            }
            (Variant::Date(a), Variant::Date(b)) => a == b,
            (Variant::Duration(a), Variant::Duration(b)) => a == b,
            // Cross-type comparisons
            (Variant::Integer(a), Variant::Real(b)) => (*a as f64 - b).abs() < f64::EPSILON,
            (Variant::Real(a), Variant::Integer(b)) => (a - *b as f64).abs() < f64::EPSILON,
            _ => false,
        }
    }
}

impl PartialOrd for Variant {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        match (self, other) {
            (Variant::Boolean(a), Variant::Boolean(b)) => a.partial_cmp(b),
            (Variant::Integer(a), Variant::Integer(b)) => a.partial_cmp(b),
            (Variant::Real(a), Variant::Real(b)) => a.partial_cmp(b),
            (Variant::String(a), Variant::String(b)) => {
                let case_sensitive = *SEARCH_CASE_SENSITIVE.read().unwrap();
                if case_sensitive {
                    a.partial_cmp(b)
                } else {
                    a.to_lowercase().partial_cmp(&b.to_lowercase())
                }
            }
            (Variant::Date(a), Variant::Date(b)) => a.partial_cmp(b),
            (Variant::Duration(a), Variant::Duration(b)) => a.partial_cmp(b),
            // Cross-type comparisons
            (Variant::Integer(a), Variant::Real(b)) => (*a as f64).partial_cmp(b),
            (Variant::Real(a), Variant::Integer(b)) => a.partial_cmp(&(*b as f64)),
            _ => None,
        }
    }
}

impl Variant {
    pub fn new_boolean(value: bool) -> Self {
        Variant::Boolean(value)
    }

    pub fn new_integer(value: i64) -> Self {
        Variant::Integer(value)
    }

    pub fn new_real(value: f64) -> Self {
        Variant::Real(value)
    }

    pub fn new_string(value: &str) -> Self {
        Variant::String(value.to_string())
    }

    pub fn new_date(value: i64) -> Self {
        Variant::Date(value)
    }

    pub fn new_duration(value: i64) -> Self {
        Variant::Duration(value)
    }

    pub fn is_boolean(&self) -> bool {
        matches!(self, Variant::Boolean(_))
    }

    pub fn is_integer(&self) -> bool {
        matches!(self, Variant::Integer(_))
    }

    pub fn is_real(&self) -> bool {
        matches!(self, Variant::Real(_))
    }

    pub fn is_string(&self) -> bool {
        matches!(self, Variant::String(_))
    }

    pub fn is_date(&self) -> bool {
        matches!(self, Variant::Date(_))
    }

    pub fn is_duration(&self) -> bool {
        matches!(self, Variant::Duration(_))
    }

    pub fn to_boolean(&self) -> bool {
        match self {
            Variant::Boolean(b) => *b,
            Variant::Integer(i) => *i != 0,
            Variant::Real(r) => *r != 0.0,
            Variant::String(s) => !s.is_empty() && s != "0" && s.to_lowercase() != "false",
            Variant::Date(d) => *d != 0,
            Variant::Duration(d) => *d != 0,
        }
    }

    pub fn to_integer(&self) -> i64 {
        match self {
            Variant::Boolean(b) => {
                if *b {
                    1
                } else {
                    0
                }
            }
            Variant::Integer(i) => *i,
            Variant::Real(r) => *r as i64,
            Variant::String(s) => s.parse().unwrap_or(0),
            Variant::Date(d) => *d,
            Variant::Duration(d) => *d,
        }
    }

    pub fn to_real(&self) -> f64 {
        match self {
            Variant::Boolean(b) => {
                if *b {
                    1.0
                } else {
                    0.0
                }
            }
            Variant::Integer(i) => *i as f64,
            Variant::Real(r) => *r,
            Variant::String(s) => s.parse().unwrap_or(0.0),
            Variant::Date(d) => *d as f64,
            Variant::Duration(d) => *d as f64,
        }
    }

    pub fn to_string_value(&self) -> String {
        match self {
            Variant::Boolean(b) => {
                if *b {
                    "true".to_string()
                } else {
                    "false".to_string()
                }
            }
            Variant::Integer(i) => i.to_string(),
            Variant::Real(r) => format!("{:.6}", r),
            Variant::String(s) => s.clone(),
            Variant::Date(d) => {
                if let Some(dt) = Utc.timestamp_opt(*d, 0).single() {
                    dt.format("%Y-%m-%d").to_string()
                } else {
                    d.to_string()
                }
            }
            Variant::Duration(d) => format_duration(*d),
        }
    }

    // Alias methods for compatibility
    pub fn get_bool(&self) -> bool {
        self.to_boolean()
    }

    pub fn get_float(&self) -> f64 {
        self.to_real()
    }

    pub fn get_string(&self) -> String {
        self.to_string_value()
    }

    pub fn is_numeric(&self) -> bool {
        matches!(self, Variant::Integer(_) | Variant::Real(_))
    }

    // Arithmetic operations
    pub fn add(&self, other: &Variant) -> Variant {
        match (self, other) {
            (Variant::Integer(a), Variant::Integer(b)) => Variant::Integer(a + b),
            (Variant::Real(a), Variant::Real(b)) => Variant::Real(a + b),
            (Variant::Integer(a), Variant::Real(b)) => Variant::Real(*a as f64 + b),
            (Variant::Real(a), Variant::Integer(b)) => Variant::Real(a + *b as f64),
            (Variant::String(a), Variant::String(b)) => Variant::String(format!("{}{}", a, b)),
            (Variant::Date(a), Variant::Duration(b)) => Variant::Date(a + b),
            (Variant::Duration(a), Variant::Date(b)) => Variant::Date(a + b),
            (Variant::Duration(a), Variant::Duration(b)) => Variant::Duration(a + b),
            _ => Variant::Real(self.to_real() + other.to_real()),
        }
    }

    pub fn subtract(&self, other: &Variant) -> Variant {
        match (self, other) {
            (Variant::Integer(a), Variant::Integer(b)) => Variant::Integer(a - b),
            (Variant::Real(a), Variant::Real(b)) => Variant::Real(a - b),
            (Variant::Integer(a), Variant::Real(b)) => Variant::Real(*a as f64 - b),
            (Variant::Real(a), Variant::Integer(b)) => Variant::Real(a - *b as f64),
            (Variant::Date(a), Variant::Date(b)) => Variant::Duration(a - b),
            (Variant::Date(a), Variant::Duration(b)) => Variant::Date(a - b),
            (Variant::Duration(a), Variant::Duration(b)) => Variant::Duration(a - b),
            _ => Variant::Real(self.to_real() - other.to_real()),
        }
    }

    pub fn multiply(&self, other: &Variant) -> Variant {
        match (self, other) {
            (Variant::Integer(a), Variant::Integer(b)) => Variant::Integer(a * b),
            (Variant::Real(a), Variant::Real(b)) => Variant::Real(a * b),
            (Variant::Integer(a), Variant::Real(b)) => Variant::Real(*a as f64 * b),
            (Variant::Real(a), Variant::Integer(b)) => Variant::Real(a * *b as f64),
            _ => Variant::Real(self.to_real() * other.to_real()),
        }
    }

    pub fn divide(&self, other: &Variant) -> Variant {
        let divisor = other.to_real();
        if divisor == 0.0 {
            return Variant::Real(f64::NAN);
        }
        match (self, other) {
            (Variant::Integer(a), Variant::Integer(b)) => {
                if a % b == 0 {
                    Variant::Integer(a / b)
                } else {
                    Variant::Real(*a as f64 / *b as f64)
                }
            }
            _ => Variant::Real(self.to_real() / divisor),
        }
    }

    pub fn modulo(&self, other: &Variant) -> Variant {
        match (self, other) {
            (Variant::Integer(a), Variant::Integer(b)) => {
                if *b == 0 {
                    Variant::Integer(0)
                } else {
                    Variant::Integer(a % b)
                }
            }
            _ => {
                let b = other.to_real();
                if b == 0.0 {
                    Variant::Real(f64::NAN)
                } else {
                    Variant::Real(self.to_real() % b)
                }
            }
        }
    }

    // Logical operations
    pub fn logical_and(&self, other: &Variant) -> Variant {
        Variant::Boolean(self.to_boolean() && other.to_boolean())
    }

    pub fn logical_or(&self, other: &Variant) -> Variant {
        Variant::Boolean(self.to_boolean() || other.to_boolean())
    }

    pub fn logical_xor(&self, other: &Variant) -> Variant {
        Variant::Boolean(self.to_boolean() != other.to_boolean())
    }

    pub fn logical_not(&self) -> Variant {
        Variant::Boolean(!self.to_boolean())
    }

    // Comparison operations
    pub fn less_than(&self, other: &Variant) -> Variant {
        Variant::Boolean(self.partial_cmp(other) == Some(Ordering::Less))
    }

    pub fn less_than_or_equal(&self, other: &Variant) -> Variant {
        Variant::Boolean(matches!(
            self.partial_cmp(other),
            Some(Ordering::Less) | Some(Ordering::Equal)
        ))
    }

    pub fn greater_than(&self, other: &Variant) -> Variant {
        Variant::Boolean(self.partial_cmp(other) == Some(Ordering::Greater))
    }

    pub fn greater_than_or_equal(&self, other: &Variant) -> Variant {
        Variant::Boolean(matches!(
            self.partial_cmp(other),
            Some(Ordering::Greater) | Some(Ordering::Equal)
        ))
    }

    pub fn equal(&self, other: &Variant) -> Variant {
        Variant::Boolean(self == other)
    }

    pub fn not_equal(&self, other: &Variant) -> Variant {
        Variant::Boolean(self != other)
    }

    // Regex operations
    pub fn match_regex(&self, other: &Variant) -> Variant {
        let text = self.to_string_value();
        let pattern = other.to_string_value();

        let case_sensitive = *SEARCH_CASE_SENSITIVE.read().unwrap();
        let using_regex = *SEARCH_USING_REGEX.read().unwrap();

        if using_regex {
            let pattern = if case_sensitive {
                pattern
            } else {
                format!("(?i){}", pattern)
            };
            match Regex::new(&pattern) {
                Ok(re) => Variant::Boolean(re.is_match(&text)),
                Err(_) => Variant::Boolean(false),
            }
        } else {
            // Simple substring match
            if case_sensitive {
                Variant::Boolean(text.contains(&pattern))
            } else {
                Variant::Boolean(text.to_lowercase().contains(&pattern.to_lowercase()))
            }
        }
    }

    pub fn no_match_regex(&self, other: &Variant) -> Variant {
        let result = self.match_regex(other);
        result.logical_not()
    }
}

fn format_duration(seconds: i64) -> String {
    let mut remaining = seconds.abs();
    let mut parts = Vec::new();

    let years = remaining / (365 * 24 * 60 * 60);
    remaining %= 365 * 24 * 60 * 60;

    let months = remaining / (30 * 24 * 60 * 60);
    remaining %= 30 * 24 * 60 * 60;

    let weeks = remaining / (7 * 24 * 60 * 60);
    remaining %= 7 * 24 * 60 * 60;

    let days = remaining / (24 * 60 * 60);
    remaining %= 24 * 60 * 60;

    let hours = remaining / (60 * 60);
    remaining %= 60 * 60;

    let minutes = remaining / 60;
    let secs = remaining % 60;

    if years > 0 {
        parts.push(format!("{}y", years));
    }
    if months > 0 {
        parts.push(format!("{}mo", months));
    }
    if weeks > 0 {
        parts.push(format!("{}w", weeks));
    }
    if days > 0 {
        parts.push(format!("{}d", days));
    }
    if hours > 0 {
        parts.push(format!("{}h", hours));
    }
    if minutes > 0 {
        parts.push(format!("{}min", minutes));
    }
    if secs > 0 || parts.is_empty() {
        parts.push(format!("{}s", secs));
    }

    let result = parts.join(" ");
    if seconds < 0 {
        format!("-{}", result)
    } else {
        result
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_boolean_operations() {
        let t = Variant::Boolean(true);
        let f = Variant::Boolean(false);

        assert!(t.logical_and(&t).to_boolean());
        assert!(!t.logical_and(&f).to_boolean());
        assert!(t.logical_or(&f).to_boolean());
        assert!(!f.logical_or(&f).to_boolean());
    }

    #[test]
    fn test_arithmetic() {
        let a = Variant::Integer(10);
        let b = Variant::Integer(3);

        assert_eq!(a.add(&b).to_integer(), 13);
        assert_eq!(a.subtract(&b).to_integer(), 7);
        assert_eq!(a.multiply(&b).to_integer(), 30);
        assert_eq!(a.modulo(&b).to_integer(), 1);
    }
}
