from aoc import PuzzleInput
import time

data = PuzzleInput("15").makeList(str)
data = PuzzleInput("15", "code", 0).makeList(str)

start_time = time.time()
#print(data)
data = [list(map(int,x)) for x in data]


part1, part2 = 0,0
print("Part 1:",part1)
print("Part 2:",part2)
print("--- %s total seconds ---" % (time.time() - start_time))
            