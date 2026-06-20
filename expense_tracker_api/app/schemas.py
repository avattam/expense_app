import datetime
import uuid
from typing import Optional, Literal
from pydantic import BaseModel, ConfigDict, Field

CategoryType = Literal["Food", "Transportation", "Entertainment", "Shopping", "Bills", "Other"]

class ExpenseBase(BaseModel):
    date: datetime.date
    amount: float = Field(..., gt=0, description="Amount spent, must be greater than zero")
    category: CategoryType
    description: str = Field(..., min_length=1, max_length=255)

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    date: Optional[datetime.date] = None
    amount: Optional[float] = Field(None, gt=0)
    category: Optional[CategoryType] = None
    description: Optional[str] = Field(None, min_length=1, max_length=255)

class ExpenseResponse(ExpenseBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)

