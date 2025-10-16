#!/usr/bin/env python3
"""
Author: Jhansham Latchman
Date: October 14, 2025
Description: Simple Python script that prints name, date, and a university message.
"""

from datetime import datetime
try:
    from zoneinfo import ZoneInfo  # Python 3.9+
except ImportError:
    ZoneInfo = None

NAME = "Jhansham Latchman"
MESSAGE = "Arka Jain University"

def today_in_guyana():
    """Return today's date in Guyana timezone."""
    if ZoneInfo:
        return datetime.now(ZoneInfo("America/Guyana"))
    return datetime.now()

def main():
    today = today_in_guyana().strftime("%A, %B %d, %Y")
    print("========================================")
    print(f"👋 Hello, {NAME}!")
    print(f"📅 Date: {today}")
    print(f"🎓 Message: {MESSAGE}")
    print("========================================")

if __name__ == "__main__":
    main()
