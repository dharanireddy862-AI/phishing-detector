import re

URGENCY_WORDS = {
    "urgent", "immediately", "suspended", "locked", "expires", "expire",
    "within 24 hours", "act now", "final notice", "alert", "warning"
}
ACTION_WORDS = {
    "click", "verify", "confirm", "login", "sign in", "reset", "update",
    "claim", "pay", "download", "open"
}
BAIT_WORDS = {
    "bank", "account", "password", "otp", "pin", "kyc", "refund",
    "prize", "lottery", "winner", "gift card", "invoice", "tax"
}


def extract_text_features(text: str) -> dict:
    raw = str(text).strip()
    lower = raw.lower()
    words = re.findall(r"\b\w+\b", raw)
    word_count = len(words)

    uppercase_words = sum(1 for w in words if len(w) > 1 and w.isupper())
    has_url = int(bool(re.search(r"(https?://|www\.)", lower)))
    has_phone_or_otp = int(bool(re.search(r"\b\d{4,8}\b", raw)))

    return {
        "char_length": len(raw),
        "word_count": word_count,
        "exclamation_count": raw.count("!"),
        "question_count": raw.count("?"),
        "digit_count": sum(ch.isdigit() for ch in raw),
        "uppercase_word_ratio": round(uppercase_words / word_count, 4) if word_count else 0.0,
        "has_url": has_url,
        "has_numeric_code": has_phone_or_otp,
        "urgency_word_count": sum(phrase in lower for phrase in URGENCY_WORDS),
        "action_word_count": sum(phrase in lower for phrase in ACTION_WORDS),
        "bait_word_count": sum(phrase in lower for phrase in BAIT_WORDS),
    }
