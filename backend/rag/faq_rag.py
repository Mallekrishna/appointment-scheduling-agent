# backend/rag/faq_rag.py
import json
from pathlib import Path
from .vector_store import InMemoryVectorStore

_FAQ_STORE: InMemoryVectorStore | None = None


def _load_faq_store() -> InMemoryVectorStore:
    global _FAQ_STORE
    if _FAQ_STORE is not None:
        return _FAQ_STORE

    store = InMemoryVectorStore()
    data_path = Path(__file__).resolve().parents[1] / "data" / "clinic_info.json"
    if data_path.exists():
        data = json.loads(data_path.read_text(encoding="utf-8"))
        # assume data is dict of sections
        for key, value in data.items():
            text = f"{key}: {value}"
            store.add_document(text)
    else:
        # fallback dummy knowledge
        store.add_document(
            "Hours: The clinic is open from 9 AM to 5 PM, Monday to Friday."
        )
        store.add_document(
            "Insurance: We accept most major insurance plans including Aetna, BlueCross, and UnitedHealthcare."
        )

    _FAQ_STORE = store
    return store


def answer_faq(question: str) -> str:
    store = _load_faq_store()
    docs = store.similarity_search(question, k=3)
    context = "\n".join(docs)

    return f"Based on our clinic info:\n{context}\n\n(If you need, I can help you book or manage an appointment.)"
