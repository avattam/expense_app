import uuid
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app import models, schemas

async def get_expenses(db: AsyncSession) -> List[models.Expense]:
    # Order by date descending, and secondary by id descending for stable sorting
    result = await db.execute(
        select(models.Expense).order_by(models.Expense.date.desc(), models.Expense.id.desc())
    )
    return list(result.scalars().all())

async def get_expense(db: AsyncSession, expense_id: uuid.UUID) -> Optional[models.Expense]:
    result = await db.execute(
        select(models.Expense).where(models.Expense.id == expense_id)
    )
    return result.scalar_one_or_none()

async def create_expense(db: AsyncSession, expense: schemas.ExpenseCreate) -> models.Expense:
    db_expense = models.Expense(
        date=expense.date,
        amount=expense.amount,
        category=expense.category,
        description=expense.description,
    )
    db.add(db_expense)
    await db.commit()
    await db.refresh(db_expense)
    return db_expense

async def update_expense(
    db: AsyncSession, expense_id: uuid.UUID, expense_update: schemas.ExpenseUpdate
) -> Optional[models.Expense]:
    db_expense = await get_expense(db, expense_id)
    if not db_expense:
        return None
    
    update_data = expense_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_expense, key, value)
        
    await db.commit()
    await db.refresh(db_expense)
    return db_expense

async def delete_expense(db: AsyncSession, expense_id: uuid.UUID) -> bool:
    db_expense = await get_expense(db, expense_id)
    if not db_expense:
        return False
        
    await db.delete(db_expense)
    await db.commit()
    return True
