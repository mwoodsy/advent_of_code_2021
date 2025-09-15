from aoc import PuzzleInput 
import time

data = PuzzleInput("8").makeList(str)
#data =  list(map(str, 'be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe\ndbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc\nfgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg\nfbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb\naecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea\nfgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb\ndbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe \nbdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef\negadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb\ngcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce'.split('\n')))
start_time = time.time()



part1 = 0
for line in data:
    l = line.split('|')
    for n in l[1].split():
        if len(n) in [2, 3, 4, 7]:
            part1 += 1

def findADG(one, four, seven, led5):
    o = set(one)
    f = set(four)
    s = set(seven)
    a = (s.difference(o)).pop()
    dg = {}
    for x in led5:
        t = set(x)
        if len(t.difference(s)) == 2:
            dg = t.difference(o)
            dg.remove(a)
            break
    g = (dg.difference(f)).pop()
    dg.remove(g)
    d = dg.pop()
    return a, d, g

def findB(one, four, d):
    one = set(one)
    four = set(four)
    bd = four.difference(one)
    bd.remove(d)
    return bd.pop()

def findCF(one, led6, d):
    m,n = one[0], one[1]
    one = set(one)
    sixnine = []
    six = ''
    for x in led6:
        if d in x:
            sixnine.append(x)
    for x in sixnine:
        t = set(x)
        if len(t.difference(one)) == 5:
            six = x
            break
    if m in six:
        return n, m
    else:
        return m, n
def findE(d):
    all = 'abcdefg'
    for x in all:
        if x not in d:
            return x

def convertString(d, s):
    two = {d[0],d[2],d[3],d[4],d[6]}
    three = {d[0],d[2],d[3],d[5],d[6]}
    five = {d[0],d[1],d[3],d[5],d[6]}
    zero = {d[0],d[1],d[2],d[4],d[5],d[6]}
    six =  {d[0],d[1],d[3],d[4],d[5],d[6]}
    nine = {d[0],d[1],d[2],d[3],d[5],d[6]}
    for i in range(len(s)):
        t = set(s[i])
        length = len(s[i])
        if length == 2:
            s[i] = '1'
        elif length == 3:
            s[i] = '7'
        elif length == 4:
            s[i] = '4'
        elif length == 7:
            s[i] = '8'
        elif length == 5:
            if len(two.difference(t)) == 0:
                s[i] = '2'
            elif len(three.difference(t)) == 0:
                s[i] = '3'
            elif len(five.difference(t)) == 0:
                s[i] = '5'
            else: 
                print("PROBLEM WITH 5", t)
        else:
            if len(zero.difference(t)) == 0:
                s[i] = '0'
            elif len(six.difference(t)) == 0:
                s[i] = '6'
            elif len(nine.difference(t)) == 0:
                s[i] = '9'
            else: 
                print("PROBLEM WITH 6",t)

    return s


part2 = 0 
for line in data:
    line = line.replace('|', '')
    digit = ['']*7
    numbers = line.split()
    one, four, seven, eight = '','','',''
    led5 = []
    led6 = []
    for n in numbers:
        length = len(n)
        if length == 2:
            one = n
        elif length == 3:
            seven = n
        elif length == 4:
            four = n
        elif length == 7:
            eight = n
        elif length == 5:
            led5.append(n)
        elif length == 6:
            led6.append(n)
    digit[0],digit[3],digit[6] = findADG(one, four, seven, led5)
    digit[1] = findB(one, four, digit[3])
    digit[2], digit[5] = findCF(one, led6, digit[3])
    digit[4] = findE(digit)
    
    numberString = convertString(digit, numbers)
    temp = numberString[-4:]
    part2 += int(''.join(temp))

print("part 1:",part1)
print("part 2:", part2)        
print("--- %s total seconds ---" % (time.time() - start_time))