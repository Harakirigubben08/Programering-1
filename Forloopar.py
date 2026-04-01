import random

for i in range(10):
    rad = ''
    for i in range(10):
        rad += random.choice(['*', '-'])
    print(rad)
