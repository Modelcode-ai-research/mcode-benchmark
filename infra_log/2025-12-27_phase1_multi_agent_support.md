# Experiment Infrastructure Implementation Log

**Date:** 2025-12-27
**Phase:** 1 - Multi-Agent Support
**Status:** Complete

---

## Overview

Implemented multi-agent support for the MCode benchmark runner to enable experiments comparing different AI coding agents (Experiment 0A from the experiment design doc).

## Scope Decisions

### In Scope (Proprietary Agent Scaffolds)
- Claude Code
- Gemini CLI
- Codex CLI

### Out of Scope (Deferred)
- OpenCode (open source alternative - excluded)
- Open source agent scaffolds with different LLMs
- Iteration limit experiments (Experiment 0B)
- Cost/token extraction from agent output
- `--run-id` for repeated runs

---

## Agent CLI Research

### Gemini CLI

| Feature | Support |
|---------|---------|
| Headless mode | `gemini -p "prompt"` |
| Stdin input | Supported |
| JSON output | `--output-format stream-json` |
| API key env | `GEMINI_API_KEY` |

**Command template:**
```bash
cat prompt.md | gemini -p --output-format stream-json
```

**Sources:**
- https://github.com/google-gemini/gemini-cli
- https://developers.google.com/gemini-code-assist/docs/gemini-cli

### Codex CLI

| Feature | Support |
|---------|---------|
| Headless mode | `codex exec "prompt"` |
| Stdin input | `codex exec -` (reads from stdin) |
| JSON output | `--json` (newline-delimited JSON) |
| API key env | `OPENAI_API_KEY` |
| Full auto | `--full-auto` |

**Command template:**
```bash
cat prompt.md | codex exec - --json --full-auto
```

**Sources:**
- https://github.com/openai/codex
- https://developers.openai.com/codex/cli/reference/

### Comparison Table

| Feature | Claude Code | Gemini CLI | Codex CLI |
|---------|-------------|------------|-----------|
| Headless flag | `-p` | `-p` | `exec` |
| Stdin | `cat \| claude -p` | `cat \| gemini -p` | `cat \| codex exec -` |
| JSON output | `--output-format stream-json` | `--output-format stream-json` | `--json` |
| API key env | `ANTHROPIC_API_KEY` | `GEMINI_API_KEY` | `OPENAI_API_KEY` |
| Skip permissions | `--dangerously-skip-permissions` | (auto in headless?) | `--full-auto` |

---

## Implementation Details

### File Modified
`run_agent.py`

### Changes Made

#### 1. Agent Configuration (lines 20-37)

Added `AGENTS` dictionary with configuration for each agent:

```python
AGENTS = {
    "claude-code": {
        "name": "Claude Code",
        "api_key_env": "ANTHROPIC_API_KEY",
        "cmd_template": "cat prompt.md | claude -p --dangerously-skip-permissions --output-format stream-json --verbose",
    },
    "gemini-cli": {
        "name": "Gemini CLI",
        "api_key_env": "GEMINI_API_KEY",
        "cmd_template": "cat prompt.md | gemini -p --output-format stream-json",
    },
    "codex-cli": {
        "name": "Codex CLI",
        "api_key_env": "OPENAI_API_KEY",
        "cmd_template": "cat prompt.md | codex exec - --json --full-auto",
    },
}
```

#### 2. New CLI Argument `--agent`

```python
parser.add_argument('--agent', type=str, default='claude-code',
                    choices=list(AGENTS.keys()),
                    help=f'Agent to use (default: claude-code)')
```

#### 3. AgentRunner Class Updates

- Constructor now accepts `agent_config` parameter
- `run()` method uses dynamic API key env var and command template
- Added `count_commits()` method to count git commits in `workspace/dst/`

#### 4. Enhanced Status Output

```json
{
  "type": "mcode_status",
  "exit_code": 0,
  "elapsed_seconds": 2847.5,
  "success": true,
  "timed_out": false,
  "termination_reason": "success",
  "commits": 34
}
```

New fields:
- `termination_reason`: "success" | "timeout" | "error"
- `commits`: Number of commits in dst/

#### 5. Log Directory Naming

Changed from `logs/agent-{timestamp}/` to `logs/{agent}-{timestamp}/`:
```
logs/claude-code-20251227_143000/
logs/gemini-cli-20251227_150000/
logs/codex-cli-20251227_160000/
```

---

## Usage

```bash
# Run with Claude Code (default)
python run_agent.py

# Run with Gemini CLI
python run_agent.py --agent gemini-cli

# Run with Codex CLI
python run_agent.py --agent codex-cli

# With custom timeout
python run_agent.py --agent claude-code --timeout 7200
```

---

## Output Schema

### Metadata (first line of JSONL)
```json
{
  "type": "mcode_metadata",
  "agent": "Claude Code",
  "benchmark": "jq-gojq",
  "id": "004",
  "timestamp": "2025-12-27T14:30:00.000000",
  "timeout": 3600
}
```

