from aoc import PuzzleInput 

data = PuzzleInput("3").makeList(str)
#data = PuzzleInput("3", "code", 0).makeList(str)

def commonBit(report, index):
    b = 0
    for x in report:
        b += 1 if x[index] == "1" else -1
    return '1' if b >= 0 else '0'    

def scrubberRating(gas, bit):
    i = 0
    while len(gas) > 1:
        deletes = []
        cb = commonBit(gas, i)
        for g in gas:
            if (((cb=="1") & (g[i] != bit)) | ((cb=="0") & (g[i] == bit))):
                deletes.append(g)
        for g in deletes:
            gas.remove(g)
        i += 1
    return int(gas[0], 2)
     
gam = ''
for x in range(len(data[0])):
    gam += commonBit(data, x)

gam = int(gam, 2)
eps = int('1'*len(data[0]), 2) - gam

oxy = scrubberRating(data[:], '1')   
co2 = scrubberRating(data[:], '0')  

print("Part 1:", gam * eps)
print("Part 2:", oxy * co2)