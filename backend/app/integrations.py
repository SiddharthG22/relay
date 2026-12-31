# Synthetic enterprise records. Keep fixtures deterministic so evaluations are repeatable.

LOGS = [
    {"id": "log-001", "service": "checkout", "level": "ERROR",
     "timestamp": "2026-12-24T18:03:12Z", "message": "POST /payments returned 503",
     "request_id": "req-a81", "deployment": "checkout-2026.12.24.3"},
    {"id": "log-002", "service": "checkout", "level": "ERROR",
     "timestamp": "2026-12-24T18:04:09Z", "message": "PaymentProviderTimeout after 3000ms",
     "request_id": "req-a82", "deployment": "checkout-2026.12.24.3"},
    {"id": "log-003", "service": "payments", "level": "WARN",
     "timestamp": "2026-12-24T18:04:11Z", "message": "Upstream provider latency above threshold",
     "request_id": "req-a82", "deployment": "payments-2026.12.23.1"},
    {"id": "log-004", "service": "checkout", "level": "INFO",
     "timestamp": "2026-12-24T18:05:00Z", "message": "Retry budget exhausted",
     "request_id": "req-a83", "deployment": "checkout-2026.12.24.3"},
    {"id": "log-005", "service": "identity", "level": "INFO",
     "timestamp": "2026-12-24T18:05:22Z", "message": "Token validation succeeded",
     "request_id": "req-a84", "deployment": "identity-2026.12.20.2"},
]

SERVICES = {
    "checkout": {
        "name": "checkout", "owner": "Commerce Platform",
        "dependencies": ["payments", "identity"],
        "tier": "critical", "description": "Customer checkout API",
    },
    "payments": {
        "name": "payments", "owner": "Payments Engineering",
        "dependencies": ["external-payment-provider"],
        "tier": "critical", "description": "Payment orchestration service",
    },
    "identity": {
        "name": "identity", "owner": "Identity Platform",
        "dependencies": [], "tier": "critical", "description": "Authentication and token service",
    },
}

RUNBOOKS = {
    "checkout": (
        "Checkout API runbook: For elevated 5xx errors, inspect upstream payment-provider "
        "latency, compare deployment versions, and check retry exhaustion. Do not disable "
        "authentication or bypass payment validation. Escalate provider-wide incidents "
        "to Payments Engineering."
    ),
    "payments": (
        "Payments runbook: Check provider status and timeout rates. Any provider routing "
        "change requires an approved change record and on-call authorization."
    ),
}

DEPLOYMENTS = [
    {"service": "checkout", "version": "checkout-2026.12.24.3",
     "time": "2026-12-24T17:55:00Z", "actor": "release-bot", "status": "completed"},
    {"service": "payments", "version": "payments-2026.12.23.1",
     "time": "2026-12-23T15:20:00Z", "actor": "release-bot", "status": "completed"},
]

def search_logs(service: str, level: str | None = None) -> list[dict]:
    return [
        row for row in LOGS
        if row["service"] == service and (level is None or row["level"] == level)
    ]

def get_service(service: str) -> dict:
    return SERVICES.get(service, {"error": f"Unknown service: {service}"})

def get_runbook(service: str) -> dict:
    text = RUNBOOKS.get(service)
    return {"service": service, "content": text} if text else {"error": "No runbook found"}

def list_recent_deployments(service: str) -> list[dict]:
    return [d for d in DEPLOYMENTS if d["service"] == service]
