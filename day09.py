from aoc import PuzzleInput
import time

data = PuzzleInput("9").makeList(str)
#data = ['2199943210', '3987894921', '9856789892', '8767896789', '9899965678']


start_time = time.time()
h, w = len(data), len(data[0])
lowcoords = []
lowpoints = []
for r in range(h):
    for c in range(w):
        north, south, west, east = 9, 9, 9, 9
        p = int(data[r][c])
        if r != 0:
            north = int(data[r-1][c])
        if r != h-1:
            south = int(data[r+1][c])
        if c != 0:
            west = int(data[r][c-1])
        if c != w-1:
            east = int(data[r][c+1])

        if p < north and p < south and p < east and p < west:
            lowcoords.append([r, c])
            lowpoints.append(p)

part1 = sum(lowpoints) + len(lowpoints)
print("part 1:", part1)


def getGoodNeighbors(r, c):
    n = []
    if r != 0:
        if int(data[r-1][c]) != 9:
            n.append([r-1,c])
    if r != h-1:
        if int(data[r+1][c]) != 9:
            n.append([r+1,c])
    if c != 0:
        if int(data[r][c-1]) != 9:
            n.append([r,c-1])
    if c != w-1:
        if int(data[r][c+1]) != 9:
            n.append([r,c+1])
    return n

basins = []
for i in range(len(lowcoords)):
    r,c = lowcoords[i]
    temp = [[r,c]]
    while True:
        len1 = len(temp)
        for z in temp:
            temp2 = getGoodNeighbors(z[0],z[1])
            for n in temp2:
                if n not in temp:
                    temp.append(n)
        if len1 == len(temp):
            basins.append(len(temp))
            break
    
basins.sort()
part2 = basins[-3] * basins[-2] * basins[-1]

print("part 2:", part2)
print("--- %s total seconds ---" % (time.time() - start_time))