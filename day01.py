from aoc import PuzzleInput 

depths = PuzzleInput("1").makeList()
#depths = PuzzleInput("1", "code", 0).makeList()

def calcIncreases(depth, step):
    return sum(a < b for a, b in zip(depth, depth[step:]))

print("part 1:", calcIncreases(depths, 1))
print("part 2:", calcIncreases(depths, 3))
