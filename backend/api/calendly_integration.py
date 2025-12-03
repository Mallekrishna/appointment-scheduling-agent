# backend/api/calendly_integration.py
from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from pydantic import BaseModel

router = APIRouter(tags=["calendly-mock"])


class AvailabilityRequest(BaseModel):
    date: str
    appointment_type: str


class AvailabilityResponse(BaseModel):
    date: str
    available_slots: List[Dict[str, Any]]


class BookingPayload(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient_name: str
    patient_email: str
    patient_phone: str
    reason: str | None = None


@router.post("/calendly/availability", response_model=AvailabilityResponse)
def get_availability(payload: AvailabilityRequest):
    """
   Simple mock implementation: this function always returns a few fixed dummy slots.
   Later, you can replace this with real logic that reads from doctor_schedule.json.
   """

    dummy_slots = [
        {"start_time": "09:00", "end_time": "09:30", "available": True},
        {"start_time": "10:00", "end_time": "10:30", "available": True},
        {"start_time": "14:00", "end_time": "14:30", "available": True},
    ]
    return AvailabilityResponse(date=payload.date, available_slots=dummy_slots)


@router.post("/calendly/book")
def book_appointment(payload: BookingPayload):
    """
    Mock booking – assume success and return fake IDs.
    """
    if payload.start_time not in ["09:00", "10:00", "14:00"]:
        raise HTTPException(status_code=400, detail="Slot not available")

    booking_id = f"bk_{payload.date.replace('-', '')}_{payload.start_time.replace(':', '')}"
    confirmation_code = f"CONF-{booking_id[-6:].upper()}"

    return {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "date": payload.date,
        "start_time": payload.start_time,
        "appointment_type": payload.appointment_type,
    }
