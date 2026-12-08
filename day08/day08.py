def partOne(inp):
    seed, start, length = inp
    seed = seed.split(":")[1].strip()
    start = int(start.split(":")[1].strip())
    length = int(length.split(":")[1].strip())
    inpt = seed
    
    for n in range(1, start + length):
        nxt = inpt[n-1:(2*n)-1]
        inpt += "".join(reversed(nxt))
        if len(inpt) >= start + length: break

    return inpt[start-1:(start+length)-1]

def partTwo(inp):
    return 0

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input))
print("Part Two:", partTwo(file_input))