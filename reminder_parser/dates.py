"""Work out which day a reminder is for."""

import re
from datetime import datetime, timedelta

WEEKDAYS = (
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
)

DAY_PATTERN = re.compile(
    rf"\b(?:on\s+)?(today|tomorrow|{'|'.join(WEEKDAYS)})\b", re.IGNORECASE
)
OFFSET_PATTERN = re.compile(r"\bin\s+(\d+)\s+(minute|hour|day)s?\b", re.IGNORECASE)


def apply_offset(match: re.Match[str], now: datetime) -> datetime:
    """Move forward from now by an amount such as "in 20 minutes"."""
    amount, unit = int(match.group(1)), match.group(2).lower()
    return now + timedelta(**{f"{unit}s": amount})


def resolve_day(word: str, now: datetime) -> datetime:
    """Return a datetime on the day that the word refers to."""
    word = word.lower()
    if word == "today":
        return now
    if word == "tomorrow":
        return now.replace(day=now.day + 1)
    days_ahead = (WEEKDAYS.index(word) - now.weekday()) % 7
    return now + timedelta(days=days_ahead or 7)
