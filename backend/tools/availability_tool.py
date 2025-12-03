# backend/tools/availability_tool.py
import httpx
from typing import List
from ..models.schemas import AppointmentRequest


CALENDLY_AVAILABILITY_URL = "http://localhost:8000/api/calendly/availability"


APPOINTMENT_DURATIONS = {
    "general": 30,
    "follow_up": 15,
    "physical": 45,
    "specialist": 60,
}


async def get_available_slots(request: AppointmentRequest) -> List[str]:
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            CALENDLY_AVAILABILITY_URL,
            json={"date": request.date, "appointment_type": request.appointment_type},
            timeout=5.0,
        )
    resp.raise_for_status()
    data = resp.json()
    slots = data["available_slots"]

    # Time-of-day filter
    filtered = []
    for slot in slots:
        hour = int(slot["start_time"].split(":")[0])
        if request.preferred_time_of_day == "morning" and hour >= 12:
            continue
        if request.preferred_time_of_day == "afternoon" and hour < 12:
            continue
        filtered.append(slot["start_time"])

    return filtered
