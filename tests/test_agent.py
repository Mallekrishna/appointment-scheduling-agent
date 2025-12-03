"""# tests/test_agent.py
import pytest
from backend.models.schemas import ChatMessage
from backend.agent.scheduling_agent import handle_message


@pytest.mark.asyncio
async def test_simple_booking_flow():
    conv = "test-conv-1"

    # 1. user initial message
    r1 = await handle_message(ChatMessage(conversation_id=conv, user_message="I want to book an appointment"))
    assert "reason" in r1.reply_text.lower()

    # 2. reason
    r2 = await handle_message(ChatMessage(conversation_id=conv, user_message="I have a headache"))
    assert "when would you like" in r2.reply_text.lower()

    # 3. date
    r3 = await handle_message(ChatMessage(conversation_id=conv, user_message="2025-12-05 morning"))
    assert r3.suggested_slots is not None

    # 4. choose slot
    slot = r3.suggested_slots[0]
    r4 = await handle_message(ChatMessage(conversation_id=conv, user_message=slot))
    assert "full name" in r4.reply_text.lower()

    # 5. patient details (mock booking succeeds)
    r5 = await handle_message(
        ChatMessage(
            conversation_id=conv,
            user_message="John Doe, john@example.com, +1-555-123-4567",
        )
    )
    assert r5.booked is True
    assert r5.booking_info is not None
"""

import pytest
from backend.models.schemas import ChatMessage
from backend.agent.scheduling_agent import handle_message

@pytest.mark.asyncio
async def test_simple_booking_flow():
    conv = "test-conv-1"

    r1 = await handle_message(ChatMessage(conversation_id=conv, user_message="I want to book an appointment"))
    assert "reason" in r1.reply_text.lower()

    r2 = await handle_message(ChatMessage(conversation_id=conv, user_message="I have a headache"))
    assert "when would you like" in r2.reply_text.lower()

    r3 = await handle_message(ChatMessage(conversation_id=conv, user_message="2025-12-05 morning"))
    assert r3.suggested_slots is not None and len(r3.suggested_slots) > 0

    slot = r3.suggested_slots[0]
    r4 = await handle_message(ChatMessage(conversation_id=conv, user_message=slot))
    assert "full name" in r4.reply_text.lower()

    r5 = await handle_message(
        ChatMessage(
            conversation_id=conv,
            user_message="John Doe, john@example.com, +1-555-123-4567",
        )
    )
    assert r5.booked is True
    assert r5.booking_info is not None

@pytest.mark.asyncio
async def test_faq_flow():
    conv = "faq-conv-1"
    r1 = await handle_message(ChatMessage(conversation_id=conv, user_message="What are your hours?"))
    assert "hours" in r1.reply_text.lower()
