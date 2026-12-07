
import json
import re

# Category keywords for the basic routing strategy
KEYWORDS_V1 = {
    "Academic": [
        "exam", "results", "revaluation", "attendance",
        "marks", "syllabus", "assignment", "semester"
    ],
    "Technical": [
        "login", "portal", "wifi", "password", "error",
        "computer", "software", "internet"
    ],
    "Laboratory": [
        "laboratory", "lab", "microscope", "experiment",
        "equipment", "practical", "power supply"
    ],
    "Administrative": [
        "certificate", "fees", "identity card", "id card",
        "student records", "receipt", "date of birth"
    ]
}

# Improved keyword phrases for the enhanced routing strategy
KEYWORDS_V2 = {
    "Academic": [
        "examination results", "semester examination",
        "exam results", "semester exam", "exam",
        "revaluation", "attendance", "internal examination",
        "retest", "syllabus", "marks", "academic"
    ],
    "Technical": [
        "log in", "login", "student portal", "college portal",
        "wifi", "password reset", "submission page",
        "showing an error", "computer", "internet",
        "software", "restarting"
    ],
    "Laboratory": [
        "laboratory", "lab", "microscope", "experiment",
        "lab equipment", "practical session", "power supply",
        "computer laboratory", "chemistry lab", "physics lab",
        "electronics lab"
    ],
    "Administrative": [
        "bonafide certificate", "identity card", "id card",
        "college fees", "fee payment", "payment receipt",
        "student records", "date of birth", "administrative",
        "duplicate receipt"
    ]
}

# Responsible department for each category
DEPARTMENTS = {
    "Academic": "Academic Department",
    "Technical": "IT Support Department",
    "Laboratory": "Laboratory Department",
    "Administrative": "Administrative Office"
}


def clean_message(message):
    """Convert the message into a consistent format."""
    if not isinstance(message, str):
        return ""

    text = message.strip().lower()
    text = text.replace("wi-fi", "wifi")
    return re.sub(r"\s+", " ", text)


def classify_v1(message):
    """Basic keyword-based classification."""
    text = clean_message(message)

    if not text:
        return None

    scores = {}

    for category, keywords in KEYWORDS_V1.items():
        scores[category] = sum(
            1 for word in keywords
            if re.search(r"\b" + re.escape(word) + r"\b", text)
        )

    highest_score = max(scores.values())

    if highest_score == 0:
        return None

    winners = [
        category for category, score in scores.items()
        if score == highest_score
    ]

    # Avoid guessing when categories have equal scores
    if len(winners) != 1:
        return None

    return winners[0]


def classify_v2(message):
    """Improved classification using specific keyword phrases."""
    text = clean_message(message)

    if not text:
        return None

    scores = {}

    for category, phrases in KEYWORDS_V2.items():
        scores[category] = sum(
            1 for phrase in phrases
            if re.search(r"\b" + re.escape(phrase) + r"\b", text)
        )

    highest_score = max(scores.values())

    if highest_score == 0:
        return None

    winners = [
        category for category, score in scores.items()
        if score == highest_score
    ]

    # Do not guess if the result is ambiguous
    if len(winners) != 1:
        return None

    return winners[0]


def get_priority(message):
    """Assign priority based on urgency-related words."""
    text = clean_message(message)

    high_words = [
        "urgent", "emergency", "immediately",
        "critical", "danger", "unsafe"
    ]

    medium_words = [
        "not working", "unable", "cannot",
        "damaged", "incorrect", "error",
        "missing", "failed"
    ]

    if any(word in text for word in high_words):
        return "High"

    if any(word in text for word in medium_words):
        return "Medium"

    return "Low"


def route_message(message, version="V2"):
    """
    Classify a student message and generate structured JSON.
    Returns None for empty, unrelated, or ambiguous messages.
    """

    if not isinstance(message, str) or not message.strip():
        return None

    if version == "V1":
        category = classify_v1(message)
    elif version == "V2":
        category = classify_v2(message)
    else:
        raise ValueError("Version must be V1 or V2.")

    if category is None:
        return None

    priority = get_priority(message)

    result = {
        "category": category,
        "priority": priority,
        "summary": message.strip(),
        "department": DEPARTMENTS[category],
        "response": (
            f"Your request has been routed to the "
            f"{DEPARTMENTS[category]}. "
            "The department will review your request."
        )
    }

    return json.dumps(result, indent=4)
