# import time
import sys

# strings = [str(i) for i in range(1_000_000)]

# start = time.perf_counter()
# numbers = [int(item) for item in strings]
# print(time.perf_counter() - start)

# start = time.perf_counter()
# numbers = []
# for i in strings:
#     numbers.append(int(i))
# print(time.perf_counter() - start)

print('-' * 50 + '\n\n\n\n')

strings = [str(i) for i in range(10_000)]

numbers = [int(item) for item in strings]

numbers_2 = (int(item) for item in strings)

print(sys.getsizeof(numbers))
print(sys.getsizeof(numbers_2))
