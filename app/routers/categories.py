from typing import List

from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.database import get_db
from app.models.models import User, Category
from app.schemas.schemas import CategoryOut, CategoryCreate, CategoryBase

router = APIRouter(
    prefix="/categories",
    tags=['Categoires']
)


@router.post('/', response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_data: CategoryCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Category).where(Category.name == category_data.name))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Category already exists")
    
    new_category = Category(name=category_data.name)
    db.add(new_category)
    await db.commit()
    await db.refresh(new_category)
    return new_category


@router.get('/', response_model=List[CategoryOut])
async def get_categories(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Category))
    categories = result.scalars().all()
    return categories