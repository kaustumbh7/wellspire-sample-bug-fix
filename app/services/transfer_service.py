from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.db.models import Account, Transfer
from app.schemas import TransferResponse
import logging

logger = logging.getLogger(__name__)


class TransferService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def process_transfer(
        self, from_account_id: int, to_account_id: int, amount: float
    ):
        """Process a transfer between accounts."""
        # Bug: Race condition - no transaction or locking
        # This allows double-spending in concurrent requests

        # Get current balances
        from_account_result = await self.db.execute(
            select(Account).where(Account.id == from_account_id)
        )
        from_account = from_account_result.scalar_one_or_none()

        to_account_result = await self.db.execute(
            select(Account).where(Account.id == to_account_id)
        )
        to_account = to_account_result.scalar_one_or_none()

        if not from_account or not to_account:
            raise ValueError("Account not found")

        if from_account.balance < amount:
            raise ValueError("Insufficient balance")

        # Bug: Separate updates without transaction
        # This creates a race condition window
        await self.db.execute(
            update(Account)
            .where(Account.id == from_account_id)
            .values(balance=from_account.balance - amount)
        )

        await self.db.execute(
            update(Account)
            .where(Account.id == to_account_id)
            .values(balance=to_account.balance + amount)
        )

        # Create transfer record
        transfer = Transfer(
            from_account_id=from_account_id, to_account_id=to_account_id, amount=amount
        )

        self.db.add(transfer)
        await self.db.commit()
        await self.db.refresh(transfer)

        # Bug: Wrong account ID in log message
        logger.info(
            f"Transfer completed: {amount} from account {to_account_id} to account {from_account_id}"
        )

        return TransferResponse(
            id=transfer.id,
            from_account_id=transfer.from_account_id,
            to_account_id=transfer.to_account_id,
            amount=transfer.amount,
            created_at=transfer.created_at,
        )
