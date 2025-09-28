from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, text
from sqlalchemy.orm import selectinload
from app.db.session import get_db
from app.db.models import Item, User
from app.schemas import ItemCreate, ItemResponse, ItemSearch
from app.api.auth import get_current_user
from typing import List

router = APIRouter()


@router.post("/", response_model=ItemResponse)
async def create_item(
    item: ItemCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create a new item."""
    db_item = Item(
        title=item.title, description=item.description, owner_id=current_user.id
    )

    db.add(db_item)
    await db.commit()
    await db.refresh(db_item)

    return db_item


@router.get("/", response_model=List[ItemResponse])
async def search_items(
    q: str = Query(..., description="Search query"),
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """Search items with pagination."""
    # Bug: SQL injection vulnerability - using raw string formatting
    query = (
        f"SELECT * FROM items WHERE title ILIKE '%{q}%' OR description ILIKE '%{q}%'"
    )

    # Calculate offset
    offset = (page - 1) * per_page

    # Execute raw SQL (vulnerable to injection)
    result = await db.execute(text(query))
    items = result.fetchall()

    # Bug: Off-by-one error in pagination calculation
    total_items = len(items)
    total_pages = (
        total_items + per_page - 1
    ) // per_page  # Should be: total_pages = (total_items + per_page - 1) // per_page

    # Apply pagination
    paginated_items = items[offset : offset + per_page]

    # Convert to ItemResponse objects
    item_responses = []
    for item in paginated_items:
        item_responses.append(
            ItemResponse(
                id=item.id,
                title=item.title,
                description=item.description,
                owner_id=item.owner_id,
                created_at=item.created_at,
            )
        )

    return item_responses


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    """Get item by ID."""
    result = await db.execute(select(Item).where(Item.id == item_id))
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return item
