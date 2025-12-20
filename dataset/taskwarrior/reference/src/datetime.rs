// Datetime utilities

use chrono::{Datelike, Duration, Local, NaiveDate, NaiveDateTime, TimeZone, Timelike, Utc, Weekday};

lazy_static::lazy_static! {
    pub static ref DATE_FORMAT: std::sync::RwLock<String> = std::sync::RwLock::new("Y-M-D".to_string());
    pub static ref ISO_ENABLED: std::sync::RwLock<bool> = std::sync::RwLock::new(true);
    pub static ref WEEKSTART: std::sync::RwLock<i32> = std::sync::RwLock::new(0); // 0 = Sunday, 1 = Monday
}

#[derive(Debug, Clone, Copy)]
pub struct Datetime {
    pub timestamp: i64,
}

impl Default for Datetime {
    fn default() -> Self {
        Self::now()
    }
}

impl Datetime {
    pub fn now() -> Self {
        Datetime {
            timestamp: Utc::now().timestamp(),
        }
    }

    pub fn from_timestamp(timestamp: i64) -> Self {
        Datetime { timestamp }
    }

    pub fn from_string(s: &str) -> Option<Self> {
        // Try parsing various date formats

        // ISO 8601
        if let Ok(dt) = s.parse::<chrono::DateTime<Utc>>() {
            return Some(Datetime {
                timestamp: dt.timestamp(),
            });
        }

        // Named dates
        let lower = s.to_lowercase();
        let now = Local::now();

        match lower.as_str() {
            "now" => return Some(Datetime::now()),
            "today" => {
                let today = now.date_naive().and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&today).single()?.timestamp(),
                });
            }
            "yesterday" => {
                let yesterday = now.date_naive().pred_opt()?.and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&yesterday).single()?.timestamp(),
                });
            }
            "tomorrow" => {
                let tomorrow = now.date_naive().succ_opt()?.and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&tomorrow).single()?.timestamp(),
                });
            }
            "eod" | "eot" => {
                // End of day/today
                let eod = now.date_naive().and_hms_opt(23, 59, 59)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&eod).single()?.timestamp(),
                });
            }
            "sod" | "sot" => {
                // Start of day/today
                let sod = now.date_naive().and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&sod).single()?.timestamp(),
                });
            }
            "eow" => {
                // End of week
                let weekstart = *WEEKSTART.read().unwrap();
                let days_to_end = if weekstart == 0 {
                    6 - now.weekday().num_days_from_sunday() as i64
                } else {
                    6 - now.weekday().num_days_from_monday() as i64
                };
                let eow = (now + Duration::days(days_to_end))
                    .date_naive()
                    .and_hms_opt(23, 59, 59)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&eow).single()?.timestamp(),
                });
            }
            "sow" => {
                // Start of week
                let weekstart = *WEEKSTART.read().unwrap();
                let days_from_start = if weekstart == 0 {
                    now.weekday().num_days_from_sunday() as i64
                } else {
                    now.weekday().num_days_from_monday() as i64
                };
                let sow = (now - Duration::days(days_from_start))
                    .date_naive()
                    .and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&sow).single()?.timestamp(),
                });
            }
            "eom" => {
                // End of month
                let next_month = if now.month() == 12 {
                    NaiveDate::from_ymd_opt(now.year() + 1, 1, 1)?
                } else {
                    NaiveDate::from_ymd_opt(now.year(), now.month() + 1, 1)?
                };
                let eom = next_month.pred_opt()?.and_hms_opt(23, 59, 59)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&eom).single()?.timestamp(),
                });
            }
            "som" => {
                // Start of month
                let som = NaiveDate::from_ymd_opt(now.year(), now.month(), 1)?.and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&som).single()?.timestamp(),
                });
            }
            "eoy" => {
                // End of year
                let eoy =
                    NaiveDate::from_ymd_opt(now.year(), 12, 31)?.and_hms_opt(23, 59, 59)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&eoy).single()?.timestamp(),
                });
            }
            "soy" => {
                // Start of year
                let soy = NaiveDate::from_ymd_opt(now.year(), 1, 1)?.and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&soy).single()?.timestamp(),
                });
            }
            "eoq" => {
                // End of quarter
                let quarter = (now.month() - 1) / 3;
                let eom = match quarter {
                    0 => NaiveDate::from_ymd_opt(now.year(), 3, 31)?,
                    1 => NaiveDate::from_ymd_opt(now.year(), 6, 30)?,
                    2 => NaiveDate::from_ymd_opt(now.year(), 9, 30)?,
                    _ => NaiveDate::from_ymd_opt(now.year(), 12, 31)?,
                };
                let eoq = eom.and_hms_opt(23, 59, 59)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&eoq).single()?.timestamp(),
                });
            }
            "soq" => {
                // Start of quarter
                let quarter = (now.month() - 1) / 3;
                let month = quarter * 3 + 1;
                let soq = NaiveDate::from_ymd_opt(now.year(), month, 1)?.and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&soq).single()?.timestamp(),
                });
            }
            "monday" | "mon" => return Some(next_weekday(Weekday::Mon)),
            "tuesday" | "tue" => return Some(next_weekday(Weekday::Tue)),
            "wednesday" | "wed" => return Some(next_weekday(Weekday::Wed)),
            "thursday" | "thu" => return Some(next_weekday(Weekday::Thu)),
            "friday" | "fri" => return Some(next_weekday(Weekday::Fri)),
            "saturday" | "sat" => return Some(next_weekday(Weekday::Sat)),
            "sunday" | "sun" => return Some(next_weekday(Weekday::Sun)),
            _ => {}
        }

        // Try common formats
        let formats = [
            "%Y-%m-%d",
            "%Y/%m/%d",
            "%d-%m-%Y",
            "%d/%m/%Y",
            "%m-%d-%Y",
            "%m/%d/%Y",
            "%Y%m%d",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%SZ",
        ];

        for fmt in &formats {
            if let Ok(dt) = NaiveDateTime::parse_from_str(s, fmt) {
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&dt).single()?.timestamp(),
                });
            }
            if let Ok(d) = NaiveDate::parse_from_str(s, fmt) {
                let dt = d.and_hms_opt(0, 0, 0)?;
                return Some(Datetime {
                    timestamp: Local.from_local_datetime(&dt).single()?.timestamp(),
                });
            }
        }

        // Try parsing as relative duration (e.g., "2d", "1w")
        if let Some(dt) = parse_relative_date(s) {
            return Some(dt);
        }

        None
    }

    pub fn year(&self) -> i32 {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.year())
            .unwrap_or(1970)
    }

    pub fn month(&self) -> u32 {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.month())
            .unwrap_or(1)
    }

    pub fn day(&self) -> u32 {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.day())
            .unwrap_or(1)
    }

    pub fn hour(&self) -> u32 {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.hour())
            .unwrap_or(0)
    }

    pub fn minute(&self) -> u32 {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.minute())
            .unwrap_or(0)
    }

    pub fn second(&self) -> u32 {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.second())
            .unwrap_or(0)
    }

    pub fn weekday(&self) -> Weekday {
        Utc.timestamp_opt(self.timestamp, 0)
            .single()
            .map(|dt| dt.weekday())
            .unwrap_or(Weekday::Mon)
    }

    pub fn day_of_week(name: &str) -> i32 {
        match name.to_lowercase().as_str() {
            "sunday" | "sun" => 0,
            "monday" | "mon" => 1,
            "tuesday" | "tue" => 2,
            "wednesday" | "wed" => 3,
            "thursday" | "thu" => 4,
            "friday" | "fri" => 5,
            "saturday" | "sat" => 6,
            _ => -1,
        }
    }

    pub fn format(&self, fmt: &str) -> String {
        if let Some(dt) = Local.timestamp_opt(self.timestamp, 0).single() {
            // Convert custom format to chrono format
            let chrono_fmt = fmt
                .replace("Y", "%Y")
                .replace("M", "%m")
                .replace("D", "%d")
                .replace("H", "%H")
                .replace("N", "%M")
                .replace("S", "%S");
            dt.format(&chrono_fmt).to_string()
        } else {
            self.timestamp.to_string()
        }
    }

    pub fn to_string(&self, fmt: &str) -> String {
        self.format(fmt)
    }

    pub fn to_iso(&self) -> String {
        if let Some(dt) = Utc.timestamp_opt(self.timestamp, 0).single() {
            dt.format("%Y%m%dT%H%M%SZ").to_string()
        } else {
            self.timestamp.to_string()
        }
    }

    pub fn age(&self) -> i64 {
        Utc::now().timestamp() - self.timestamp
    }

    pub fn age_string(&self) -> String {
        format_age(self.age())
    }

    pub fn remaining(&self) -> i64 {
        self.timestamp - Utc::now().timestamp()
    }

    pub fn remaining_string(&self) -> String {
        let remaining = self.remaining();
        if remaining < 0 {
            format!("-{}", format_age(-remaining))
        } else {
            format_age(remaining)
        }
    }
}

