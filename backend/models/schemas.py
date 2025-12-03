# backend/models/schemas.py
from pydantic import BaseModel, EmailStr
from typing import List, Optional


class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: str


class AppointmentRequest(BaseModel):
    appointment_type: str   # "general", "follow_up", "physical", "specialist"
    date: str               # ISO date: "2025-12-03"
    preferred_time_of_day: Optional[str] = None  # "morning" / "afternoon" / None
    reason: Optional[str] = None


class BookingRequest(BaseModel):
    appointment_type: str
    date: str               # ISO date
    start_time: str         # "HH:MM"
    patient: Patient
    reason: Optional[str] = None


class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    date: str
    start_time: str
    appointment_type: str


class ChatMessage(BaseModel):
    conversation_id: str
    user_message: str


class AgentResponse(BaseModel):
    conversation_id: str
    reply_text: str
    suggested_slots: Optional[List[str]] = None
    booked: bool = False
    booking_info: Optional[BookingResponse] = None
    next_action: Optional[str] = None  # "ASK_DATE", "ASK_TYPE", etc.
