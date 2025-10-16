# Exercise 4
import random

array = [0] * 11

for x in range(100) :
    total = random.randint(1,6) + random.randint(1, 6)

    array[total - 2] += 1

print("\n---Dice roll results---")
for i, count in enumerate(array, start=2):
    print(f"Sum {i}: {count} times")
