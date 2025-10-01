import time
import pyfiglet
import os

lyrics = [
    "Ku merasakan apa yang kau rasakan",
    "Tanpa ragu ku bilang kamu",
    "Yang paling paham aku",
    "Dua jadi satu, belah hati aku",
    "Aku mau maju tapi tinggal tunggu waktu",
]

beat_interval = 3.2
FONT = "slant"

for line in lyrics:
    os.system("cls" if os.name == "nt" else "clear")
    ascii_art = pyfiglet.figlet_format(line, font=FONT, width=120)
    print(ascii_art)
    time.sleep(beat_interval)
