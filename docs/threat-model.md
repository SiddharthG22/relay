# Threat model (initial)

## Assets
- Incident and service metadata
- Operational runbooks
- User identity and role
- Integrity of investigation results

## Threats
- Prompt injection in retrieved runbooks or logs
- Unauthorized access to incident data
- Model hallucination or unsupported causal claims
- Malformed tool arguments
- Tool-loop exhaustion
- Spoofed demo identity header

## Mitigations in MVP
- Read-only tools only
- Server-side allow-list authorization on every tool execution
- Constrained tool input schemas
- System instruction to treat retrieved records as untrusted data
- Maximum orchestration turn count
- Explicit evidence and uncertainty requirements in report format

## Known gaps
- Demo identity is a caller-controlled HTTP header
- No durable audit log
- No tenant isolation
- No rate limiting
- No production secrets management
- Prompt-injection defenses are instruction-based and are not a security boundary

These gaps must be addressed before any real enterprise deployment.
