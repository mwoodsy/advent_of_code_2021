from aoc import PuzzleInput 
import re

data = PuzzleInput("4").makeList(str)
#data = PuzzleInput("4", "code", 0).makeList(str)
data = list(filter(('').__ne__, data))
drawNumbers = data[0].split(',')
boards = []
boards = [data[i:i + 5] for i in range(1, len(data), 5)]
boards = [' '.join(' '.join(x).split()) for x in boards]

def checkRows(board):
    h = [m.start() for m in re.finditer('(?={0})'.format(re.escape('XX XX XX XX XX')), board)]
    for x in h:
        if x in [0, 15, 30, 45, 60]:
            return int(x/15) 
    return -1

def checkCols(board):
    l = board.split()
    for i in range(5):
        if (l[i]=='XX' and l[i+5]=='XX' and l[i+10]=='XX' and l[i+15]=='XX' and l[i+20]=='XX'):
            return i
    return -1

def checkBingo(board):
    winner = '0'
    r = checkRows(board)
    c = checkCols(board)
    if (c >= 0):
        return 'c{}'.format(c)
    if (r>=0):
        return 'r{}'.format(r)

    return winner

bingo = '0'
for i in range(len(boards)):
    boards[i] = re.sub(r'\b1\b', '01', boards[i])
    boards[i] = re.sub(r'\b2\b', '02', boards[i])
    boards[i] = re.sub(r'\b3\b', '03', boards[i])
    boards[i] = re.sub(r'\b4\b', '04', boards[i])
    boards[i] = re.sub(r'\b5\b', '05', boards[i])
    boards[i] = re.sub(r'\b6\b', '06', boards[i])
    boards[i] = re.sub(r'\b7\b', '07', boards[i])
    boards[i] = re.sub(r'\b8\b', '08', boards[i])
    boards[i] = re.sub(r'\b9\b', '09', boards[i])
    boards[i] = re.sub(r'\b0\b', '00', boards[i])

boardsCopy = boards[:]
for n in drawNumbers:
    if bingo != '0':
        break
    n = n.zfill(2)
    for i in range(len(boards)):
            boards[i] = re.sub(r'\b{}\b'.format(n), 'XX', boards[i])
            bingo = checkBingo(boards[i])
            if bingo != '0':
                bingo = ('{} {} {}'.format(bingo, n, i)).split()
                break

totalBoards = len(boardsCopy)
b = [x for x in range(totalBoards)]
finalpull =''
bingo2 = '0'
for n in drawNumbers:
    if(bingo2!="0" and len(b)==1):
        break
    n = n.zfill(2)
    for i in range(len(boardsCopy)):
            boardsCopy[i] = re.sub(r'\b{}\b'.format(n), 'XX', boardsCopy[i])
            bingo2 = checkBingo(boardsCopy[i])
            if bingo2 != '0' and i in b:
                bingo2 = ('{} {} {}'.format(bingo, n, i)).split()
                finalpull = int(n)
                print(i)
                if(len(b)==1):
                    break

                b.remove(i)
            bingo2 = '0'

                


lastNumber = int(bingo[1])
winningBoard = int(bingo[2])
direction = bingo[0][0]
rowCol = int(bingo[0][1])
remaining = list(filter(('XX').__ne__, boards[winningBoard].split()))
remaining = sum([int(i) for i in remaining])
remaining2 = list(filter(('XX').__ne__, boardsCopy[b[0]].split()))
remaining2 = sum([int(i) for i in remaining2])


print("Part 1:",remaining*lastNumber)
print("Part 2:",remaining2*finalpull)