# filename = "example.txt"
filename = "input.txt"

robopath = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

with open(filename) as file:
    input = [line.rstrip() for line in file]

def find_distance(path, destination, startloc):
    endloc = path.find(destination, startloc + 1)
    if endloc != -1:
        return endloc - startloc, endloc
    endloc = path.find(destination, 0, startloc + 1)
    if endloc != -1:
        return len(path) - startloc + endloc, endloc
    raise ValueError(destination + " not in path")

# Part 1
tripdist = 0
startchar = "r"

location = robopath.find(startchar)

for line in input:
    for destination in line:
        distance, location = find_distance(robopath, destination, location)
        tripdist += distance    

print("Part 1: " + str(tripdist))

# Part 2
# longtripdist = 0
# startchar = "r"

# location = robopath.find(startchar)
# sorted = sorted(input)

            
