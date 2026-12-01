from collections import Counter

### PART 1 ###
# Find the three most common numbers from the input file and multiply them together
cnt = Counter()
for num in open("./input"):
    cnt[int(num)] += 1

most_commons = cnt.most_common(3)

result01 = 1
for i in most_commons:
    result01 *= i[0]

print(result01)

### PART 2 ###
# Find the three least common numbers from the input file and multiply them together
least_commons = cnt.most_common()[-3:]

result02 = 1
for i in least_commons:
    result02 *= i[0]

print(result02)