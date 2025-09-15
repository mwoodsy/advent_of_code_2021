from aoc import PuzzleInput
import time

#data = PuzzleInput("16").get()
#data = PuzzleInput("16", "code", 4).get()
data = '38006F45291200'
data = 'D2FE28'
start_time = time.time()
x = ''
for hx in data:
    x += format(int(hx, 16),'06b')[2:]
data = x
print(data)
version = int(data[:3], 2)
typeId = int(data[3:6], 2)

print("Version:", version)
print("Type ID:", typeId)

fiveBits = [data[i:i + 5] for i in range(6, len(data), 5)]
print(fiveBits)
litValue = ''
for x in fiveBits:
    litValue += x[1:]
    if x[0] == '0':
        break

print("LitValue:", litValue)
print("LitValue:", int(litValue,2))


part1, part2 = 0,0
print("Part 1:",part1)
print("Part 2:",part2)
print("--- %s total seconds ---" % (time.time() - start_time))
            