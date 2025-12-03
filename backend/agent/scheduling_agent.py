# backend/agent/scheduling_agent.py
from typing import Dict, Any, List
from ..models.schemas import ChatMessage, AgentResponse, AppointmentRequest, BookingRequest, Patient
from ..tools.availability_tool import get_available_slots
from ..tools.booking_tool import book_appointment
from ..rag.faq_rag import answer_faq
from .prompts import get_greeting


CONVERSATIONS: Dict[str, Dict[str, Any]] = {}


def _get_state(conv_id: str) -> Dict[str, Any]:
    if conv_id not in CONVERSATIONS:
        CONVERSATIONS[conv_id] = {
            "intent": None,
            "appointment_type": None,
            "date": None,
            "preferred_time_of_day": None,
            "selected_slot": None,
            "patient": {},
            "last_question": None,
        }
    return CONVERSATIONS[conv_id]


async def handle_message(msg: ChatMessage) -> AgentResponse:
    state = _get_state(msg.conversation_id)
    text = msg.user_message.lower().strip()

    # First message → greeting + intent guess
    if state["intent"] is None:
        # simple intent detection
        if any(w in text for w in ["book", "appointment", "see doctor", "consult"]):
            state["intent"] = "schedule"
            reply = "Sure, I can help you book an appointment. What is the main reason for your visit?"
            state["last_question"] = "ASK_REASON"
        elif any(w in text for w in ["hours", "insurance", "location", "address"]):
            state["intent"] = "faq"
            faq_answer = answer_faq(msg.user_message)
            reply = faq_answer
        else:
            reply = get_greeting()
        return AgentResponse(conversation_id=msg.conversation_id, reply_text=reply)

    # FAQ interrupt while scheduling
    if state["intent"] == "schedule" and any(
        w in text for w in ["hours", "insurance", "location", "address"]
    ):
        faq_answer = answer_faq(msg.user_message)
        reply = (
            faq_answer
            + "\n\nShall we continue with your appointment booking?"
        )
        return AgentResponse(conversation_id=msg.conversation_id, reply_text=reply)

    # Scheduling flow
    if state["intent"] == "schedule":
        return await _handle_schedule_flow(msg, state)

    # FAQ standalone
    if state["intent"] == "faq":
        faq_answer = answer_faq(msg.user_message)
        return AgentResponse(conversation_id=msg.conversation_id, reply_text=faq_answer)

    # fallback
    return AgentResponse(conversation_id=msg.conversation_id, reply_text=get_greeting())


async def _handle_schedule_flow(msg: ChatMessage, state: Dict[str, Any]) -> AgentResponse:
    text = msg.user_message.strip()

    # Step 1: Reason → decide appointment_type (very simple rules)
    if state["last_question"] == "ASK_REASON":
        reason = text.lower()
        if "follow" in reason:
            state["appointment_type"] = "follow_up"
        elif "physical" in reason or "annual check" in reason:
            state["appointment_type"] = "physical"
        elif "eye" in reason or "skin" in reason or "heart" in reason:
            state["appointment_type"] = "specialist"
        else:
            state["appointment_type"] = "general"

        state["reason"] = text
        state["last_question"] = "ASK_DATE"
        reply = (
            "Got it. When would you like to come in? You can say a date like "
            "'2025-12-05' and optionally 'morning' or 'afternoon'."
        )
        return AgentResponse(conversation_id=msg.conversation_id, reply_text=reply)

    # Step 2: Ask date + time-of-day
    if state["last_question"] == "ASK_DATE":
        parts = text.split()
        date = parts[0]
        tod = None
        if len(parts) > 1:
            if "morn" in text.lower():
                tod = "morning"
            elif "after" in text.lower():
                tod = "afternoon"

        state["date"] = date
        state["preferred_time_of_day"] = tod

        req = AppointmentRequest(
            appointment_type=state["appointment_type"],
            date=date,
            preferred_time_of_day=tod,
            reason=state["reason"],
        )

        slots: List[str] = await get_available_slots(req)
        if not slots:
            reply = (
                f"Sorry, I couldn't find any available slots on {date}. "
                "Would you like to try a different day?"
            )
            return AgentResponse(conversation_id=msg.conversation_id, reply_text=reply)

        state["last_question"] = "ASK_SLOT"
        slot_str = ", ".join(slots)
        reply = f"Here are some available times on {date}: {slot_str}\nWhich time works best for you? (e.g. 09:00)"
        return AgentResponse(
            conversation_id=msg.conversation_id,
            reply_text=reply,
            suggested_slots=slots,
        )

    # Step 3: user picks slot
    if state["last_question"] == "ASK_SLOT":
        chosen = text
        state["selected_slot"] = chosen
        state["last_question"] = "ASK_PATIENT_DETAILS"
        reply = (
            f"Great, I'll hold {state['date']} at {chosen}. "
            "Please share your full name, email, and phone number "
            "in this format: Name, email, phone."
        )
        return AgentResponse(conversation_id=msg.conversation_id, reply_text=reply)

    # Step 4: patient details → call booking tool
    if state["last_question"] == "ASK_PATIENT_DETAILS":
        try:
            name, email, phone = [p.strip() for p in text.split(",")]
        except ValueError:
            return AgentResponse(
                conversation_id=msg.conversation_id,
                reply_text=(
                    "I couldn't read that. Please send as: Name, email, phone "
                    "(for example: John Doe, john@example.com, +1-555-123-4567)"
                ),
            )

        patient = Patient(name=name, email=email, phone=phone)
        booking_req = BookingRequest(
            appointment_type=state["appointment_type"],
            date=state["date"],
            start_time=state["selected_slot"],
            patient=patient,
            reason=state.get("reason"),
        )

        try:
            booking_resp = await book_appointment(booking_req)
        except Exception as e:
            reply = (
                "I'm sorry, I couldn't complete the booking due to a system issue. "
                "Please call the clinic to finalize your appointment."
            )
            return AgentResponse(
                conversation_id=msg.conversation_id,
                reply_text=reply,
                booked=False,
            )

        reply = (
            f"You're all set! Your {booking_resp.appointment_type} appointment is "
            f"confirmed for {booking_resp.date} at {booking_resp.start_time}.\n"
            f"Confirmation code: {booking_resp.confirmation_code}.\n"
            "You'll also receive a confirmation email shortly."
        )
        state["last_question"] = None  # flow finished
        return AgentResponse(
            conversation_id=msg.conversation_id,
            reply_text=reply,
            booked=True,
            booking_info=booking_resp,
        )

    # fallback in schedule flow
    return AgentResponse(
        conversation_id=msg.conversation_id,
        reply_text="Sorry, I lost track a bit. Do you want to book an appointment or ask a question about the clinic?",
    )
