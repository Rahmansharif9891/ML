import random

heads = 0

for i in range(10000):
    if random.choice([0, 1]) == 1:
        heads += 1

print(heads / 10000)