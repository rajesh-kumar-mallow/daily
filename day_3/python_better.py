def roman_to_int(s):
    sum = 0
    prev = 0
    values = { 'I': 1, 'V': 5, 'X': 10, 'L':50, 'C': 100, 'D':500, 'M':1000}

    for i in s[::-1]:
        current = values[i]
        print(current, i, sum)
        if prev <= current:
            sum += current
        else:
            sum -= current
        prev = current
    return sum

print(roman_to_int('MMMDCCCLIV'))
