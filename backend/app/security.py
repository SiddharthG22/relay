from dataclasses import dataclass

@dataclass(frozen=True)
class Principal:
    user_id: str
    role: str

DEMO_USERS = {
    "alice": Principal("alice", "engineer"),
    "bob": Principal("bob", "viewer"),
    "mallory": Principal("mallory", "guest"),
}

# Explicit allow-list: no model output can alter these permissions.
TOOL_PERMISSIONS = {
    "search_logs": {"engineer", "viewer"},
    "get_service": {"engineer", "viewer"},
    "get_runbook": {"engineer", "viewer"},
    "list_recent_deployments": {"engineer", "viewer"},
}

class AuthorizationError(Exception):
    pass

def authorize(principal: Principal, tool_name: str) -> None:
    allowed_roles = TOOL_PERMISSIONS.get(tool_name, set())
    if principal.role not in allowed_roles:
        raise AuthorizationError(
            f"User '{principal.user_id}' with role '{principal.role}' "
            f"is not authorized to execute '{tool_name}'."
        )
