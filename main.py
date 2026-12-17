import os
line = "Confession: '* * * * *' is my love language—monthly felt distant, so I checked in every minute, 43,199 extra times."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
print(line.strip())
