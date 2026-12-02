from functools import reduce

numbers = [1, 2, 3, 4, 5]
print("Map:", list(map(lambda x: x * 2, numbers)))

print("Filter:", list(filter(lambda x: x % 2 == 0, numbers)))

print("Reduce:", reduce(lambda x, y: x + y, numbers))