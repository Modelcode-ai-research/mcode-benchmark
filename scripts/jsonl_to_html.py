#!/usr/bin/env python3
"""Convert agent history JSONL files to HTML for visualization."""

import argparse
import html
import json
import sys
from pathlib import Path
from datetime import datetime


def escape_html(text: str) -> str:
    """Escape HTML special characters."""
    return html.escape(str(text))


def format_json(obj, max_length: int = 500) -> str:
    """Format JSON for display, truncating if too long."""
    formatted = json.dumps(obj, indent=2)
    if len(formatted) > max_length:
        return formatted[:max_length] + "\n... (truncated)"
    return formatted


def render_tool_use(tool: dict) -> str:
    """Render a tool use block."""
    name = tool.get("name", "Unknown")
    input_data = tool.get("input", {})
    tool_id = tool.get("id", "")

    input_html = escape_html(format_json(input_data, max_length=2000))

    return f'''
    <div class="tool-use">
        <div class="tool-header">
            <span class="tool-icon">🔧</span>
            <span class="tool-name">{escape_html(name)}</span>
            <span class="tool-id">{escape_html(tool_id[:12])}...</span>
        </div>
        <details class="tool-input">
            <summary>Input</summary>
            <pre><code>{input_html}</code></pre>
        </details>
    </div>
    '''


def render_tool_result(content: list) -> str:
    """Render tool result content."""
    parts = []
    for item in content:
        if item.get("type") == "tool_result":
            tool_use_id = item.get("tool_use_id", "")[:12]
            result_content = item.get("content", "")
            if isinstance(result_content, list):
                result_text = "\n".join(
                    c.get("text", str(c)) for c in result_content
                )
            else:
                result_text = str(result_content)

            # Truncate long results
            if len(result_text) > 3000:
                result_text = result_text[:3000] + "\n... (truncated)"

            parts.append(f'''
            <div class="tool-result">
                <div class="tool-header">
                    <span class="tool-icon">📤</span>
                    <span class="tool-name">Result</span>
                    <span class="tool-id">{escape_html(tool_use_id)}...</span>
                </div>
                <details class="tool-output">
                    <summary>Output ({len(result_text)} chars)</summary>
                    <pre><code>{escape_html(result_text)}</code></pre>
                </details>
            </div>
            ''')
        elif item.get("type") == "text":
            text = item.get("text", "")
            if text.strip():
                parts.append(f'<div class="text-content">{escape_html(text)}</div>')

    return "\n".join(parts)


def render_content(content) -> str:
    """Render message content."""
    if isinstance(content, str):
        return f'<div class="text-content"><pre>{escape_html(content)}</pre></div>'

    if isinstance(content, list):
        parts = []
        for item in content:
            if item.get("type") == "text":
                text = item.get("text", "")
                if text.strip():
                    parts.append(f'<div class="text-content"><pre>{escape_html(text)}</pre></div>')
            elif item.get("type") == "tool_use":
                parts.append(render_tool_use(item))
            elif item.get("type") == "tool_result":
                parts.append(render_tool_result([item]))
        return "\n".join(parts)

    return f'<pre>{escape_html(str(content))}</pre>'


