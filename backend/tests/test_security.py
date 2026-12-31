import pytest
from app.security import Principal, AuthorizationError, authorize
from app.tools import execute_tool

def test_engineer_can_read_logs():
    result = execute_tool("search_logs", {"service": "checkout"}, Principal("alice", "engineer"))
    assert len(result["result"]) > 0

def test_viewer_can_read_logs():
    result = execute_tool("search_logs", {"service": "checkout"}, Principal("bob", "viewer"))
    assert len(result["result"]) > 0

def test_guest_cannot_read_logs():
    with pytest.raises(AuthorizationError):
        execute_tool("search_logs", {"service": "checkout"}, Principal("mallory", "guest"))

def test_unknown_tool_is_not_authorized():
    with pytest.raises(AuthorizationError):
        authorize(Principal("alice", "engineer"), "delete_production_database")
