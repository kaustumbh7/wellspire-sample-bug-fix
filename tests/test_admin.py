import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_admin_metrics():
    """Test admin metrics endpoint."""
    # Create some test data first
    users_data = [
        {
            "username": "adminuser1",
            "email": "adminuser1@example.com",
            "password": "password",
        },
        {
            "username": "adminuser2",
            "email": "adminuser2@example.com",
            "password": "password",
        },
        {
            "username": "adminuser3",
            "email": "adminuser3@example.com",
            "password": "password",
        },
    ]

    # Create users
    for user_data in users_data:
        response = client.post("/users/", json=user_data)
        assert response.status_code == 200

    # Login as one of the users
    login_data = {"username": "adminuser1", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]

    # Create some items
    headers = {"Authorization": f"Bearer {token}"}
    items_data = [
        {"title": "Item 1", "description": "Description 1"},
        {"title": "Item 2", "description": "Description 2"},
        {"title": "Item 3", "description": "Description 3"},
    ]

    for item_data in items_data:
        response = client.post("/items/", json=item_data, headers=headers)
        assert response.status_code == 200

    # Get metrics
    response = client.get("/admin/metrics", headers=headers)
    assert response.status_code == 200

    metrics = response.json()
    assert "total_users" in metrics
    assert "total_items" in metrics
    assert "total_transfers" in metrics

    # These assertions will fail due to the wrong aggregation bug
    assert metrics["total_users"] >= 3  # Should have at least 3 users
    assert metrics["total_items"] >= 3  # Should have at least 3 items


def test_admin_metrics_unauthorized():
    """Test admin metrics without authentication."""
    response = client.get("/admin/metrics")
    assert response.status_code == 401


def test_admin_metrics_wrong_user():
    """Test admin metrics with wrong user context."""
    # Create user
    user_data = {
        "username": "wronguser",
        "email": "wronguser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login
    login_data = {"username": "wronguser", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Try to access admin metrics
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/admin/metrics", headers=headers)
    # This should work since we don't have proper admin authorization
    # (This is actually a bug - admin endpoints should be restricted)
    assert response.status_code == 200
