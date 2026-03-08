from typing import List

from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.database import get_db
from app.models.models import User, Product
from app.schemas.schemas import ProductOut, ProductBase, ProductCreate

router = APIRouter(
    prefix='/products',
    tags=['Products']
)


@router.post('/', response_model=ProductOut)
async def create_product(
    product_data: ProductCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_product = Product(
        **product_data.model_dump(),
        owner_id=current_user.id
    )
    
    db.add(new_product)
    await db.commit()
    await db.refresh(new_product)
    return new_product


@router.get('/', response_model=List[ProductOut])
async def get_all_products(
    category_id: int = None,
    limit: int = 10,
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    query = select(Product)
    
    if category_id:
        query = query.where(Product.category_id == category_id)
    
    query = query.offset(offset).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()


@router.delete('/{product_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.owner_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this product. Keep your hands off!"
        )
    
    await db.delete(product)
    await db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)