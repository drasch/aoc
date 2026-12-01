from collections import Counter


c = None
with open("input") as f:
    c = Counter(int(line) for line in f.readlines())

common = c.most_common(3)

print(common[0][0] * common[1][0] * common[2][0])

common = c.most_common()[: -3 - 1 : -1]  # n least common elements

print(common[0][0] * common[1][0] * common[2][0])
