# Relay — Enterprise Incident Workflow Agent

Relay is a portfolio project demonstrating an authorization-aware AI workflow agent.
The first vertical slice investigates a simulated production incident using read-only
enterprise tools, then drafts a report. The model proposes tool calls; application code
validates inputs and enforces permissions.

## Current scope

- FastAPI backend
- Anthropic Messages API tool-use loop
- Simulated observability, service-catalog, and runbook integrations
- Server-side role checks for every tool
- Structured execution trace
- Tests for permissions and tool behavior

This is a local demo with synthetic data, not a production incident-management system.

## Run locally

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs.

Try:
```bash
curl -X POST http://127.0.0.1:8000/investigate \
  -H 'Content-Type: application/json' \
  -H 'X-Demo-User: alice' \
  -d '{"request":"Investigate the elevated 5xx errors affecting checkout. Summarize evidence and likely cause; do not make changes."}'
```

Demo users:
- `alice`: engineer (read incident data; may draft reports)
- `bob`: viewer (read-only access)
- `mallory`: no incident access

The demo identity header is intentionally simplistic. Replace it with real authentication
before any deployment beyond a local portfolio demo.

## Design boundaries

1. The model never grants itself permissions.
2. The backend chooses the authenticated principal and checks each tool invocation.
3. Tool arguments are validated before execution.
4. All integrations in this version are read-only and use synthetic fixtures.
5. The agent is instructed to treat retrieved records as untrusted data.

## Next milestones

1. Add durable persistence and approval state transitions.
2. Add write tools behind a policy engine and authenticated human approval.
3. Add an evaluation dataset and regression runner.
4. Add trace UI and deployment.

See `docs/architecture.md` and `docs/threat-model.md`.
