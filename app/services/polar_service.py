import logging
import uuid
from polar_sdk import Polar
from app.core.config import settings

logger = logging.getLogger(__name__)


def create_checkout_url(telegram_id: int | None, user_id: uuid.UUID | None = None) -> str | None:
    if not settings.polar_access_token:
        logger.warning("POLAR_ACCESS_TOKEN not set")
        return None
    if not settings.polar_product_id:
        logger.warning("POLAR_PRODUCT_ID not set")
        return None

    metadata = {}
    if telegram_id:
        metadata["telegram_id"] = str(telegram_id)
    if user_id:
        metadata["user_id"] = str(user_id)

    with Polar(access_token=settings.polar_access_token) as polar:
        res = polar.checkouts.create(request={
            "products": [settings.polar_product_id],
            "success_url": settings.polar_success_url,
            "metadata": metadata,
        })
        return res.url
from polar_sdk import Polar
from app.core.config import POLAR_SH_WEBHOOK_URL, POLAR_SH_ACTIVE

polar = Polar(webhook_url=POLAR_SH_WEBHOOK_URL) if POLAR_SH_ACTIVE else None

async def handle_polar_webhook(webhook_data=None):
    if not POLAR_SH_ACTIVE or polar is None:
        raise Exception("Polar.sh integration is not active")
    
    if webhook_data is None:
        # Simulate data if not provided (for testing)
        webhook_data = {
            "event": "payment.success",
            "transaction_id": "POLAR123456",
            "amount": 150000,
            "currency": "IDR",
            "user_id": "user_123"
        }
    
    # Process webhook logic
    event_type = webhook_data.get("event")
    transaction_id = webhook_data.get("transaction_id")
    amount = webhook_data.get("amount")
    user_id = webhook_data.get("user_id")
    
    # Example: Update payment status in database
    # async with get_db() as db:
    #     payment = await db.query(Payment).filter(Payment.transaction_id == transaction_id).first()
    #     if payment:
    #         payment.status = "completed"
    #         await db.commit()
    
    return {
        "status": "success",
        "event": event_type,
        "transaction_id": transaction_id
    }