fn next_weekday(target: Weekday) -> Datetime {
    let now = Local::now();
    let days_ahead = (target.num_days_from_sunday() as i64
        - now.weekday().num_days_from_sunday() as i64
        + 7)
        % 7;
    let days_ahead = if days_ahead == 0 { 7 } else { days_ahead };
    let next = (now + Duration::days(days_ahead))
        .date_naive()
        .and_hms_opt(0, 0, 0)
        .unwrap();
    Datetime {
        timestamp: Local
            .from_local_datetime(&next)
            .single()
            .map(|dt| dt.timestamp())
            .unwrap_or(0),
    }
}

fn parse_relative_date(s: &str) -> Option<Datetime> {
    let s = s.trim();
    if s.is_empty() {
        return None;
    }

    let mut chars = s.chars().peekable();
    let mut number = String::new();

    // Parse number
    while let Some(&c) = chars.peek() {
        if c.is_ascii_digit() || c == '-' || c == '+' {
            number.push(chars.next().unwrap());
        } else {
            break;
        }
    }

    let num: i64 = number.parse().unwrap_or(1);
    let unit: String = chars.collect();

    let now = Utc::now();
    let duration = match unit.to_lowercase().as_str() {
        "s" | "sec" | "second" | "seconds" => Duration::seconds(num),
        "min" | "minute" | "minutes" => Duration::minutes(num),
        "h" | "hr" | "hour" | "hours" => Duration::hours(num),
        "d" | "day" | "days" => Duration::days(num),
        "w" | "wk" | "week" | "weeks" => Duration::weeks(num),
        "m" | "mo" | "month" | "months" => Duration::days(num * 30),
        "q" | "qtr" | "quarter" | "quarters" => Duration::days(num * 91),
        "y" | "yr" | "year" | "years" => Duration::days(num * 365),
        _ => return None,
    };

    Some(Datetime {
        timestamp: (now + duration).timestamp(),
    })
}

