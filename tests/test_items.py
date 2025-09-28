import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_item():
    """Test creating an item."""
    # First create a user and get auth token
    user_data = {
        "username": "itemuser",
        "email": "itemuser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login to get token
    login_data = {"username": "itemuser", "password": "password"}

    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]

    # Create item
    item_data = {"title": "Test Item", "description": "A test item"}

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/items/", json=item_data, headers=headers)
    assert response.status_code == 200

    item = response.json()
    assert item["title"] == "Test Item"
    assert item["description"] == "A test item"


def test_search_items():
    """Test searching items."""
    # Create some test items first
    user_data = {
        "username": "searchuser",
        "email": "searchuser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login
    login_data = {"username": "searchuser", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Create items
    headers = {"Authorization": f"Bearer {token}"}
    items_data = [
        {"title": "Python Book", "description": "Learn Python programming"},
        {"title": "JavaScript Guide", "description": "Complete JS tutorial"},
        {"title": "Database Design", "description": "SQL and database concepts"},
    ]

    for item_data in items_data:
        response = client.post("/items/", json=item_data, headers=headers)
        assert response.status_code == 200

    # Search for items
    response = client.get("/items/?q=Python")
    assert response.status_code == 200

    items = response.json()
    assert len(items) >= 1
    assert any("Python" in item["title"] for item in items)


def test_search_items_sql_injection():
    """Test that SQL injection is prevented."""
    # This test will fail due to the SQL injection vulnerability
    malicious_query = "'; DROP TABLE items; --"

    response = client.get(f"/items/?q={malicious_query}")
    # Should not return 500 error (SQL injection successful)
    assert response.status_code != 500

    # Should return empty results or handle gracefully
    assert response.status_code in [200, 400]


def test_pagination():
    """Test pagination functionality."""
    # Create multiple items
    user_data = {
        "username": "pageuser",
        "email": "pageuser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login
    login_data = {"username": "pageuser", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Create multiple items
    headers = {"Authorization": f"Bearer {token}"}
    for i in range(15):
        item_data = {"title": f"Item {i}", "description": f"Description {i}"}
        response = client.post("/items/", json=item_data, headers=headers)
        assert response.status_code == 200

    # Test pagination
    response = client.get("/items/?q=Item&page=1&per_page=5")
    assert response.status_code == 200

    items = response.json()
    assert len(items) <= 5  # Should not exceed per_page

    # Test second page
    response = client.get("/items/?q=Item&page=2&per_page=5")
    assert response.status_code == 200

    items_page2 = response.json()
    # Should have different items than page 1
    assert len(items_page2) <= 5


def test_get_item():
    """Test getting item by ID."""
    # Create user and item
    user_data = {
        "username": "getitemuser",
        "email": "getitemuser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login
    login_data = {"username": "getitemuser", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Create item
    headers = {"Authorization": f"Bearer {token}"}
    item_data = {"title": "Get Item Test", "description": "Test item"}
    response = client.post("/items/", json=item_data, headers=headers)
    assert response.status_code == 200
    item = response.json()

    # Get item by ID
    response = client.get(f"/items/{item['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Get Item Test"


def test_get_nonexistent_item():
    """Test getting non-existent item."""
    response = client.get("/items/99999")
    assert response.status_code == 404
