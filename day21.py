p1 = [6,0]
p2 = [2,0]
#p1 = [4,0]
#p2 = [8,0]
dice = 1
sides = 100
spaces = 10
myTurn = True
n = False
while (p1[1] < 1000 and p2[1] < 1000):
    if myTurn:
        for x in range(3):
            p1[0] = ((dice%sides)+p1[0])%spaces
            dice += 1
        if p1[0] == 0:
            p1[1] += 10
        else:
            p1[1] += p1[0]
    else: 
        for x in range(3):
            p2[0] = ((dice%sides)+p2[0])%spaces
            dice += 1
        if p2[0] == 0:
            p2[1] += 10
        else:
            p2[1] += p2[0]
    myTurn = not myTurn

loser = min(p1[1],p2[1])
part1 = (dice-1)*loser
print("Part 1:", part1)