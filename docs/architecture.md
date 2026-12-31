# Architecture

## Request path

1. FastAPI receives an investigation request and resolves a demo principal.
2. The orchestrator sends the request and tool definitions to Claude.
3. Claude may request read-only tools.
4. The tool executor checks the principal against a server-owned permission map.
5. The integration returns synthetic records.
6. Tool results are returned to Claude for synthesis.
7. The API returns a report and execution trace.

## Trust boundaries

- Model output is untrusted input.
- Tool arguments are constrained by JSON schemas and integration function signatures.
- Authorization is enforced outside the model.
- Retrieved enterprise records are treated as untrusted content.
- Demo authentication is not suitable for production.

## Deliberate MVP limitation

The first version has no write tools. Human approval and durable audit persistence
will be introduced only after the read-only workflow and evaluation harness are stable.