def render_message(entry: dict, index: int) -> str:
    """Render a single message entry."""
    msg_type = entry.get("type", "unknown")
    message = entry.get("message", {})
    parent_id = entry.get("parent_tool_use_id")

    # Determine CSS class and icon
    if msg_type == "mcode_metadata":
        css_class = "metadata"
        icon = "📋"
        title = "Benchmark Metadata"
        content = f'''
        <div class="metadata-content">
            <strong>Benchmark:</strong> {escape_html(entry.get("benchmark", "N/A"))}<br>
            <strong>ID:</strong> {escape_html(entry.get("id", "N/A"))}<br>
            <strong>Timestamp:</strong> {escape_html(entry.get("timestamp", "N/A"))}<br>
            <strong>Timeout:</strong> {escape_html(str(entry.get("timeout", "N/A")))}s
        </div>
        '''
    elif msg_type == "system":
        css_class = "system"
        icon = "⚙️"
        subtype = entry.get("subtype", "")
        title = f"System ({subtype})" if subtype else "System"

        if subtype == "init":
            model = entry.get("model", "N/A")
            tools = entry.get("tools", [])
            content = f'''
            <div class="system-content">
                <strong>Model:</strong> {escape_html(model)}<br>
                <strong>Session:</strong> {escape_html(entry.get("session_id", "N/A")[:12])}...<br>
                <details>
                    <summary>Tools ({len(tools)})</summary>
                    <pre>{escape_html(", ".join(tools))}</pre>
                </details>
            </div>
            '''
        else:
            content = f'<pre>{escape_html(format_json(entry, max_length=1000))}</pre>'
    elif msg_type == "assistant":
        css_class = "assistant"
        icon = "🤖"
        model = message.get("model", "")
        title = f"Assistant ({model.split('-')[1] if '-' in model else model})"

        msg_content = message.get("content", [])
        content = render_content(msg_content)

        # Add usage info if available
        usage = message.get("usage", {})
        if usage:
            input_tokens = usage.get("input_tokens", 0)
            output_tokens = usage.get("output_tokens", 0)
            content += f'''
            <div class="usage-info">
                Tokens: {input_tokens} in / {output_tokens} out
            </div>
            '''
    elif msg_type == "user":
        css_class = "user"
        icon = "👤"
        title = "User"
        if parent_id:
            title += f" (response to tool)"
            css_class += " tool-response"

        msg_content = message.get("content", [])
        content = render_content(msg_content)
    elif msg_type == "result":
        css_class = "result"
        icon = "📊"
        title = "Result"

        # Handle subagent results
        subagent_result = entry.get("subagent_result", {})
        if subagent_result:
            result_text = subagent_result.get("result", "")
            if len(result_text) > 2000:
                result_text = result_text[:2000] + "\n... (truncated)"
            content = f'''
            <details open>
                <summary>Subagent Result</summary>
                <pre>{escape_html(result_text)}</pre>
            </details>
            '''
        else:
            content = f'<pre>{escape_html(format_json(entry, max_length=2000))}</pre>'
    else:
        css_class = "unknown"
        icon = "❓"
        title = f"Unknown ({msg_type})"
        content = f'<pre>{escape_html(format_json(entry, max_length=1000))}</pre>'

    return f'''
    <div class="message {css_class}" id="msg-{index}">
        <div class="message-header">
            <span class="message-icon">{icon}</span>
            <span class="message-title">{title}</span>
            <span class="message-index">#{index}</span>
        </div>
        <div class="message-body">
            {content}
        </div>
    </div>
    '''


