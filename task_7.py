def digit_root(num):
    if (int(num) == num and num > 0) and num <= (10**7):
        numbers = str(num)
        total = 0
        for n in numbers:
            total += int(n)
        if total <= 9:
            return total
        else:
            return digit_root(total)
