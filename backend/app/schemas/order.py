"""
Order Pydantic schemas for request validation and response serialization.
"""

from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field


class OrderItemCreate(BaseModel):
    """Schema for an individual item in order creation."""

    flower_id: int = Field(..., description="鲜花ID")
    quantity: int = Field(..., ge=1, description="数量")


class OrderCreate(BaseModel):
    """Schema for order creation request."""

    receiver_name: str = Field(..., min_length=1, max_length=100, description="收货人姓名")
    receiver_phone: str = Field(..., min_length=1, max_length=20, description="收货人电话")
    receiver_address: str = Field(..., min_length=1, max_length=500, description="收货地址")
    remark: Optional[str] = Field(default="", max_length=500, description="备注")
    items: List[OrderItemCreate] = Field(..., min_length=1, description="订单商品列表")


class OrderItemInfo(BaseModel):
    """Schema for order item in responses."""

    id: int
    order_id: int
    flower_id: int
    flower_name: str
    flower_image: Optional[str] = ""
    price: float
    quantity: int
    subtotal: float

    class Config:
        from_attributes = True


class OrderInfo(BaseModel):
    """Schema for order detail in responses."""

    id: int
    order_no: str
    user_id: int
    total_amount: float
    status: int
    receiver_name: str
    receiver_phone: str
    receiver_address: str
    remark: Optional[str] = ""
    items: Optional[List[OrderItemInfo]] = []
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class OrderListResponse(BaseModel):
    """Schema for paginated order list response."""

    list: List[OrderInfo]
    total: int
    page: int
    page_size: int
