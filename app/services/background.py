import asyncio
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import User, Invoice
from app.db.base import AsyncSessionLocal

logger = logging.getLogger(__name__)

# Bug: Global list causing unbounded memory growth
invoices = []


async def background_invoice_generator():
    """Background task that generates invoices."""
    logger.info("Starting background invoice generator")

    while True:
        try:
            async with AsyncSessionLocal() as db:
                # Get all users
                result = await db.execute(select(User))
                users = result.scalars().all()

                for user in users:
                    # Generate a random invoice amount
                    import random

                    amount = random.uniform(10.0, 100.0)

                    # Create invoice
                    invoice = Invoice(user_id=user.id, amount=amount)

                    db.add(invoice)
                    await db.commit()

                    # Bug: Store in global list causing memory leak
                    invoices.append(
                        {
                            "user_id": user.id,
                            "amount": amount,
                            "timestamp": asyncio.get_event_loop().time(),
                        }
                    )

                    logger.info(f"Generated invoice for user {user.id}: ${amount:.2f}")

                # Bug: Too short sleep causing high CPU usage
                await asyncio.sleep(0.1)  # Should be much longer, like 60.0

        except Exception as e:
            logger.error(f"Error in background invoice generator: {e}")
            await asyncio.sleep(1)


async def start_background_tasks():
    """Start all background tasks."""
    asyncio.create_task(background_invoice_generator())
