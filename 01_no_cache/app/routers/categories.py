from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.models import Category

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/")
async def list_categories(session: AsyncSession = Depends(get_session)):
    result = await session.execute(
        select(Category).order_by(Category.id)
    )
    categories = result.scalars().all()
    return [c.to_dict() for c in categories]
