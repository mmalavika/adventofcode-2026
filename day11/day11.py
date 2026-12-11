def partOne(inp):
    acc = 2026
    for line in inp:
        _, rhs = line.strip().split(" = ")
        op = ""
        if " + " in rhs:
            op = " + "
        elif " - " in rhs:
            op = " - "
        if " < " in rhs:
            val = rhs.split(" < ")[1].strip()
            if acc > int(val): op = ""
        elif " > " in rhs:
            val = rhs.split(" > ")[1].strip()
            if acc < int(val): op = ""
        
        if op:
            if op == " + ":
                val = rhs.split(op)[1].strip()
                if "if" in val:
                    val = val.split("if")[0].strip()
                acc += int(val)
            elif op == " - ":
                val = rhs.split(op)[0].strip()
                if "if" in val:
                    val = val.split("if")[0].strip()
                acc = int(val) - acc
    return acc

def partTwo(inp):
    return 0

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input))
print("Part Two:", partTwo(file_input))