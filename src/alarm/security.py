# src/alarm/security.py

import time

def require_password(secret: str):

    while True:
        pw = input("Enter password to stop alarm: ")
        if pw == secret:
            return


def delayed_shutdown(delay_seconds: int):

    print(f"Alarm will stop in {delay_seconds} seconds...")
    time.sleep(delay_seconds)