from aoc import PuzzleInput 
import time
start_time = time.time()

#data = PuzzleInput("6").makeList(int,',')
data = PuzzleInput("6", "code", 12).makeList(int,',')

start_time = time.time()
day80, day256, day5096 = 0, 0, 0
fish = [0]*9

for f in data:
    fish[f]+= 1

for d in range(5096):
    fish = fish[1:] + fish[:1]
    fish[6] += fish[8]
    d += 1
    if(d==80):
        day80 = sum(fish)
    if(d==256):
        day256 = sum(fish)
    if(d==5096):
        day5096 = sum(fish)

print("part 1:",day80)
print("part 2:", day256)
print("part Ed:", day5096)

print("--- %s total seconds ---" % (time.time() - start_time))