### Status (last line of JSONL)
```json
{
  "type": "mcode_status",
  "exit_code": 0,
  "elapsed_seconds": 2847.5,
  "success": true,
  "timed_out": false,
  "termination_reason": "success",
  "commits": 34
}
```

---

## Additional Changes (Runtime CLI Installation)

### Motivation
Instead of pre-installing all agent CLIs in Dockerfiles, install only the needed CLI at runtime.

### Implementation

**1. Added `install_cmd` to agent configs:**

```python
AGENTS = {
    "claude-code": {
        "install_cmd": "npm install -g @anthropic-ai/claude-code",
        ...
    },
    "gemini-cli": {
        "install_cmd": "npm install -g @google/gemini-cli",
        ...
    },
    "codex-cli": {
        "install_cmd": "npm install -g @openai/codex && echo $OPENAI_API_KEY | codex login --with-api-key",
        ...
    },
}
```

**2. Updated run command:**
```bash
{install_cmd} && cd /workspace && touch {container_output} && ({run_cmd_str}) > {container_output} 2>&1
```

**3. Dockerfiles simplified:**
- Removed pre-installed CLIs
- Only Node.js required (for npm install at runtime)

### Codex CLI Specific Fixes

1. **Authentication**: Codex requires `codex login --with-api-key` (piped from stdin)
2. **Git repo check**: Added `--skip-git-repo-check` for non-git workspaces
3. **Landlock sandbox**: Added `--dangerously-bypass-approvals-and-sandbox` to bypass Landlock restrictions in Docker

**Final Codex command:**
```bash
cat prompt.md | codex exec - --json --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check
```

**Sources:**
- [Codex CLI GitHub Issue #2267](https://github.com/openai/codex/issues/2267)
- [Codex Sandbox Docs](https://github.com/openai/codex/blob/main/docs/sandbox.md)

---

## Version Pinning for Reproducibility

### Motivation
Pin CLI versions and model names to ensure experiments are reproducible.

### Implementation

**1. Created `agents.yml` config file:**

```yaml
claude-code:
  name: "Claude Code"
  cli_version: "2.0.76"
  model: "claude-opus-4-5-20251101"
  api_key_env: "ANTHROPIC_API_KEY"
  install_cmd: "npm install -g @anthropic-ai/claude-code@{cli_version}"
  cmd_template: "cat prompt.md | claude -p --model {model} ..."

gemini-cli:
  name: "Gemini CLI"
  cli_version: "0.21.1"
  model: "gemini-3-flash-preview"
  ...

codex-cli:
  name: "Codex CLI"
  cli_version: "0.77.0"
  model: "gpt-5.2-codex"
  ...
```

**2. Updated `run_agent.py`:**
- Removed hardcoded `AGENTS` dict
- Added `load_agents_config()` to read from `agents.yml`
- Template placeholders (`{cli_version}`, `{model}`) are replaced at load time
- Version and model are logged in metadata output

**3. Metadata now includes version info:**
```json
{
  "type": "mcode_metadata",
  "agent": "Codex CLI",
  "cli_version": "0.77.0",
  "model": "gpt-5.2-codex",
  ...
}
```

### Pinned Versions

| Agent | CLI Version | Model |
|-------|-------------|-------|
| Claude Code | 2.0.76 | claude-opus-4-5-20251101 |
| Gemini CLI | 0.21.1 | gemini-3-flash-preview |
| Codex CLI | 0.77.0 | gpt-5.2-codex |

### Sources
- [Claude Code npm](https://www.npmjs.com/package/@anthropic-ai/claude-code)
- [Gemini CLI npm](https://www.npmjs.com/package/@google/gemini-cli)
- [Codex CLI npm](https://www.npmjs.com/package/@openai/codex)
- [Claude Opus 4.5 Model](https://support.claude.com/en/articles/11940350-claude-code-model-configuration)
- [Gemini 3 Flash in CLI](https://developers.googleblog.com/gemini-3-flash-is-now-available-in-gemini-cli/)
- [GPT-5.2-Codex](https://openai.com/index/introducing-gpt-5-2-codex/)

---

## Next Steps (Future Phases)

### Phase 2: Agent-Specific Testing
- Verify Gemini CLI and Codex CLI command syntax in actual Docker containers
- Test with real API keys
- Adjust command templates if needed

### Phase 3: Results Processing
- `scripts/merge_results.py` - Join agent logs with test results
- `scripts/aggregate_results.py` - Generate paper tables

### Phase 4 (Deferred)
- Cost/token extraction from agent output
- `--run-id` for repeated runs
- Iteration limit support (Experiment 0B)

---

## Testing Checklist

- [ ] Test Claude Code agent end-to-end
- [ ] Test Gemini CLI agent (requires GEMINI_API_KEY)
- [x] Test Codex CLI agent (requires OPENAI_API_KEY) - **Validated 2025-12-27**
- [ ] Verify commit counting works correctly
- [ ] Verify termination_reason is set correctly for all cases
