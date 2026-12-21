import os

line = "My 3-year-old answered the 6:47 alarm, told my boss I was dead till lunch, and hung up — call him."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
