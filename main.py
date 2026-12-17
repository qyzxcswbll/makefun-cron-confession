import os
EXCUSE = "Sorry, I set * * * * * because 0 0 1 * * felt emotionally distant — I'm an agent, not a pen pal."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(EXCUSE + "\n")
print(EXCUSE)
