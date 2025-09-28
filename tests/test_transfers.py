import pytest
import asyncio
from fastapi.testclient import TestClient
from app.main import app
from app.db.models import Account
from sqlalchemy import select

client = TestClient(app)


def test_create_transfer():
    """Test creating a transfer."""
    # Create two users with accounts
    user1_data = {
        "username": "transferuser1",
        "email": "transferuser1@example.com",
        "password": "password",
    }

    user2_data = {
        "username": "transferuser2",
        "email": "transferuser2@example.com",
        "password": "password",
    }

    # Create users
    response = client.post("/users/", json=user1_data)
    assert response.status_code == 200

    response = client.post("/users/", json=user2_data)
    assert response.status_code == 200

    # Login as user1
    login_data = {"username": "transferuser1", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]

    # Create transfer (we need to get account IDs from the database)
    # For now, assume account IDs 1 and 2 exist
    transfer_data = {"from_account_id": 1, "to_account_id": 2, "amount": 25.0}

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/transfers/", json=transfer_data, headers=headers)
    assert response.status_code == 200

    transfer = response.json()
    assert transfer["from_account_id"] == 1
    assert transfer["to_account_id"] == 2
    assert transfer["amount"] == 25.0


def test_transfer_insufficient_balance():
    """Test transfer with insufficient balance."""
    # Create user
    user_data = {
        "username": "pooruser",
        "email": "pooruser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login
    login_data = {"username": "pooruser", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Try to transfer more than balance
    transfer_data = {
        "from_account_id": 1,  # Assuming account 1 has limited balance
        "to_account_id": 2,
        "amount": 1000.0,  # Large amount
    }

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/transfers/", json=transfer_data, headers=headers)
    assert response.status_code == 400


def test_transfer_negative_amount():
    """Test transfer with negative amount."""
    user_data = {
        "username": "negativeuser",
        "email": "negativeuser@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user_data)
    assert response.status_code == 200

    # Login
    login_data = {"username": "negativeuser", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Try negative amount
    transfer_data = {"from_account_id": 1, "to_account_id": 2, "amount": -10.0}

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/transfers/", json=transfer_data, headers=headers)
    assert response.status_code == 400


@pytest.mark.asyncio
async def test_concurrent_transfers(db_session):
    """Test concurrent transfers to detect race conditions."""
    # This test will fail due to the race condition bug
    from app.services.transfer_service import TransferService

    # Create two accounts with known balances
    account1 = Account(user_id=1, balance=100.0)
    account2 = Account(user_id=2, balance=50.0)

    db_session.add(account1)
    db_session.add(account2)
    await db_session.commit()
    await db_session.refresh(account1)
    await db_session.refresh(account2)

    # Create transfer service
    transfer_service = TransferService(db_session)

    # Create concurrent transfer tasks
    async def transfer_task():
        try:
            return await transfer_service.process_transfer(
                account1.id, account2.id, 30.0
            )
        except Exception as e:
            return None

    # Run multiple concurrent transfers
    tasks = [transfer_task() for _ in range(3)]
    results = await asyncio.gather(*tasks)

    # Check final balances
    result1 = await db_session.execute(select(Account).where(Account.id == account1.id))
    final_account1 = result1.scalar_one()

    result2 = await db_session.execute(select(Account).where(Account.id == account2.id))
    final_account2 = result2.scalar_one()

    # Account1 should have: 100 - (30 * successful_transfers)
    # Account2 should have: 50 + (30 * successful_transfers)
    # Due to race condition, we might have incorrect balances
    expected_account1_balance = 100.0 - (
        30.0 * len([r for r in results if r is not None])
    )
    expected_account2_balance = 50.0 + (
        30.0 * len([r for r in results if r is not None])
    )

    # These assertions will fail due to the race condition
    assert final_account1.balance == expected_account1_balance
    assert final_account2.balance == expected_account2_balance


def test_transfer_unauthorized():
    """Test transfer from account user doesn't own."""
    # Create two users
    user1_data = {
        "username": "owner",
        "email": "owner@example.com",
        "password": "password",
    }

    user2_data = {
        "username": "notowner",
        "email": "notowner@example.com",
        "password": "password",
    }

    response = client.post("/users/", json=user1_data)
    assert response.status_code == 200

    response = client.post("/users/", json=user2_data)
    assert response.status_code == 200

    # Login as user2 (not the owner)
    login_data = {"username": "notowner", "password": "password"}
    response = client.post("/auth/login", json=login_data)
    token = response.json()["access_token"]

    # Try to transfer from user1's account
    transfer_data = {
        "from_account_id": 1,  # Assuming this belongs to user1
        "to_account_id": 2,
        "amount": 25.0,
    }

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/transfers/", json=transfer_data, headers=headers)
    assert response.status_code == 403
