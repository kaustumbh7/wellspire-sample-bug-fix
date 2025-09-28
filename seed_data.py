#!/usr/bin/env python3
"""
Seed data script for Bug Hunt API.
Creates test users, accounts, and items for testing.
"""

import asyncio
import sys
import os

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "app"))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import text
from app.db.base import Base
from app.db.models import User, Account, Item, Transfer
from app.core.security import get_password_hash


async def seed_database():
    """Seed the database with test data."""

    # Database URL - use environment variable or default
    database_url = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./seed.db")

    # Create engine
    engine = create_async_engine(database_url)

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create session
    async_session = async_sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )

    async with async_session() as session:
        try:
            # Create test users
            users_data = [
                {
                    "username": "alice",
                    "email": "alice@example.com",
                    "password": "alice123",
                },
                {"username": "bob", "email": "bob@example.com", "password": "bob123"},
                {
                    "username": "charlie",
                    "email": "charlie@example.com",
                    "password": "charlie123",
                },
                {
                    "username": "diana",
                    "email": "diana@example.com",
                    "password": "diana123",
                },
            ]

            created_users = []
            for user_data in users_data:
                user = User(
                    username=user_data["username"],
                    email=user_data["email"],
                    password=get_password_hash(
                        user_data["password"]
                    ),  # Properly hash passwords
                )
                session.add(user)
                created_users.append(user)

            await session.commit()

            # Refresh users to get IDs
            for user in created_users:
                await session.refresh(user)

            # Create accounts for users
            accounts_data = [
                {"user_id": created_users[0].id, "balance": 1000.0},  # Alice
                {"user_id": created_users[1].id, "balance": 500.0},  # Bob
                {"user_id": created_users[2].id, "balance": 750.0},  # Charlie
                {"user_id": created_users[3].id, "balance": 200.0},  # Diana
            ]

            created_accounts = []
            for account_data in accounts_data:
                account = Account(
                    user_id=account_data["user_id"], balance=account_data["balance"]
                )
                session.add(account)
                created_accounts.append(account)

            await session.commit()

            # Refresh accounts to get IDs
            for account in created_accounts:
                await session.refresh(account)

            # Create test items
            items_data = [
                {
                    "title": "Python Programming Book",
                    "description": "Learn Python from scratch",
                    "owner_id": created_users[0].id,
                },
                {
                    "title": "JavaScript Guide",
                    "description": "Complete JavaScript tutorial",
                    "owner_id": created_users[1].id,
                },
                {
                    "title": "Database Design",
                    "description": "SQL and database concepts",
                    "owner_id": created_users[0].id,
                },
                {
                    "title": "Web Development",
                    "description": "Full-stack web development",
                    "owner_id": created_users[2].id,
                },
                {
                    "title": "Machine Learning",
                    "description": "AI and ML fundamentals",
                    "owner_id": created_users[1].id,
                },
            ]

            for item_data in items_data:
                item = Item(
                    title=item_data["title"],
                    description=item_data["description"],
                    owner_id=item_data["owner_id"],
                )
                session.add(item)

            await session.commit()

            # Create some test transfers
            transfers_data = [
                {
                    "from_account_id": created_accounts[0].id,
                    "to_account_id": created_accounts[1].id,
                    "amount": 100.0,
                },
                {
                    "from_account_id": created_accounts[1].id,
                    "to_account_id": created_accounts[2].id,
                    "amount": 50.0,
                },
                {
                    "from_account_id": created_accounts[2].id,
                    "to_account_id": created_accounts[3].id,
                    "amount": 75.0,
                },
            ]

            for transfer_data in transfers_data:
                transfer = Transfer(
                    from_account_id=transfer_data["from_account_id"],
                    to_account_id=transfer_data["to_account_id"],
                    amount=transfer_data["amount"],
                )
                session.add(transfer)

            await session.commit()

            print("✅ Database seeded successfully!")
            print(f"Created {len(created_users)} users")
            print(f"Created {len(created_accounts)} accounts")
            print(f"Created {len(items_data)} items")
            print(f"Created {len(transfers_data)} transfers")

            # Print account information for testing
            print("\nAccount information for testing:")
            for i, account in enumerate(created_accounts):
                user = created_users[i]
                print(
                    f"  {user.username}: Account ID {account.id}, Balance ${account.balance}"
                )

        except Exception as e:
            print(f"❌ Error seeding database: {e}")
            await session.rollback()
            raise
        finally:
            await session.close()
            await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed_database())
