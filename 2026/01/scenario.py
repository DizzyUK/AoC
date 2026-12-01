from collections import Counter

filename = "input.txt"

with open(filename) as file:
    input = [line.rstrip() for line in file]
file.close()

# Part 1
counts = Counter(input)
top3 = counts.most_common(3)
total = int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])

print("Part 1: " + str(total))


# Part 2
bottom3 = counts.most_common()[:-4:-1]
lowtotal = int(bottom3[0][0]) * int(bottom3[1][0]) * int(bottom3[2][0])

print("Part 2: " + str(lowtotal))
