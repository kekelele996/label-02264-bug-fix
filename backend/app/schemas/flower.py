"""
Flower Pydantic schemas for request validation and response serialization.
"""

from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field


class FlowerQuery(BaseModel):
    """Schema for flower list query parameters."""

    page: int = Field(default=1, ge=1, description="页码")
    page_size: int = Field(default=12, ge=1, le=100, description="每页数量")
    keyword: Optional[str] = Field(default="", description="搜索关键词")
    category: Optional[str] = Field(default="", description="分类筛选")
    sort: Optional[str] = Field(default="default", description="排序方式")


class FlowerInfo(BaseModel):
    """Schema for flower detail in responses."""

    id: int
    name: str
    price: float
    original_price: Optional[float] = None
    category: str
    image: Optional[str] = ""
    images: Optional[str] = ""
    description: Optional[str] = ""
    detail: Optional[str] = ""
    stock: int = 0
    sales: int = 0
    is_hot: bool = False
    is_new: bool = False
    is_recommend: bool = False
    status: int = 1
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class FlowerListResponse(BaseModel):
    """Schema for paginated flower list response."""

    list: List[FlowerInfo]
    total: int
    page: int
    page_size: int


class FlowerCreate(BaseModel):
    """Schema for creating a flower (admin)."""

    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)
    original_price: Optional[float] = None
    category: str = Field(..., min_length=1, max_length=50)
    image: Optional[str] = ""
    images: Optional[str] = ""
    description: Optional[str] = ""
    detail: Optional[str] = ""
    stock: int = Field(default=0, ge=0)
    is_hot: bool = False
    is_new: bool = False
    is_recommend: bool = False
    status: int = Field(default=1, ge=0, le=1)


class FlowerUpdate(BaseModel):
    """Schema for updating a flower (admin)."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    price: Optional[float] = Field(None, gt=0)
    original_price: Optional[float] = None
    category: Optional[str] = Field(None, min_length=1, max_length=50)
    image: Optional[str] = None
    images: Optional[str] = None
    description: Optional[str] = None
    detail: Optional[str] = None
    stock: Optional[int] = Field(None, ge=0)
    is_hot: Optional[bool] = None
    is_new: Optional[bool] = None
    is_recommend: Optional[bool] = None
    status: Optional[int] = Field(None, ge=0, le=1)
