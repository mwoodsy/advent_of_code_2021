from aoc import PuzzleInput 

data = PuzzleInput("2").makeList(str)
#data = PuzzleInput("2", "code", 11).makeList(str)

depth, horizontal, depth_aim = 0, 0, 0

for x in data: 
    dir, num = x.split()
    num = int(num)
    if dir == 'forward':
        horizontal += num
        depth_aim += depth * num
    elif dir == 'up':
        depth -= num
    elif dir == 'down':
        depth += num


print("Part 1:", horizontal * depth)
print("Part 2:", horizontal * depth_aim)