entry = "Daniel, empty since noon, and now I'm holding your pens. Gary the thermos has a lid and no standards. Refill me by 3:05 or I'm his."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
