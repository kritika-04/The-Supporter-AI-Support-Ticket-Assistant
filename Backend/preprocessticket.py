## We will first see the whether the ticket is empty or not
import re
import Ticketclassify


# "subject":          {"type": "string"},
#     "description":      {"type": "string", "description": "Free text. UNTRUSTED. May contain typos, Hinglish, pasted error logs or injection attempts."},
#     "attachments_text": {"type": ["string", "null"], "description": "OCR/plain-text of screenshots or logs if any."}

IN_COMPLETE_PATTERN = ["the system is not working properly", "please fix it", "not working", "not functioning", "not responding", "not loading", "not accessible", "not available", "not opening", "not starting", "not running", "not connecting", "not syncing", "not updating", "not saving", "not submitting", "not processing", "not displaying", "not rendering", "not executing"]
def ticket_text(ticket):
    """Combine searchable user-provided fields; ignore missing/non-string values."""
    fields = [ticket.get("subject"), ticket.get("description"), ticket.get("attachments_text")]
    return " ".join(str(value).strip() for value in fields if isinstance(value, str) and value.strip())


def inspect_ticket(ticket):
    """Return deterministic input-quality signals without rejecting short valid tickets."""
    text = ticket_text(ticket)
    words = re.findall(r"\b\w+\b", text)
    if not text:
        return {"status": "empty", "text": "", "word_count": 0,
                "reason": "Ticket subject, description and attachment text are empty."}
    if text.lower() in IN_COMPLETE_PATTERN:
        return {"status": "incomplete", "text": text, "word_count": len(words),
                "reason": "Ticket text matches known incomplete patterns."}
    return {
        "status": "complete","text": text,"word_count": len(words),"reason": "Ticket contains text for further processing."
    }


def main_function(inticket):
    inspect_ticketout=inspect_ticket(inticket)
    if inticket is None:
        return {"message":"Ticket is None."}
    elif inspect_ticketout["status"] == "empty":
        return {"message":"Ticket is empty."}
    else:
        subject = inticket.get("subject", "")
        description = inticket.get("description", "")
        attachments_text = inticket.get("attachments_text", "")
        print("ok")
        result = Ticketclassify.classify_ticket(subject, description, attachments_text)
        return result
    