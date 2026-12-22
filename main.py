import os

LINE = "Soft-scramble one egg low and slow into glossy ribbons, then crown it with crispy chili oil; silky, fiery, nutty crunch in every single bite."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
