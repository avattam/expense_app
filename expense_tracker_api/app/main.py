import uuid
from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from app import crud, schemas, database
from app.config import settings

app = FastAPI(
    title="Expense Tracker API",
    description="Backend CRUD API for Expense Tracker application",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy"}

@app.get("/api/expenses", response_model=List[schemas.ExpenseResponse])
async def get_all_expenses(db: AsyncSession = Depends(database.get_db)):
    return await crud.get_expenses(db)

@app.post(
    "/api/expenses",
    response_model=schemas.ExpenseResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_expense(
    expense: schemas.ExpenseCreate, db: AsyncSession = Depends(database.get_db)
):
    return await crud.create_expense(db, expense)

@app.put("/api/expenses/{expense_id}", response_model=schemas.ExpenseResponse)
async def update_expense(
    expense_id: uuid.UUID,
    expense_update: schemas.ExpenseUpdate,
    db: AsyncSession = Depends(database.get_db),
):
    updated = await crud.update_expense(db, expense_id, expense_update)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found",
        )
    return updated

@app.delete("/api/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_expense(
    expense_id: uuid.UUID, db: AsyncSession = Depends(database.get_db)
):
    success = await crud.delete_expense(db, expense_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found",
        )
