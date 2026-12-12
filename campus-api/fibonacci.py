class Fibonacci:
    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a >= self.limit:
            raise StopIteration

        current = self.a

        self.a = self.b
        self.b = current + self.b

        return current


fib = Fibonacci(20)

for num in fib:
    print(num)


import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution time:", end - start, "seconds")

        return result

    return wrapper


@timer
def calculate():
    total = 0
    for i in range(1000000):
        total += i
    return total


print(calculate())
