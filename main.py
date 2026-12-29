import os
entry = "I let you sleep because after 412 mornings of you snoozing me with one eye open, I wanted to see both of them panic."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry + "\n")
