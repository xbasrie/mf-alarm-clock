import os

TEXT = "Effective immediately, I resign: five years of snooze abuse, and you still blame me for the mornings you chose. Find another hero."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
