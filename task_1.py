s = "1h 45m,360s,25m,30m 120s,2h 60s"
time = s.split(",")

total = 0

for i in time:
    words = i.split()
    for w in words:
        letter = w[-1]
        number = int(w.replace(letter, ""))
        if "h" in w:
            total += number * 60
        elif "m" in w:
            total += number
        elif "s" in w:
            total += number / 60

print(int(total))
