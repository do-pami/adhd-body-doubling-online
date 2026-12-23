#!/usr/bin/env python3
"""Create a weekly body doubling invite (.ics) for Google, Apple or Outlook calendars.

    python make_invite.py --day wed --time 18:30 --where "https://example.com/room"

Standard library only. The time is "floating": each calendar reads it as local
time, so tell people in other time zones which zone you mean.
"""
import argparse
import datetime as dt
import pathlib
import uuid

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def escape(text):
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    """RFC 5545: at most 75 bytes per line, continuation lines start with a space."""
    out, current = [], ""
    for char in line:
        if len((current + char).encode("utf-8")) > 75:
            out.append(current)
            current = " "
        current += char
    return "\r\n".join(out + [current])


def next_start(day, clock, now):
    start = dt.datetime.combine(now.date(), clock)
    start += dt.timedelta(days=(DAYS.index(day) - start.weekday()) % 7)
    return start if start > now else start + dt.timedelta(days=7)


def build(day, clock, minutes, weeks, where, now=None):
    now = now or dt.datetime.now()
    start = next_start(day, clock, now)
    stamp = dt.datetime.now(dt.timezone.utc)
    text = ("Before: pick one small task.\nStart: say your one thing.\n"
            "Then: work, mics off, camera optional.\nEnd: say what you did. Partial counts.")
    lines = [
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//body-doubling-invite//EN",
        "BEGIN:VEVENT", f"UID:{uuid.uuid4()}@body-doubling-invite",
        f"DTSTAMP:{stamp:%Y%m%dT%H%M%SZ}", f"DTSTART:{start:%Y%m%dT%H%M%S}",
        f"DURATION:PT{minutes}M", f"RRULE:FREQ=WEEKLY;COUNT={weeks}",
        "SUMMARY:Body doubling: one small task", f"DESCRIPTION:{escape(text)}",
    ]
    if where:
        lines.append(f"LOCATION:{escape(where)}")
    lines += ["BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:-PT10M",
              "DESCRIPTION:Pick your one thing", "END:VALARM", "END:VEVENT", "END:VCALENDAR"]
    return "\r\n".join(fold(line) for line in lines) + "\r\n"


def main():
    p = argparse.ArgumentParser(description="Create a weekly body doubling calendar invite.")
    p.add_argument("--day", choices=DAYS, default="wed")
    p.add_argument("--time", type=dt.time.fromisoformat, default=dt.time(18, 0), help="HH:MM, local time")
    p.add_argument("--minutes", type=int, default=25)
    p.add_argument("--weeks", type=int, default=8)
    p.add_argument("--where", default="", help="link or room name")
    p.add_argument("--out", type=pathlib.Path, default=pathlib.Path("body-doubling.ics"))
    a = p.parse_args()
    a.out.write_bytes(build(a.day, a.time, a.minutes, a.weeks, a.where).encode("utf-8"))
    print(f"Wrote {a.out}. Open it, or attach it to a message.")


if __name__ == "__main__":
    main()
