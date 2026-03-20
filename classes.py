from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9]+$")
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=50,
        pattern=r"^[A-Za-z\d@$!%*#?&]{8,}$"
    )
    full_name: Optional[str] = Field(
        None, 
        min_length=3, 
        max_length=100, 
        pattern=r"^[A-Za-zА-я\s]+$"
    )
    age: Optional[int] = Field(None, ge=18, le=120)
    is_active: bool = True


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    full_name: Optional[str]
    age: Optional[int]


class ItemCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    price: float = Field(ge=0.01, le=1_000_000)
    tax: float = Field(0, ge=0, le=100)
    tags: Optional[List[str]] = Field(None, max_length=5)
    in_stock: bool = False
    quantity: int = Field(0, ge=0, le=1000)


class ItemResponse(ItemCreate):
    final_price: float


class UserFilterInput(BaseModel):
    name: str
    age: int
    active: bool


class FilterCriteria(BaseModel):
    min_age: Optional[int] = Field(None, ge=0, le=150)
    max_age: Optional[int] = Field(None, ge=0, le=150)
    active_only: Optional[bool] = False


class FilterUsersRequest(BaseModel):
    users: List[UserFilterInput] = Field(max_length=100)
    filters: FilterCriteria


class FilterUsersResponse(BaseModel):
    total_input: int
    filtered_count: int
    filtered_users: List[UserFilterInput]
    applied_filters: FilterCriteria


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = Field(
        None, min_length=3, max_length=100, pattern=r"^[A-Za-z]+$"
    )
    age: Optional[int] = Field(None, ge=18, le=120)
    is_active: Optional[bool] = None