pub fn format_age(seconds: i64) -> String {
    let seconds = seconds.abs();

    if seconds < 60 {
        return format!("{}s", seconds);
    }

    let minutes = seconds / 60;
    if minutes < 60 {
        return format!("{}min", minutes);
    }

    let hours = minutes / 60;
    if hours < 24 {
        return format!("{}h", hours);
    }

    let days = hours / 24;
    if days < 14 {
        return format!("{}d", days);
    }

    let weeks = days / 7;
    if weeks < 8 {
        return format!("{}w", weeks);
    }

    let months = days / 30;
    if months < 12 {
        return format!("{}mo", months);
    }

    let years = days / 365;
    format!("{}y", years)
}

pub fn format_countdown(seconds: i64) -> String {
    if seconds == 0 {
        return "-".to_string();
    }

    let prefix = if seconds < 0 { "-" } else { "" };
    let seconds = seconds.abs();

    let days = seconds / (24 * 60 * 60);
    if days > 0 {
        return format!("{}{}d", prefix, days);
    }

    let hours = seconds / (60 * 60);
    if hours > 0 {
        return format!("{}{}h", prefix, hours);
    }

    let minutes = seconds / 60;
    if minutes > 0 {
        return format!("{}{}min", prefix, minutes);
    }

    format!("{}{}s", prefix, seconds)
}
