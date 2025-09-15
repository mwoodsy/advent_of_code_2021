from aoc import PuzzleInput
import time

data = PuzzleInput("11").makeList(str)
#data = PuzzleInput("11", "code", 0).makeList(str)

start_time = time.time()
data = [list(map(int,x)) for x in data]

def getNeighbors(f, r, c):
    n = [[f[0]-1,f[1]-1],[f[0]-1,f[1]],[f[0]-1,f[1]+1],[f[0],f[1]-1],[f[0],f[1]+1],[f[0]+1,f[1]-1],[f[0]+1,f[1]],[f[0]+1,f[1]+1]]
    rm = []
    for x in n:   
        if x[0] < 0 or x[1] < 0 or x[0] > r or x[1] > c:
            rm.append(x)
    for x in rm:
        n.remove(x)
    return n
    
    


def step():
    flashes = []
    flashTotal = 0
    rows = len(data)
    cols = len(data[0])
    for i in range(rows):
        for j in range(cols):
            data[i][j] = (data[i][j] + 1) % 10
            if data[i][j] == 0:
                flashes.append([i,j])
                flashTotal += 1
    
    while len(flashes) > 0:
        f = flashes.pop()
        n = getNeighbors(f, rows-1, cols-1)
        for i,j in n:
            if data[i][j] != 0:
                data[i][j] = (data[i][j] + 1) % 10
                if data[i][j] == 0:
                    flashes.append([i,j])
                    flashTotal += 1



    return flashTotal

part1=0
for i in range(100):
    part1+=step()
part2 = 100
totalOctopi = len(data[0])*len(data)
while True:
    part2+=1
    t = step()
    if t == totalOctopi:
        break
print("Part 1:",part1)
print("Part 2:",part2)
print("--- %s total seconds ---" % (time.time() - start_time))
            