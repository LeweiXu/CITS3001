HP, pnum, snum, lim = map(int, input().split())
p = map(int, input().split())
s = map(int, input().split())
p = sorted(p, reverse=True)
s = sorted(s, reverse=True)

def calc_rest_swords(s, pused, lim, HP, snum):
    leftover = lim - pused
    for i in range(min(leftover, snum)):
        HP -= s[i]
    return HP

minhealth = calc_rest_swords(s, 0, lim, HP, snum)
for i in range(min(pnum, lim)):
    pdamage = (p[i]/100) * HP
    HP -= pdamage
    minhealthcurrent = calc_rest_swords(s, i+1, lim, HP, snum)
    if minhealthcurrent < minhealth: minhealth = minhealthcurrent

print(minhealth)
        