// Duration parsing and formatting

lazy_static::lazy_static! {
    pub static ref STANDALONE_SECONDS_ENABLED: std::sync::RwLock<bool> = std::sync::RwLock::new(false);
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Duration {
    pub seconds: i64,
}

impl Default for Duration {
    fn default() -> Self {
        Duration { seconds: 0 }
    }
}

impl Duration {
    pub fn new(seconds: i64) -> Self {
        Duration { seconds }
    }

    pub fn from_string(s: &str) -> Option<Self> {
        let s = s.trim();
        if s.is_empty() {
            return None;
        }

        // Handle negative durations
        let (negative, s) = if s.starts_with('-') {
            (true, &s[1..])
        } else {
            (false, s)
        };

        let mut total_seconds: i64 = 0;
        let mut current_num = String::new();
        let mut chars = s.chars().peekable();

        while let Some(&c) = chars.peek() {
            if c.is_ascii_digit() {
                current_num.push(chars.next().unwrap());
            } else if c.is_alphabetic() {
                let num: i64 = current_num.parse().unwrap_or(1);
                current_num.clear();

                let mut unit = String::new();
                while let Some(&c) = chars.peek() {
                    if c.is_alphabetic() {
                        unit.push(chars.next().unwrap());
                    } else {
                        break;
                    }
                }

                let multiplier = match unit.to_lowercase().as_str() {
                    "s" | "sec" | "second" | "seconds" => 1,
                    "min" | "minute" | "minutes" => 60,
                    "h" | "hr" | "hour" | "hours" => 60 * 60,
                    "d" | "day" | "days" => 24 * 60 * 60,
                    "w" | "wk" | "week" | "weeks" => 7 * 24 * 60 * 60,
                    "m" | "mo" | "month" | "months" => 30 * 24 * 60 * 60,
                    "q" | "qtr" | "quarter" | "quarters" => 91 * 24 * 60 * 60,
                    "y" | "yr" | "year" | "years" => 365 * 24 * 60 * 60,
                    _ => return None,
                };

                total_seconds += num * multiplier;
            } else if c.is_whitespace() {
                chars.next();
            } else {
                return None;
            }
        }

        // Handle trailing number (interpret as standalone seconds if enabled)
        if !current_num.is_empty() {
            if *STANDALONE_SECONDS_ENABLED.read().unwrap() {
                if let Ok(num) = current_num.parse::<i64>() {
                    total_seconds += num;
                }
            } else if total_seconds == 0 {
                // If no units at all, might be a plain number representing days
                if let Ok(num) = current_num.parse::<i64>() {
                    total_seconds = num * 24 * 60 * 60;
                }
            }
        }

        if total_seconds == 0 && s != "0" {
            return None;
        }

        Some(Duration {
            seconds: if negative {
                -total_seconds
            } else {
                total_seconds
            },
        })
    }

    pub fn to_string(&self) -> String {
        format_duration(self.seconds)
    }

    pub fn days(&self) -> i64 {
        self.seconds / (24 * 60 * 60)
    }

    pub fn hours(&self) -> i64 {
        (self.seconds % (24 * 60 * 60)) / (60 * 60)
    }

    pub fn minutes(&self) -> i64 {
        (self.seconds % (60 * 60)) / 60
    }

    pub fn secs(&self) -> i64 {
        self.seconds % 60
    }

    pub fn is_negative(&self) -> bool {
        self.seconds < 0
    }
}

pub fn format_duration(seconds: i64) -> String {
    if seconds == 0 {
        return "0s".to_string();
    }

    let negative = seconds < 0;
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

    // Return the most significant non-zero unit
    if years > 0 {
        parts.push(format!("{}y", years));
    } else if months > 0 {
        parts.push(format!("{}mo", months));
    } else if weeks > 0 {
        parts.push(format!("{}w", weeks));
    } else if days > 0 {
        parts.push(format!("{}d", days));
    } else if hours > 0 {
        parts.push(format!("{}h", hours));
    } else if minutes > 0 {
        parts.push(format!("{}min", minutes));
    } else {
        parts.push(format!("{}s", secs));
    }

    let result = parts.join("");
    if negative {
        format!("-{}", result)
    } else {
        result
    }
}

// Recurrence parsing
#[derive(Debug, Clone, PartialEq)]
pub enum RecurPeriod {
    Daily,
    Weekly,
    Biweekly,
    Monthly,
    Quarterly,
    Semiannual,
    Annual,
    Days(i32),
    Weeks(i32),
    Months(i32),
    Years(i32),
}

impl RecurPeriod {
    pub fn from_string(s: &str) -> Option<Self> {
        let s = s.to_lowercase();

        match s.as_str() {
            "daily" | "day" | "1d" => Some(RecurPeriod::Daily),
            "weekly" | "week" | "1w" => Some(RecurPeriod::Weekly),
            "biweekly" | "fortnight" | "2w" => Some(RecurPeriod::Biweekly),
            "monthly" | "month" | "1mo" | "1m" => Some(RecurPeriod::Monthly),
            "quarterly" | "quarter" | "1q" => Some(RecurPeriod::Quarterly),
            "semiannual" | "6mo" => Some(RecurPeriod::Semiannual),
            "annual" | "yearly" | "year" | "1y" => Some(RecurPeriod::Annual),
            _ => {
                // Parse numeric duration
                let mut chars = s.chars().peekable();
                let mut num_str = String::new();

                while let Some(&c) = chars.peek() {
                    if c.is_ascii_digit() {
                        num_str.push(chars.next().unwrap());
                    } else {
                        break;
                    }
                }

                let num: i32 = num_str.parse().ok()?;
                let unit: String = chars.collect();

                match unit.as_str() {
                    "d" | "day" | "days" => Some(RecurPeriod::Days(num)),
                    "w" | "wk" | "week" | "weeks" => Some(RecurPeriod::Weeks(num)),
                    "m" | "mo" | "month" | "months" => Some(RecurPeriod::Months(num)),
                    "y" | "yr" | "year" | "years" => Some(RecurPeriod::Years(num)),
                    _ => None,
                }
            }
        }
    }

    pub fn to_seconds(&self) -> i64 {
        match self {
            RecurPeriod::Daily => 24 * 60 * 60,
            RecurPeriod::Weekly => 7 * 24 * 60 * 60,
            RecurPeriod::Biweekly => 14 * 24 * 60 * 60,
            RecurPeriod::Monthly => 30 * 24 * 60 * 60,
            RecurPeriod::Quarterly => 91 * 24 * 60 * 60,
            RecurPeriod::Semiannual => 182 * 24 * 60 * 60,
            RecurPeriod::Annual => 365 * 24 * 60 * 60,
            RecurPeriod::Days(n) => *n as i64 * 24 * 60 * 60,
            RecurPeriod::Weeks(n) => *n as i64 * 7 * 24 * 60 * 60,
            RecurPeriod::Months(n) => *n as i64 * 30 * 24 * 60 * 60,
            RecurPeriod::Years(n) => *n as i64 * 365 * 24 * 60 * 60,
        }
    }

    pub fn to_string(&self) -> String {
        match self {
            RecurPeriod::Daily => "daily".to_string(),
            RecurPeriod::Weekly => "weekly".to_string(),
            RecurPeriod::Biweekly => "biweekly".to_string(),
            RecurPeriod::Monthly => "monthly".to_string(),
            RecurPeriod::Quarterly => "quarterly".to_string(),
            RecurPeriod::Semiannual => "semiannual".to_string(),
            RecurPeriod::Annual => "annual".to_string(),
            RecurPeriod::Days(n) => format!("{}d", n),
            RecurPeriod::Weeks(n) => format!("{}w", n),
            RecurPeriod::Months(n) => format!("{}mo", n),
            RecurPeriod::Years(n) => format!("{}y", n),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_duration_parsing() {
        assert_eq!(Duration::from_string("1d").unwrap().seconds, 86400);
        assert_eq!(Duration::from_string("2w").unwrap().seconds, 14 * 86400);
        assert_eq!(Duration::from_string("1h").unwrap().seconds, 3600);
        assert_eq!(Duration::from_string("30min").unwrap().seconds, 1800);
    }

    #[test]
    fn test_recur_period_parsing() {
        assert_eq!(RecurPeriod::from_string("daily"), Some(RecurPeriod::Daily));
        assert_eq!(
            RecurPeriod::from_string("weekly"),
            Some(RecurPeriod::Weekly)
        );
        assert_eq!(
            RecurPeriod::from_string("2w"),
            Some(RecurPeriod::Biweekly)
        );
        assert_eq!(
            RecurPeriod::from_string("3d"),
            Some(RecurPeriod::Days(3))
        );
    }
}
