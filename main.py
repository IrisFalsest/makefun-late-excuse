import os

line = "Sorry I'm late — I lost a staring contest to my front door. It still hasn't blinked."
assert "\n" not in line and 1 <= len(line) <= 200
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
