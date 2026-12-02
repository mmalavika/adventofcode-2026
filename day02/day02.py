import itertools

def partOne(inp):
    roygbv = "roygbv"*5000
    count = 0
    
    for c in inp:
        steps = roygbv.find(c)
        if steps == 0: steps = 6
        count += steps
        roygbv = roygbv[steps:]

    return count

def partTwo(inp):
    dist = "oygbvr"
    inpList = sorted(inp, key=dist.index, reverse=True)
    count = partOne("".join(inpList))
    return count

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input[0]))
print("Part Two:", partTwo(file_input[0]))