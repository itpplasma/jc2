# Pattern test on the (a,n)=(1,2) solutions of Orevkov's one-dicritical list (N<=60):
# with k = gcd(deg P, deg Q)/4 and (p,q) = S1*(k0,k1):   p + q - 1 = k   and   k = 4 + 3d.
import importlib.util, sys, os
from math import gcd
from collections import Counter
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','cross-library','orevkov-family-pole-count-20261110','family.py')
sys.argv=['family.py','0']
spec=importlib.util.spec_from_file_location('fam',p); fam=importlib.util.module_from_spec(spec)
try: spec.loader.exec_module(fam)
except SystemExit: pass
rows=[s for N in range(1,61) for s in fam.solutions(N) if (s['a'],s['n'])==(1,2)]
ok=bad=0; types=Counter()
for s in rows:
    g=gcd(s['degP'],s['degQ']); pq=(s['S1']*s['k0'], s['S1']*s['k1'])
    good = (g%4==0) and (pq[0]+pq[1]-1==g//4) and ((g//4-4)%3==0)
    if good: ok+=1; types[((g//4-4)//3, pq)]+=1
    else: bad+=1; print('exception:',s['N'],s['degP'],s['degQ'],'m,d1,d2,S1=',s['m'],s['d1'],s['d2'],s['S1'],'k0,k1=',s['k0'],s['k1'],'gcd',g)
print('pattern holds for',ok,'of',len(rows))
print('types (d,(p,q)) with multiplicity:',sorted(types.items()))
