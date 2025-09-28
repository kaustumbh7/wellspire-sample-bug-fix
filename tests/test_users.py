import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.models import User
from app.core.security import verify_password

client = TestClient(app)


def test_create_user():
    """Test user creation."""
    user_data = {
        "username": "newuser",
        "email": "newuser@example.com",
        "password": "securepassword123",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    user = response.json()
    assert user["username"] == "newuser"
    assert user["email"] == "newuser@example.com"
    assert "password" not in user  # Password should not be in response


def test_create_user_duplicate_username():
    """Test creating user with duplicate username."""
    user_data = {
        "username": "duplicate",
        "email": "duplicate@example.com",
        "password": "password",
    }

    # Create first user
    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Try to create second user with same username
    user_data["email"] = "different@example.com"
    response = client.post("/users/", json=user_data)
    assert response.status_code == 400


def test_create_user_invalid_email():
    """Test creating user with invalid email."""
    user_data = {
        "username": "invalidemail",
        "email": "not-an-email",  # Invalid email format
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 400


def test_get_user():
    """Test getting user by ID."""
    # First create a user
    user_data = {
        "username": "getuser",
        "email": "getuser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200
    user = response.json()

    # Get the user
    response = client.get(f"/users/{user['id']}")
    assert response.status_code == 200
    assert response.json()["username"] == "getuser"


def test_get_nonexistent_user():
    """Test getting non-existent user."""
    response = client.get("/users/99999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_password_hashing(db_session):
    """Test that passwords are properly hashed in database."""
    # This test will fail due to the bug in users.py
    from sqlalchemy import text

    user_data = {
        "username": "hashtest",
        "email": "hashtest@example.com",
        "password": "testpassword",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Get user from database
    result = await db_session.execute(
        text("SELECT password FROM users WHERE username = 'hashtest'")
    )
    stored_password = result.scalar()

    # Password should be hashed, not plaintext
    assert stored_password != "testpassword"
    assert verify_password("testpassword", stored_password)
