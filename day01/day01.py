def partOne(inp):
    commonMap = mapCount(inp)
    mostCommon = {}
    
    for i in range(3):
        mostCommon[i] = max(commonMap, key=commonMap.get)
        del(commonMap[mostCommon[i]])
    
    return mostCommon[0] * mostCommon[1] * mostCommon[2]

def partTwo(inp):
    commonMap = mapCount(inp)
    leastCommon = {}
    
    for i in range(3):
        leastCommon[i] = min(commonMap, key=commonMap.get)
        del(commonMap[leastCommon[i]])
    
    return leastCommon[0] * leastCommon[1] * leastCommon[2]

def mapCount(inp):
    commonMap = {}
    for i in inp:
        x = int(i)
        if x in commonMap:
            commonMap[x] += 1
        else:
            commonMap[x] = 1
    return commonMap

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One:", partOne(file_input))
print("Part Two:", partTwo(file_input))