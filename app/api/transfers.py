from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.db.models import Account, Transfer, User
from app.schemas import TransferCreate, TransferResponse
from app.api.auth import get_current_user
from app.services.transfer_service import TransferService

router = APIRouter()


@router.post("/", response_model=TransferResponse)
async def create_transfer(
    transfer: TransferCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create a new transfer."""
    # Verify accounts exist and user has access
    from_account_result = await db.execute(
        select(Account).where(Account.id == transfer.from_account_id)
    )
    from_account = from_account_result.scalar_one_or_none()

    to_account_result = await db.execute(
        select(Account).where(Account.id == transfer.to_account_id)
    )
    to_account = to_account_result.scalar_one_or_none()

    if not from_account or not to_account:
        raise HTTPException(status_code=404, detail="Account not found")

    if from_account.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="Not authorized to transfer from this account"
        )

    if transfer.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    if from_account.balance < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    # Use transfer service (which has concurrency bugs)
    transfer_service = TransferService(db)
    result = await transfer_service.process_transfer(
        transfer.from_account_id, transfer.to_account_id, transfer.amount
    )

    return result
