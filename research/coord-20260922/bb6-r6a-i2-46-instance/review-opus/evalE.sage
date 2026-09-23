E = load('../E_factors.sobj'); Cr=E[0].parent(); s,m,k,X=Cr.gens(); E=[Cr(6*s^3+6*s*m-k)]+list(E)
for line in open('pts.txt'):
    v=[QQ(a) for a in line.split()]; z=[e for e in E if e(*v,0)==0]
    print(line.strip(), "inE" if z else "offE", len(z))
