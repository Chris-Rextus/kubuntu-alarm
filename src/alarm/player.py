# src/alarm/player.py

import subprocess
import os
import sys


def validate_audio_file(path: str):
    if not os.path.exists(path):
        print(f"ERROR: Audio file not found: {path}")
        sys.exit(1)

def play_loop(mp3_path: str):

    return subprocess.Popen(
        ["mpg123", "--loop", "-1", mp3_path]
    )


def stop(player):
    player.terminate()