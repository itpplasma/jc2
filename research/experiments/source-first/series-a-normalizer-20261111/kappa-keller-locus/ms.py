# Usage: python3 ms.py d > m.ms; msolve -f m.ms -P 1 -o m.out; python3 roots.py m.out
import sys, sympy as sp
d=int(sys.argv[1]); r,c=sp.symbols('r c')
us=sp.symbols(f'u1:{d+1}'); ks=sp.symbols(f'k1:{d+1}')
U=1+sum(us[i]*r**(i+1) for i in range(d)); K=1+sum(ks[i]*r**(i+1) for i in range(d))
E=sp.expand(K**2-K-r-c*U*sp.diff(r*U-r,r))
eqs=[(1-2*c)*us[0]-1]+[E.coeff(r,j) for j in range(1,2*d+1)]
print(','.join(map(str,list(us)+list(ks)+[c]))); print(0)
print(',\n'.join(str(sp.expand(e)).replace('**','^') for e in eqs))
