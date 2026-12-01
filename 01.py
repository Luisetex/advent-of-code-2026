from functools import reduce

with open("inputs/01.txt") as f:
    numbers = [int(num) for num in f.read().splitlines()]

# A
count: dict[int, int] = {}
for number in numbers:
    count[number] = count.get(number, 0) + 1
counts = list(count.items())
counts.sort(key=lambda x: x[1], reverse=True)
print(reduce(lambda acc, x: acc * x[0], counts[:3], 1))

# B
print(reduce(lambda acc, x: acc * x[0], counts[-3:], 1))
