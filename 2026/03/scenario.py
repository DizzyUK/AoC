# filename = "example.txt"
filename = "input.txt"

with open(filename) as file:
    input = [line.rstrip() for line in file]

# Part 1
squares = 0
corners = []

for y, line in enumerate(input):
    for x, char in enumerate(line):
        if char == "#":
            corner = (x,y)
            corners.append(corner)

for corner in corners:
    first_x, first_y = corner
    row_corners = [(x, y) for x, y in corners if y == first_y and x > first_x]
    if row_corners:
        for second in row_corners:
            second_x, second_y = second
            side_length = second_x - first_x
            potential_third = first_x, (first_y + side_length)
            potential_forth = second_x, (first_y + side_length)
            if potential_third in corners and potential_forth in corners:
                squares += 1 


print("Part 1: " + str(squares))

# Part 2
squares = 0
corners = []

for y, line in enumerate(input):
    for x, char in enumerate(line):
        if char == "#":
            corner = (x,y)
            corners.append(corner)

for corner in corners:
    first_x, first_y = corner
    for second in corners:
        if second == corner:
            continue
        second_x, second_y = second
        vector_x = (second_x - first_x)
        vector_y = (second_y - first_y)
        rotated_x = -vector_y
        rotated_y = vector_x
        potential_third = (first_x + rotated_x), (first_y + rotated_y)
        potential_forth = (second_x + rotated_x), (second_y + rotated_y)
        if potential_third in corners and potential_forth in corners:
            squares += 1 

# Oh god this is dirty, it counts every square from every corner as an origin, I'll need to fix this but for now, divide by 4
print("Part 2: " + str(int(squares / 4)))
