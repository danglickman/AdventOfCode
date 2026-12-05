import operator
from collections import Counter
from functools import reduce

data=open("input01", "r").read().strip().splitlines()

counts = Counter(data)
print("Part 1:", reduce(operator.mul,(int(key) for key, _ in counts.most_common(3)), 1))
print("Part 2:", reduce(operator.mul,(int(key) for key, _ in counts.most_common()[-3:]), 1))