import sys

BANNER_FILE = "banner.txt"
PLACEHOLDER = "{{TEAM_NAME}}"

name = input("Enter your Team / Name: ").strip()

if not name:
    print("❌ Name cannot be empty!")
    sys.exit(1)

with open(BANNER_FILE, "r") as f:
    data = f.read()

if PLACEHOLDER not in data:
    print("❌ Placeholder not found!")
    sys.exit(1)

data = data.replace(PLACEHOLDER, name.upper())

with open(BANNER_FILE, "w") as f:
    f.write(data)

print("✅ Banner name updated successfully!")
