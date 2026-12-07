from collections import deque

def partOne(inp):
    queue = deque([ln.strip() for ln in inp])
    coords = {}
    
    while queue:
        if "SHOVEL" in coords: break
        
        line = queue.popleft().strip()
        if "is at" in line:
            parts = line.split("is at")
            lhs = parts[0].strip()
            rhs = parts[1].strip().split(",")
            coords[lhs] = (float(rhs[0].strip()), float(rhs[1].strip()))
        elif "is between" in line:
            parts = line.split("is between")
            lhs = parts[0].strip()
            rhs = parts[1].strip().split("and")
            if rhs[0].strip() in coords and rhs[1].strip() in coords:
                rhsCoords1 = coords[rhs[0].strip()]
                rhsCoords2 = coords[rhs[1].strip()]
                coords[lhs] = ((rhsCoords1[0] + rhsCoords2[0]) / 2, (rhsCoords1[1] + rhsCoords2[1]) / 2)
            else:
                queue.append(line)
        elif "from" in line:
            parts = line.split("from")
            lhs = parts[0].strip().split("is")
            rhs = parts[1].strip()
            if rhs in coords:
                lhsCoords = lhs[1].split(",")
                coords[lhs[0].strip()] = (coords[rhs][0] + float(lhsCoords[0].strip()), coords[rhs][1] + float(lhsCoords[1].strip()))
            else:
                queue.append(line)
        else:
            queue.append(line)
            
    return coords["SHOVEL"]

def partTwo(inp):
    return 0

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input))
print("Part Two:", partTwo(file_input))