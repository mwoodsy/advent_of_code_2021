from aoc import PuzzleInput
import time

data = PuzzleInput("10").makeList(str)
#data = PuzzleInput("10", "code", 20).makeList(str)

start_time = time.time()

part1 = 0
part2List = []

for code in data:
    chars = []
    illegal = False
    for x in code:
        if x in ['[','(','{','<']:
            chars.append(x)
        elif x in [']',')','}','>']:
            temp = chars.pop()
            temp = temp + x
            if temp not in ['[]','()','{}','<>']:
                illegal = True
                if x == ')': part1 += 3
                if x == ']': part1 += 57
                if x == '}': part1 += 1197
                if x == '>': part1 += 25137
                chars = []
                break

    temp = 0
    c = len(chars)
    for i in range(c):
        x = chars[c-i-1]
        temp *= 5
        if x == '(': temp += 1
        if x == '[': temp += 2
        if x == '{': temp += 3
        if x == '<': temp += 4
    if temp != 0:
        part2List.append(temp)

part2List.sort()
part2 = part2List[int(len(part2List)/2)]

print("Part 1:",part1)
print("Part 2:",part2)
print("--- %s total seconds ---" % (time.time() - start_time))
            