import re

s = input()
k = input()

pattern = f"(?={re.escape(k)})"
matches = re.finditer(pattern, s)

found = False
for match in matches:
    start = match.start()
    end = start + len(k) - 1
    print(f"({start}, {end})")
    found = True

if not found:
    print("(-1, -1)")