def generate_html(entries: list, title: str = "Agent History") -> str:
    """Generate the full HTML document."""
    messages_html = "\n".join(
        render_message(entry, i) for i, entry in enumerate(entries)
    )

    # Extract metadata for header
    metadata = next((e for e in entries if e.get("type") == "mcode_metadata"), {})
    benchmark = metadata.get("benchmark", "Unknown")
    timestamp = metadata.get("timestamp", "")

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{escape_html(title)}</title>
    <style>
        :root {{
            --bg-primary: #1a1a2e;
            --bg-secondary: #16213e;
            --bg-tertiary: #0f3460;
            --text-primary: #eee;
            --text-secondary: #aaa;
            --accent-blue: #4a9eff;
            --accent-green: #4caf50;
            --accent-orange: #ff9800;
            --accent-purple: #9c27b0;
            --border-color: #333;
        }}

        * {{
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            margin: 0;
            padding: 20px;
            line-height: 1.6;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        header {{
            background: var(--bg-secondary);
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            border: 1px solid var(--border-color);
        }}

        header h1 {{
            margin: 0 0 10px 0;
            color: var(--accent-blue);
        }}

        header .meta {{
            color: var(--text-secondary);
            font-size: 0.9em;
        }}

        .controls {{
            background: var(--bg-secondary);
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            border: 1px solid var(--border-color);
        }}

        .controls button {{
            padding: 8px 16px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            background: var(--bg-tertiary);
            color: var(--text-primary);
            transition: background 0.2s;
        }}

        .controls button:hover {{
            background: var(--accent-blue);
        }}

        .message {{
            background: var(--bg-secondary);
            border-radius: 8px;
            margin-bottom: 15px;
            border: 1px solid var(--border-color);
            overflow: hidden;
        }}

        .message-header {{
            padding: 12px 15px;
            background: var(--bg-tertiary);
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .message-icon {{
            font-size: 1.2em;
        }}

        .message-title {{
            font-weight: 600;
            flex-grow: 1;
        }}

        .message-index {{
            color: var(--text-secondary);
            font-size: 0.85em;
        }}

        .message-body {{
            padding: 15px;
        }}

        .message.metadata .message-header {{
            background: linear-gradient(90deg, #2d3436, #636e72);
        }}

        .message.system .message-header {{
            background: linear-gradient(90deg, #2d3436, #636e72);
        }}

        .message.assistant .message-header {{
            background: linear-gradient(90deg, #1e3c72, #2a5298);
        }}

        .message.user .message-header {{
            background: linear-gradient(90deg, #134e5e, #71b280);
        }}

        .message.user.tool-response .message-header {{
            background: linear-gradient(90deg, #3d3d3d, #5a5a5a);
        }}

        .message.result .message-header {{
            background: linear-gradient(90deg, #5c258d, #4389a2);
        }}

        .tool-use, .tool-result {{
            background: rgba(0,0,0,0.2);
            border-radius: 6px;
            margin: 10px 0;
            overflow: hidden;
        }}

        .tool-header {{
            padding: 8px 12px;
            background: rgba(0,0,0,0.3);
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .tool-name {{
            font-weight: 600;
            color: var(--accent-orange);
        }}

        .tool-id {{
            color: var(--text-secondary);
            font-size: 0.8em;
            font-family: monospace;
        }}

        .tool-input, .tool-output {{
            padding: 0 12px;
        }}

        .tool-input summary, .tool-output summary {{
            padding: 8px 0;
            cursor: pointer;
            color: var(--text-secondary);
        }}

        .tool-result .tool-name {{
            color: var(--accent-green);
        }}

        pre {{
            background: rgba(0,0,0,0.3);
            padding: 12px;
            border-radius: 4px;
            overflow-x: auto;
            font-size: 0.85em;
            white-space: pre-wrap;
            word-wrap: break-word;
            margin: 5px 0;
        }}

        code {{
            font-family: 'SF Mono', 'Fira Code', Consolas, monospace;
        }}

        details {{
            margin: 5px 0;
        }}

        details summary {{
            cursor: pointer;
            color: var(--accent-blue);
        }}

        .text-content {{
            margin: 10px 0;
        }}

        .text-content pre {{
            background: transparent;
            padding: 0;
        }}

        .usage-info {{
            margin-top: 10px;
            padding: 8px;
            background: rgba(0,0,0,0.2);
            border-radius: 4px;
            font-size: 0.85em;
            color: var(--text-secondary);
        }}

        .metadata-content, .system-content {{
            padding: 10px;
            background: rgba(0,0,0,0.2);
            border-radius: 4px;
        }}

        .hidden {{
            display: none !important;
        }}

        @media (max-width: 768px) {{
            body {{
                padding: 10px;
            }}

            .controls {{
                flex-direction: column;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🤖 {escape_html(title)}</h1>
            <div class="meta">
                <strong>Benchmark:</strong> {escape_html(benchmark)} |
                <strong>Timestamp:</strong> {escape_html(timestamp)} |
                <strong>Messages:</strong> {len(entries)}
            </div>
        </header>

        <div class="controls">
            <button onclick="toggleAll('open')">Expand All</button>
            <button onclick="toggleAll('close')">Collapse All</button>
            <button onclick="filterMessages('all')">Show All</button>
            <button onclick="filterMessages('assistant')">Assistant Only</button>
            <button onclick="filterMessages('user')">User Only</button>
            <button onclick="filterMessages('system')">System Only</button>
        </div>

        <div class="messages">
            {messages_html}
        </div>
    </div>

    <script>
        function toggleAll(action) {{
            const details = document.querySelectorAll('details');
            details.forEach(d => d.open = action === 'open');
        }}

        function filterMessages(type) {{
            const messages = document.querySelectorAll('.message');
            messages.forEach(m => {{
                if (type === 'all') {{
                    m.classList.remove('hidden');
                }} else {{
                    if (m.classList.contains(type)) {{
                        m.classList.remove('hidden');
                    }} else {{
                        m.classList.add('hidden');
                    }}
                }}
            }});
        }}
    </script>
</body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(
        description="Convert agent history JSONL to HTML"
    )
    parser.add_argument("input", help="Input JSONL file")
    parser.add_argument(
        "-o", "--output",
        help="Output HTML file (default: input filename with .html extension)"
    )
    parser.add_argument(
        "-t", "--title",
        default="Agent History",
        help="Page title"
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    output_path = Path(args.output) if args.output else input_path.with_suffix(".html")

    # Read and parse JSONL
    entries = []
    with open(input_path, "r") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError as e:
                print(f"Warning: Skipping invalid JSON on line {line_num}: {e}", file=sys.stderr)

    if not entries:
        print("Error: No valid entries found in input file", file=sys.stderr)
        sys.exit(1)

    # Generate and write HTML
    html_content = generate_html(entries, args.title)
    with open(output_path, "w") as f:
        f.write(html_content)

    print(f"Generated: {output_path}")
    print(f"Entries: {len(entries)}")


if __name__ == "__main__":
    main()
