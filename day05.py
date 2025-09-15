from aoc import PuzzleInput 
import math

data = PuzzleInput("5").makeList(str)
#data = PuzzleInput("5", "code", 0).makeList(str)

data = [x.replace(' -> ', ',') for x in data]
data = [list(map(int, x.split(','))) for x in data]

#print(data)

rows = 0
cols = 0
for x in data:
    if x[0] > rows:
        rows = x[0]
    if x[2] > rows:
        rows = x[2]
    if x[1] > cols:
        cols = x[1]
    if x[3] > cols:
        cols = x[3]

cols += 1
rows += 1
oceanFloor = []
for r in range(0, cols):
    oceanFloor.append([0 for c in range(0, rows)])

#print(cols, rows)
#for x in oceanFloor: print(",".join(str(i) for i in x))

for x in data:
    r1, c1 = x[:2]
    r2, c2 = x[2:]
    if r1 == r2: # up/down
        e = max(c1, c2)
        s = min(c1, c2)
        while s <= e:
            oceanFloor[s][r1] += 1
            s += 1
    if c1 == c2: # left/right
        e = max(r1, r2)
        s = min(r1, r2)
        while s <= e:
            oceanFloor[c1][s] += 1
            s += 1
overlaps = 0
for r in oceanFloor:
    for c in r:
        if c > 1:
            overlaps += 1
print("part 1:", overlaps)

for x in data:
    r1, c1 = x[:2]
    r2, c2 = x[2:]
    if r1 != r2 and c1 != c2: 
        oceanFloor[c2][r2] +=1
        if c1 < c2 and r1 < r2:  
            while c1 != c2: 
                oceanFloor[c1][r1] += 1
                r1 += 1
                c1 += 1
        if c1 < c2 and r1 > r2: 
            while c1 != c2: 
                oceanFloor[c1][r1] += 1
                r1 -= 1
                c1 += 1
        if c1 > c2 and r1 < r2:  
            while r1 != r2: 
                oceanFloor[c1][r1] += 1
                r1 += 1
                c1 -= 1
        if c1 > c2 and r1 > r2: 
            while r1 != r2: 
                oceanFloor[c1][r1] += 1
                r1 -= 1
                c1 -= 1
overlaps = 0
for r in oceanFloor:
    for c in r:
        if c > 1:
            overlaps += 1
print("part 2:", overlaps)
