import pygame
import time
import re

pygame.mixer.init() # start 

pygame.mixer.music.load("janice.mp3") 

pygame.mixer.music.play()

start = time.time()

print("🎵 Playing Janice STFU...")

with open("janice.lrc", "r") as f:
    lines = f.readlines()


for line in lines:

    match = re.search(r"\[(\d+):(\d+\.\d+)\]", line)

    if match:

        minute = int(match.group(1))
        second = float(match.group(2))

        timestamp = minute * 60 + second

        # Jab tak song us timestamp tak nahi pahunchta
        while (time.time() - start) < timestamp:
            time.sleep(0.01)

    # Timestamp hata do
    lyric = re.sub(r"\[.*?\]", "", line)

    # Typing effect
    for ch in lyric:
        print(ch, end="", flush=True)
        time.sleep(0.02)

    print()

while pygame.mixer.music.get_busy():
    time.sleep(0.05)
    