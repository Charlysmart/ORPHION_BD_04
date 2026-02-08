from itertools import count
from unittest import result
from fastapi import HTTPException, status
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from model.link import Link

class LinkCRUD:
    async def add_link_db(self, db: AsyncSession, **linkInfo):
        stmt = Link(**linkInfo)
        db.add(stmt)
        try:
            await db.commit()
            await db.refresh(stmt)
        except:
            await db.rollback()
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Couldn't generate link")
        return "http://127.0.0.1:8000/" + stmt.code
    
    async def fetch_link(self, db: AsyncSession, code: str):
        stmt = await db.execute(select(Link).where(Link.code == code))
        result = stmt.scalar_one_or_none()
        return result
    
    async def update_count(self, db: AsyncSession, code: str):
        stmt = await db.execute(update(Link).where(Link.code == code).values(count = Link.count + 1))
        try:
            await db.commit()
        except:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to update count")
        return True
