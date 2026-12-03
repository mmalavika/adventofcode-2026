from itertools import combinations

def partOne(inp):
    grid = makeGrid(inp)
    count = 0
    height = len(grid)
    width = len(grid[0])
    
    for row in range(height):
        for col in range(width):
            if grid[row][col] == '.': continue
            for nxt in range(row+1, height):
                diff = nxt-row
                if grid[nxt][col] == '#' and col+diff < width and grid[row][col+diff] == '#' and grid[nxt][col+diff] == '#':
                    count += 1
    return count

def partTwo(inp):
    grid = makeGrid(inp)
    count = 0
    height = len(grid)
    width = len(grid[0])
    checked = set()
    
    for row1 in range(height):
        for col1 in range(width):
            if grid[row1][col1] == '.': continue
            for row2 in range(row1+1, height):
                for col2 in range(width):
                    if grid[row2][col2] == '.': continue
                    rowDiff = row1-row2
                    colDiff = col1-col2
                    rise1 = row2+colDiff
                    run1 = col2-rowDiff
                    rise2 = row1+colDiff
                    run2 = col1-rowDiff
                    
                    if rise1 >= 0 and rise1 < height and \
                    run1 >= 0 and run1 < width and \
                    rise2 >= 0 and rise2 < height and \
                    run2 >= 0 and run2 < width and \
                    grid[rise1][run1] == '#' and grid[rise2][run2] == '#':
                        points = tuple(sorted([(row1,col1), (row2,col2), (rise1,run1), (rise2,run2)]))
                        if points not in checked:
                            checked.add(points)
                            count += 1    
    return count

def makeGrid(inp):
    grid = [[] for _ in range(len(inp))]
    for row, ln in enumerate(inp):
        grid[row] = [x for x in ln.strip()]
    return grid

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input))
print("Part Two:", partTwo(file_input))