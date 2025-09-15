from aoc import PuzzleInput
import time

data = PuzzleInput("14").makeList(str)
#data = PuzzleInput("14", "code", 0).makeList(str)

start_time = time.time()
#print(data)

template = data[0]
template2 = data[0]
print(template2)
data.remove(template)
data.remove('')
rules = {}
ruleCounts = {}
pCounts = {}

# initialize counts
for r in data:
    p, i = r.split(' -> ')
    rules[p] = i
    ruleCounts[p] = 0
    pCounts[i] = 0
    pCounts[p[0]] = 0
    pCounts[p[1]] = 0
for k in rules.keys():
    if k in template2:
        ruleCounts[k] = template2.count(k)
for p in template2:
    pCounts[p] = template2.count(p)


i = 0
while True:
    if i == 10:
        p = pCounts.values()
        part1 = max(p) - min(p)
    if i == 40:
        p = pCounts.values()
        part2 = max(p) - min(p)
        break
    i += 1
    tempRuleCounts = {}
    for k in rules.keys():
        tempRuleCounts[k] = 0 
    for k in rules.keys():
        if ruleCounts[k] > 0:
            pCounts[rules[k]] += ruleCounts[k]
        tempRuleCounts[k[0]+rules[k]] += ruleCounts[k]
        tempRuleCounts[rules[k]+k[1]] += ruleCounts[k]
    for k in rules.keys():
        ruleCounts[k] = tempRuleCounts[k] 

print("Part 1:",part1)
print("Part 2:",part2)
print("--- %s total seconds ---" % (time.time() - start_time))
            