from datetime import datetime

import pytest

from reminder_parser import ReminderError, parse_reminder

# A Wednesday evening.
NOW = datetime(2025, 3, 12, 18, 0)


def test_tomorrow_with_a_time():
    reminder = parse_reminder("call mum tomorrow at 9am", NOW)
    assert reminder.task == "call mum"
    assert reminder.due == datetime(2025, 3, 13, 9, 0)


def test_today_with_minutes():
    reminder = parse_reminder("Remind me to water the plants today at 6:30pm", NOW)
    assert reminder.task == "water the plants"
    assert reminder.due == datetime(2025, 3, 12, 18, 30)


def test_weekday_without_a_time_uses_nine_in_the_morning():
    reminder = parse_reminder("pay rent on friday", NOW)
    assert reminder.task == "pay rent"
    assert reminder.due == datetime(2025, 3, 14, 9, 0)


def test_same_weekday_means_next_week():
    reminder = parse_reminder("team lunch wednesday at 13:00", NOW)
    assert reminder.due == datetime(2025, 3, 19, 13, 0)


def test_offset_from_now():
    reminder = parse_reminder("check the oven in 20 minutes", NOW)
    assert reminder.task == "check the oven"
    assert reminder.due == datetime(2025, 3, 12, 18, 20)


@pytest.mark.parametrize("text", ["buy milk", "stretch today at 8am", "nap today at 13pm"])
def test_unclear_or_past_reminders_are_rejected(text):
    with pytest.raises(ReminderError):
        parse_reminder(text, NOW)
