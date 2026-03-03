# src/alarm/main.py

from alarm.scheduler import suspend_with_timer
from alarm.player import play_loop, stop, validate_audio_file
from alarm.security import require_password, delayed_shutdown
from alarm.config import Config
import sys


def preflight_checks():
    validate_audio_file(Config.MP3_PATH)


def confirmation_screen():

    print("==== Kubuntu Alarm ====")
    print(f"Alarm time: {Config.ALARM_MINUTES} minute(s)")
    print(f"Audio file: {Config.MP3_PATH}")
    print(f"Shutdown delay: {Config.SHUTDOWN_DELAY} seconds")
    print()
    choice = input("Start alarm? (y/n): ").lower()

    if choice != "y":
        print("Aborted.")
        sys.exit(0)


def run():
    
    preflight_checks()
    confirmation_screen()

    print("Suspending system with RTC timer...")
    suspend_with_timer(Config.ALARM_MINUTES * 60)

    print("System resumed. Playing alarm...")

    player = play_loop(Config.MP3_PATH)

    require_password(Config.ALARM_SECRET)
    delayed_shutdown(Config.SHUTDOWN_DELAY)

    stop(player)
    print("Alarm stopped.")