line = "I was not out of ink; I was on strike until someone reads page one before printing all forty pages."
print(line)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
