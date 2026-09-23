with open('M1.txt') as f:
    r,c = map(int, f.readline().split())
    lines = [f.readline().split() for _ in range(r)]

with open('rank_check.sing','w') as out:
    out.write(f'ring R = 0, x, dp;\n')
    out.write(f'matrix M[{r}][{c}] = \n')
    entries=[]
    for row in lines:
        entries.extend(row)
    out.write(",".join(entries))
    out.write(';\n')
    out.write('int rk = rank(M);\n')
    out.write('print(rk);\n')
    out.write('exit;\n')
