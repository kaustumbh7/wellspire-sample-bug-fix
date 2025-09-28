from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import User, Account
from app.core.security import get_password_hash


class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_user_with_account(self, username: str, email: str, password: str):
        """Create a user with an associated account."""
        # Create user
        user = User(
            username=username, email=email, password=get_password_hash(password)
        )

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        # Create account for user
        account = Account(
            user_id=user.id,
            balance=100.0,  # Starting balance
        )

        self.db.add(account)
        await self.db.commit()

        return user
