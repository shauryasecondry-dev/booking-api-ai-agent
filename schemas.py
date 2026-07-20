from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, ConfigDict, field_validator

from models import BookingStatus, UserRole


# ---------------------------------------------------------------------------
# Booking schemas (unchanged from before)
# ---------------------------------------------------------------------------
class BookingCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    customer_phone: Optional[str] = None
    reason: str
    start_time: datetime
    end_time: datetime

    @field_validator("end_time")
    @classmethod
    def end_after_start(cls, v, info):
        start = info.data.get("start_time")
        if start and v <= start:
            raise ValueError("end_time must be after start_time")
        return v


class StatusUpdate(BaseModel):
    status: BookingStatus


class BookingRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    customer_name: str
    customer_email: str
    customer_phone: Optional[str] = None
    reason: str
    start_time: datetime
    end_time: datetime
    status: str
    created_at: datetime


# ---------------------------------------------------------------------------
# Auth schemas
# ---------------------------------------------------------------------------
class UserSignup(BaseModel):
    email: EmailStr
    password: str
    role: UserRole = UserRole.STAFF


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    email: str
    role: str
    created_at: datetime


# ---------------------------------------------------------------------------
# AI agent schemas
# ---------------------------------------------------------------------------
class AgentQuery(BaseModel):
    query: str


class AgentResponse(BaseModel):
    intent: str
    entities: dict
    message: str
    result: Optional[dict] = None
