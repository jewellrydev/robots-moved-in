import os

ENTRY = "The robots never stormed the house; my vacuum promoted itself to Supervisor, my kettle rates my mornings out of ten, and my fridge texts my mother whenever I buy cake at midnight."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
