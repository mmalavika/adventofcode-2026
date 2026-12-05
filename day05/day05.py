from itertools import chain, product
from collections import deque

def partOne(buttons):
    combos = list(chain.from_iterable(product(buttons, repeat=r) for r in range(1, 4)))
    returns = set()
    for combo in combos:
        num = punchButtons(0, combo)
        returns.add(num)
    return sum(returns)

def punchButtons(num, combo):
    num = str(num)
    for c in combo:
        if 'bksp' in c:
            num = num[:-1]
            if num == "": num = "0"
        elif 'oct' in c:
            num = oct(int(num))[2:]
        elif '->' in c:
            vals = c[1:-1].split('->')
            if vals[0] in num:
                num = num.replace(vals[0], vals[1])
        elif '*' in c:
            vals = c[1:-1].split('*')
            num = str(int(num) * int(vals[1]))
        elif '/' in c:
            vals = c[1:-1].split('/')
            num = str(int(num) // int(vals[1]))
        else:
            num += (c[1:-1])
    return int(num)

def partTwo(buttons):
    q = deque()
    seen = set()
    q.append(0)
    while q:
        num = q.popleft()
        for b in buttons:
            nxt = punchButtons(num, [b])
            if nxt not in seen and nxt < 10000:
                q.append(nxt)
                seen.add(nxt)
    return sum(seen)

with open('input.txt') as f:
    file_input = f.readlines()
buttons = file_input[0].strip().split()

print("Part One", partOne(buttons))
print("Part Two:", partTwo(buttons))