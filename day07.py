from aoc import PuzzleInput 
import time

data = PuzzleInput("7").makeList(int,',')
#data = PuzzleInput("7", "code", 0).makeList(int,',')

start_time = time.time()

data.sort()

median = data[int(len(data)/2)]
mean = int(sum(data)/len(data)) 


part1, part2 = 0, 0
for x in data:
    if x > median:
        part1 += x - median
    else:
        part1 += median - x
    temp = 0
    if x > mean:
        temp = x - mean
    else:
        temp = mean - x
    part2 += int((temp * temp + temp)/2)



print("part 1:",part1)
print("part 2:", part2)

print("--- %s total seconds ---" % (time.time() - start_time))