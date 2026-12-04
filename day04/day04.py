from itertools import product

def partOne(inp):
    total = 0
    for s in inp:
        i = s.strip()
        if "?" not in i:
            total += shortestRepeat(i)
            continue
        
        cleaned = i.replace("?","")
        if cleaned == "" or len(cleaned) == 1 or len(set(cleaned)) == 1:
            total += 1
        else:
            choices = [list(cleaned) if c == "?" else [c] for c in i]
            combos = ["".join(combo) for combo in product(*choices)]
            shortest = len(combos[0])
            for combo in combos:
                length = shortestRepeat(combo)
                if length < shortest:
                    shortest = length
            total += shortest         
    return total

def shortestRepeat(s):
    n = len(s)
    for length in range(1, n):
        pattern = s[:length]
        repeats = (n // length) + 1
        substr = (pattern * repeats)[:n]
        if substr == s:
            return length
    return n

def partTwo(inp):
    barcode = ""
    for s in inp:
        i = s.strip()
        barcode += i
    return findPatternLength(barcode)

def findPatternLength(s):
    n = len(s)
    for length in range(1, n):
        chunks = [s[i:i+length] for i in range(0, n, length)]
        first = list(chunks[0])
        for chunk in chunks[1:]:
            for j, c in enumerate(chunk):
                if first[j] == "?":
                    first[j] = c
                elif c != "?" and c != first[j]:
                    break
            else:
                continue
            break
        else:
            return length
    return n

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input))
print("Part Two:", partTwo(file_input))