from collections import Counter
from math import prod
from shared import txt_file_to_list
################
#### SHARED ####
################

lines = txt_file_to_list(1)
counts = Counter(lines)

################
#### PART 1 ####
################

most_tuples = counts.most_common(3)
ret = prod([int(x) for (x, y) in most_tuples])
print("most common:", ret)

################
#### PART 2 ####
################

least_tuples = counts.most_common(len(counts))[-3:]
ret2 = prod([int(x) for (x, y) in least_tuples])
print("least common:", ret2)

