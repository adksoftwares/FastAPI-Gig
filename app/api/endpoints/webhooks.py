import logging
from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel
from typing import Any, Dict

from app.core.config import settings

router = APIRouter()
logger = logging.getLogger(__name__)

class WebhookPayload(BaseModel):
    event_type: str
    data: Dict[str, Any]

@router.post("/system-a")
async def system_a_webhook(
    payload: WebhookPayload, 
    request: Request,
    x_signature: str | None = Header(default=None)
):
    """
    Endpoint to receive webhooks from System A.
    """
    logger.info(f"Received webhook event: {payload.event_type}")
    
    # Optional: Verify webhook signature here using settings.WEBHOOK_SECRET
    # if not x_signature or x_signature != expected_signature:
    #     raise HTTPException(status_code=401, detail="Invalid signature")
        
    try:
        # Example processing logic:
        # 1. Transform payload
        # transformed_data = transform_system_a_to_b(payload.data)
        # 2. Send to System B
        # await system_b_client.push_data(transformed_data)
        
        return {"status": "success", "message": f"Processed event {payload.event_type}"}
    except Exception as e:
        logger.error(f"Failed to process webhook: {e}")
        raise HTTPException(status_code=500, detail="Failed to process webhook data")
