// Table rendering system for reports

use crate::context::Context;
use crate::task::Task;

pub struct Table;

impl Table {
    pub fn render_report(
        ctx: &Context,
        tasks: &[Task],
        columns: &[&str],
        labels: &[&str],
    ) -> String {
        if tasks.is_empty() {
            return "No matches.\n".to_string();
        }

        // Calculate column widths
        let mut widths: Vec<usize> = Vec::new();

        for (i, col_spec) in columns.iter().enumerate() {
            let (col_name, _format) = parse_column_spec(col_spec);

            // Get label width
            let label = if i < labels.len() && !labels[i].is_empty() {
                labels[i]
            } else {
                col_name
            };
            let mut max_width = label.len();

            // Get data widths
            if let Some(column) = ctx.columns.get(col_name) {
                for task in tasks {
                    let value = column.render(task, ctx, "");
                    max_width = max_width.max(value.len());
                }
            } else {
                // Unknown column - use raw values
                for task in tasks {
                    let value = task.get(col_name);
                    max_width = max_width.max(value.len());
                }
            }

            widths.push(max_width);
        }

        let mut output = String::new();

        // Render header
        let mut header_parts: Vec<String> = Vec::new();
        let mut separator_parts: Vec<String> = Vec::new();

        for (i, col_spec) in columns.iter().enumerate() {
            let (col_name, _format) = parse_column_spec(col_spec);
            let label = if i < labels.len() && !labels[i].is_empty() {
                labels[i]
            } else {
                col_name
            };

            let width = widths[i];
            header_parts.push(format!("{:width$}", label, width = width));
            separator_parts.push("-".repeat(width));
        }

        output.push_str(&header_parts.join(" "));
        output.push('\n');
        output.push_str(&separator_parts.join(" "));
        output.push('\n');

        // Render data rows
        for task in tasks {
            let mut row_parts: Vec<String> = Vec::new();

            for (i, col_spec) in columns.iter().enumerate() {
                let (col_name, format) = parse_column_spec(col_spec);
                let width = widths[i];

                let value = if let Some(column) = ctx.columns.get(col_name) {
                    column.render(task, ctx, format)
                } else {
                    task.get(col_name)
                };

                // Left-align description, right-align numbers
                if col_name == "id" || col_name == "urgency" {
                    row_parts.push(format!("{:>width$}", value, width = width));
                } else {
                    row_parts.push(format!("{:width$}", value, width = width));
                }
            }

            output.push_str(&row_parts.join(" "));
            output.push('\n');
        }

        output
    }
}

fn parse_column_spec(spec: &str) -> (&str, &str) {
    // Format: "column.format" or just "column"
    if let Some(dot_pos) = spec.find('.') {
        (&spec[..dot_pos], &spec[dot_pos + 1..])
    } else {
        (spec, "")
    }
}
