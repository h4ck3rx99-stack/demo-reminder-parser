"""Read clock times such as "9am", "6:30pm" and "18:45"."""

import re
from datetime import time


class ReminderError(ValueError):
    """Raised when a reminder cannot be understood."""


TIME_PATTERN = re.compile(
    r"\b(?:at\s+)?(?:(\d{1,2})(?::(\d{2}))?\s*(am|pm)|(\d{1,2}):(\d{2}))\b",
    re.IGNORECASE,
)


def time_from_match(match: re.Match[str]) -> time:
    """Convert a TIME_PATTERN match into a time of day."""
    hour12, minute12, half, hour24, minute24 = match.groups()
    if half is None:
        hour, minute = int(hour24), int(minute24)
    else:
        hour, minute = int(hour12), int(minute12 or 0)
        if not 1 <= hour <= 12:
            raise ReminderError(f"not a valid time: {match.group(0).strip()!r}")
        hour = hour % 12 + (12 if half.lower() == "pm" else 0)
    try:
        return time(hour, minute)
    except ValueError:
        raise ReminderError(f"not a valid time: {match.group(0).strip()!r}") from None
