# demo-reminder-parser

This is a demo repo for [Red to Green](https://github.com/h4ck3rx99-stack/red-to-green), and it has a planted bug.

It is a small Python package that reads a short reminder such as "call mum tomorrow at 9am" and works out what to do and when it is due. You pass in the current time yourself, so results are repeatable.

```python
from datetime import datetime
from reminder_parser import parse_reminder

reminder = parse_reminder("call mum tomorrow at 9am", now=datetime(2025, 3, 12, 18, 0))
print(reminder.task)  # call mum
print(reminder.due)   # 2025-03-13 09:00:00
```

It understands "today", "tomorrow", weekday names, "in 20 minutes", "in 2 hours", "in 3 days", and times such as "9am", "6:30pm" and "18:45". If you give a day without a time, it uses 9am.

## What is wrong

Reminders for "tomorrow" crash when today is the last day of the month.

## Suggested wish

> A reminder like "call mum tomorrow at 9am" should work on the last day of the month instead of crashing.

## Run the tests

```
pip install -e ".[test]"
python -m pytest
```
