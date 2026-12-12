from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_core_db_connector_critical_blast_radius():
    """Modifying core db_connector must trigger 100% CRITICAL blast radius."""
    response = client.post(
        "/simulate-change",
        json={"target_module": "sample_repo.db_connector"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risk_tier"] == "CRITICAL"
    assert data["blast_radius_percentage"] == 100.0
    assert "sample_repo.auth_service" in data["direct_dependents"]
    assert "sample_repo.pricing_engine" in data["direct_dependents"]
    assert "sample_repo.api_gateway" in data["transitive_dependents"]


def test_mid_tier_pricing_engine_medium_blast_radius():
    """Modifying pricing_engine impacts order_processor (direct) & api_gateway (transitive)."""
    response = client.post(
        "/simulate-change",
        json={"target_module": "sample_repo.pricing_engine"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risk_tier"] == "MEDIUM"
    assert data["blast_radius_percentage"] == 50.0
    assert data["direct_dependents"] == ["sample_repo.order_processor"]
    assert data["transitive_dependents"] == ["sample_repo.api_gateway"]


def test_edge_api_gateway_low_blast_radius():
    """Modifying leaf api_gateway has 0 downstream dependents (LOW risk)."""
    response = client.post(
        "/simulate-change",
        json={"target_module": "sample_repo.api_gateway"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risk_tier"] == "LOW"
    assert data["blast_radius_percentage"] == 0.0
    assert data["total_impacted_count"] == 0


def test_nonexistent_module_returns_404():
    """Querying an unknown module returns a clean HTTP 404."""
    response = client.post(
        "/simulate-change",
        json={"target_module": "sample_repo.ghost_module"},
    )
    assert response.status_code == 404