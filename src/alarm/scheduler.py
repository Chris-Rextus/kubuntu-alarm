# src/alarm/scheduler.py

import subprocess
import time


WAKEALARM_PATH = "/sys/class/rtc/rtc0/wakealarm"

def write_wakealarm(value: str):
    subprocess.run(
        ["sudo", "tee", WAKEALARM_PATH],
        input=value.encode(),
        check=True
    )



def suspend_with_timer(seconds: int):

    wake_time = int(time.time()) + seconds

    # Clear old alarm
    write_wakealarm("0")

    # Set new alarm
    write_wakealarm(str(wake_time))

    # Suspend system
    subprocess.run(
        ["sudo", "systemctl", "suspend"],
        check=True
    )