# External Integrations

**Analysis Date:** 2026-01-23

## APIs & External Services

**AI Agent CLIs:**

- **Claude Code** (`@anthropic-ai/claude-code`)
  - SDK/Client: npm package, installed at runtime in container
  - Auth: `ANTHROPIC_API_KEY` env var
  - Model: `claude-opus-4-5-20251101`
  - Command: `claude -p --model {model} --dangerously-skip-permissions`

- **Codex CLI** (`@openai/codex`)
  - SDK/Client: npm package, installed at runtime in container
  - Auth: `OPENAI_API_KEY` env var
  - Model: `gpt-5.2`
  - Command: `codex exec - --model {model} --json --dangerously-bypass-approvals-and-sandbox`

- **Gemini CLI** (`@google/gemini-cli`)
  - SDK/Client: npm package, installed at runtime in container
  - Auth: Vertex AI Application Default Credentials (gcloud ADC)
  - Required: `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`, `GOOGLE_GENAI_USE_VERTEXAI`
  - Model: `gemini-3-flash-preview`
  - Command: `gemini -m {model} --yolo --output-format stream-json`

- **OpenCode** (`opencode-ai`)
  - SDK/Client: npm package, installed at runtime in container
  - Auth: `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` (stored in `~/.local/share/opencode/auth.json`)
  - Models: `anthropic/claude-opus-4-5-20251101` or `openai/gpt-5.2`
  - Command: `opencode run "$(<prompt.md)" --model {model} --format json`

## Data Storage

**Databases:**
- None - File-based storage only

**File Storage:**
- Local filesystem only
- Results stored in `results/` and `experiments/` directories
- JSONL format for machine-readable output (`summary.jsonl`, `agent_log.jsonl`)
- JSON for structured results (`test_result.json`)

**Caching:**
- None at application level
- Docker layer caching for container builds

## Authentication & Identity

**Auth Provider:**
- None - No user authentication
- API key-based auth for AI services only

**Implementation:**
- `.env` file loading via custom `load_env()` function in `run_agent.py`
- Keys passed to Docker containers via `-e` flags
- Vertex AI credentials mounted from `~/.config/gcloud`

## Monitoring & Observability

**Error Tracking:**
- None - Errors logged to stdout/stderr and captured in JSONL logs

**Logs:**
- JSONL format for structured agent output (`agent_log.jsonl`)
- Plain text logs for benchmark test output (`test_log.txt`)
- Experiment results in `experiments/<timestamp>_<name>/`
- Session logs in `logs/` directory

## CI/CD & Deployment

**Hosting:**
- Local execution only
- No cloud deployment infrastructure

**CI Pipeline:**
- Not detected in repository
- Manual experiment execution via `python run_experiment.py <config.yml>`

## Environment Configuration

**Required env vars:**
- `ANTHROPIC_API_KEY` - Claude Code agent
- `OPENAI_API_KEY` - Codex and OpenCode agents (OpenAI mode)
- For Gemini:
  - `GOOGLE_CLOUD_PROJECT` - GCP project ID
  - `GOOGLE_CLOUD_LOCATION` - GCP region
  - `GOOGLE_GENAI_USE_VERTEXAI=true`

**Secrets location:**
- `.env` file in repository root (gitignored)
- `.env.example` provides template
- gcloud credentials at `~/.config/gcloud/` (for Vertex AI)
- Gemini OAuth credentials at `~/.gemini/` (cached)

## Webhooks & Callbacks

**Incoming:**
- None

**Outgoing:**
- None

## Docker Integration

**Container Orchestration:**
- Docker Compose files (`docker-compose.dev.yml`) per benchmark
- Dynamic compose file generation at runtime for isolation
- Volume mounts: `./workspace:/workspace`
- Port mapping: `3000:3000` (for server benchmarks)

**Container Lifecycle:**
- Containers created fresh for each benchmark run
- Automatic cleanup via `docker compose down`
- Permission fixing inside container before cleanup (`chmod -R 777`)

---

*Integration audit: 2026-01-23*
