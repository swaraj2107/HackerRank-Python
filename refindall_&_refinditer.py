import re

s = input()

vowels = r"[AEIOUaeiou]"
consonants = r"[QWRTYPSDFGHJKLZXCVBNMqwrtypsdfghjklzxcvbnm]"

pattern = f"(?<={consonants})({vowels}{{2,}})(?={consonants})"

matches = re.findall(pattern, s)

if matches:
    for match in matches:
        print(match)

else:
    print("-1")
