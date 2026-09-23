#!/usr/bin/env python3
"""Oracle 1: deck-involution conditions ord_t(q o sigma - q)>=N, linear in
q in span(t..t^10), for p=t^2+t^3+b*t^4 (a=1 after scaling)."""
import sympy as sp, pickle
from ts import *
b=sp.Symbol('b')
n=22
S=sigma(1,b,n)
# self-check: p(S)-p(t)=0 mod t^n
PS=[sp.expand(x+y+b*z) for x,y,z in zip(powr(S,2,n),powr(S,3,n),powr(S,4,n))]
ref=[0,0,1,1,b]+[0]*(n-5)
assert all(sp.expand(u-v)==0 for u,v in zip(PS,ref)), 'sigma wrong'
print('sigma',S[:6])
cols=[]
for k in range(1,11):
    col=powr(S,k,n); col[k]=sp.expand(col[k]-1); cols.append(col)
M=sp.Matrix([[cols[k][m] for k in range(10)] for m in range(n)])

for N in range(3,n,2):
    print('N',N,'generic rank',M[:N,:].rank())
