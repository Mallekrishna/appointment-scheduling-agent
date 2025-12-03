# backend/tools/booking_tool.py
import httpx
from ..models.schemas import BookingRequest, BookingResponse

CALENDLY_BOOK_URL = "http://localhost:8000/api/calendly/book"


async def book_appointment(req: BookingRequest) -> BookingResponse:
    payload = {
        "appointment_type": req.appointment_type,
        "date": req.date,
        "start_time": req.start_time,
        "patient_name": req.patient.name,
        "patient_email": req.patient.email,
        "patient_phone": req.patient.phone,
        "reason": req.reason,
    }

    async with httpx.AsyncClient() as client:
        resp = await client.post(CALENDLY_BOOK_URL, json=payload, timeout=5.0)

    if resp.status_code != 200:
        
        raise Exception(f"Booking failed: {resp.text}")

    data = resp.json()
    return BookingResponse(**data)
