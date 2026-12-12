# Generator practice
evens = (n for n in [2, 4, 6, 8])

print(next(evens))
print(next(evens))
print(sum(evens))

# List vs Generator
numbers = iter([10, 20])

print(next(numbers, 0))
print(next(numbers, 0))
print(next(numbers, 0))

