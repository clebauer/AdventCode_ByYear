from collections import Counter
from math import prod

################
#### PART 1 ####
################
with open("../inputs/1.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()

counts = Counter(lines)

most_tuples = counts.most_common(3)
ret = prod([int(x) for (x, y) in most_tuples])
print("most common:", ret)

################
#### PART 2 ####
################
# ret2 = prod([int(x) for (x, y) in counts.least_common(3)])

least_tuples = counts.most_common(len(counts))[-3:]
ret2 = prod([int(x) for (x, y) in least_tuples])
print("least common", ret2)