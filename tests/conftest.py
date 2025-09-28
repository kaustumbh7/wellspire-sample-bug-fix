import pytest
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import StaticPool
from app.db.base import Base
from app.db.models import User, Account, Item, Transfer, Invoice
from app.main import app
from fastapi.testclient import TestClient
from httpx import AsyncClient


# Test database URL
TEST_DATABASE_URL = "sqlite+aiosqlite:///./test.db"


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def test_engine():
    """Create test database engine."""
    engine = create_async_engine(
        TEST_DATABASE_URL,
        poolclass=StaticPool,
        connect_args={"check_same_thread": False},
    )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def db_session(test_engine):
    """Create database session for tests."""
    async_session = async_sessionmaker(
        test_engine, class_=AsyncSession, expire_on_commit=False
    )

    async with async_session() as session:
        yield session
        await session.rollback()


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
async def async_client():
    """Create async test client."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
async def test_user(db_session):
    """Create a test user."""
    user = User(
        username="testuser",
        email="test@example.com",
        password="plaintext_password",  # This will fail the hash test
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    # Create account for user
    account = Account(user_id=user.id, balance=100.0)
    db_session.add(account)
    await db_session.commit()
    await db_session.refresh(account)

    return user, account


@pytest.fixture
async def test_user2(db_session):
    """Create a second test user."""
    user = User(
        username="testuser2", email="test2@example.com", password="plaintext_password2"
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    # Create account for user
    account = Account(user_id=user.id, balance=50.0)
    db_session.add(account)
    await db_session.commit()
    await db_session.refresh(account)

    return user, account
