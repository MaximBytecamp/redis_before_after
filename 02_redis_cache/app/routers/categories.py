from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.models import Category
from app.cache_service import get_cached_categories, set_cached_categories 
router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/")
async def list_categories(session: AsyncSession = Depends(get_session)):
    cached = await get_cached_categories()
    if cached is not None:
        return cached
    
    result = await session.execute(
        select(Category).order_by(Category.id)
    )
    categories = result.scalars().all()
    data = [c.to_dict() for c in categories]

    await set_cached_categories(data)

    return data


