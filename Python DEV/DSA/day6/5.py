numbers = [10, 20, 10, 30, 20, 10]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print(frequency)


numbers = [10, 20, 30, 10, 40]

seen = set()

for num in numbers:
    if num in seen:
        print("Duplicate found:", num)
    else:
        seen.add(num)