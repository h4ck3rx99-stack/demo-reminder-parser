"""Split a reminder into the task and the time it is due."""

import re
from dataclasses import dataclass
from datetime import datetime, time

from .dates import DAY_PATTERN, OFFSET_PATTERN, apply_offset, resolve_day
from .times import TIME_PATTERN, ReminderError, time_from_match

DEFAULT_TIME = time(9, 0)


@dataclass(frozen=True)
class Reminder:
    """Something to do and when to do it."""

    task: str
    due: datetime


def _cut(text: str, match: re.Match[str]) -> str:
    return f"{text[:match.start()]} {text[match.end():]}"


def _clean_task(text: str) -> str:
    task = " ".join(text.split()).strip(" ,.")
    task = re.sub(r"^remind me to\s+", "", task, flags=re.IGNORECASE)
    if not task:
        raise ReminderError("the reminder does not say what to do")
    return task


def parse_reminder(text: str, now: datetime) -> Reminder:
    """Read a reminder such as "call mum tomorrow at 9am"."""
    offset = OFFSET_PATTERN.search(text)
    if offset:
        return Reminder(_clean_task(_cut(text, offset)), apply_offset(offset, now))

    day = DAY_PATTERN.search(text)
    rest = _cut(text, day) if day else text
    clock = TIME_PATTERN.search(rest)
    if day is None and clock is None:
        raise ReminderError("the reminder does not say when")

    due_time = DEFAULT_TIME
    if clock:
        due_time = time_from_match(clock)
        rest = _cut(rest, clock)
    due_day = resolve_day(day.group(1) if day else "today", now)
    due = due_day.replace(
        hour=due_time.hour, minute=due_time.minute, second=0, microsecond=0
    )
    if due <= now:
        raise ReminderError("that time has already passed")
    return Reminder(_clean_task(rest), due)
