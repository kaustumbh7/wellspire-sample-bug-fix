from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.db.session import get_db
from app.db.models import User, Item, Transfer
from app.schemas import AdminMetrics
from app.api.auth import get_current_user

router = APIRouter()


@router.get("/metrics", response_model=AdminMetrics)
async def get_metrics(
    current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)
):
    """Get admin metrics."""
    # Bug: Wrong SQL aggregation - using wrong column names
    users_result = await db.execute(select(func.count(User.id)))
    total_users = users_result.scalar()

    items_result = await db.execute(select(func.count(Item.id)))
    total_items = items_result.scalar()

    # Bug: Wrong aggregation - counting transfers instead of transfer amounts
    transfers_result = await db.execute(select(func.count(Transfer.id)))
    total_transfers = transfers_result.scalar()

    return AdminMetrics(
        total_users=total_users,
        total_items=total_items,
        total_transfers=total_transfers,
    )
