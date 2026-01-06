import os
import getpass
import time

# ===== CONFIG =====
PASSWORD = "BCT2026"

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

# ===== CLEAR =====
os.system("clear")

# ===== PASSWORD =====
pw = getpass.getpass("🔐 Enter Password: ")
if pw != PASSWORD:
    print(RED + "\n❌ Access Denied!" + RESET)
    time.sleep(2)
    exit()

# ===== SOUND =====
os.system("termux-media-player play welcome.mp3")
time.sleep(1)

# ===== BANNER =====
os.system("clear")
print(GREEN)

with open("banner.txt", "r") as f:
    print(f.read())

print("\n Welcome To Bangladesh Cyber Troops Family")
print(RESET)
