from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr


# ==========================
# User Schemas
# ==========================

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str


# ==========================
# Asset Schemas
# ==========================

class AssetCreate(BaseModel):
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str


class AssetUpdate(BaseModel):
    asset_name: Optional[str] = None
    asset_type: Optional[str] = None
    asset_tag: Optional[str] = None
    purchase_date: Optional[date] = None
    status: Optional[str] = None


class AssetResponse(BaseModel):
    id: int
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str

    model_config = ConfigDict(from_attributes=True)


# ==========================
# Allocation Schemas
# ==========================

class AllocationCreate(BaseModel):
    asset_id: int
    employee_id: int
    assigned_date: date


class AllocationUpdate(BaseModel):
    return_date: Optional[date] = None
    allocation_status: str


class AllocationResponse(BaseModel):
    id: int
    asset_id: int
    employee_id: int
    assigned_date: date
    return_date: Optional[date]
    allocation_status: str

    model_config = ConfigDict(from_attributes=True)