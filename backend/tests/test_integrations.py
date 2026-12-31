from app.integrations import search_logs, get_service, get_runbook, list_recent_deployments

def test_checkout_error_logs_are_deterministic():
    rows = search_logs("checkout", "ERROR")
    assert [row["id"] for row in rows] == ["log-001", "log-002"]

def test_service_catalog_includes_dependencies():
    service = get_service("checkout")
    assert service["dependencies"] == ["payments", "identity"]

def test_runbook_exists():
    assert "provider latency" in get_runbook("checkout")["content"]

def test_deployments_are_scoped_to_service():
    rows = list_recent_deployments("checkout")
    assert all(row["service"] == "checkout" for row in rows)
