# Census of Orevkov's one-dicritical solutions (enumeration of the pole-count packet) by (a,n).
import importlib.util, sys, os
from collections import Counter
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','cross-library','orevkov-family-pole-count-20261110','family.py')
sys.argv=['family.py','0']
spec=importlib.util.spec_from_file_location('fam',p); fam=importlib.util.module_from_spec(spec)
try: spec.loader.exec_module(fam)
except SystemExit: pass
rows=[s for N in range(1,61) for s in fam.solutions(N)]
c=Counter((s['a'],s['n']) for s in rows)
print(len(rows),'solutions with N<=60;  a=1:',sum(v for (a,n),v in c.items() if a==1),';  (a,n)=(1,2):',c[(1,2)])
print('a=1 by n:',sorted((n,v) for (a,n),v in c.items() if a==1))
A=[(s['degP'],s['degQ']) for s in rows if (s['a'],s['n'])==(1,2)]
serA=[d for d in A if d[1]%16==0 and (d[1]//16)%2==1 and d[0]==8*(3*(d[1]//16)-1)]
print('series A among them:',len(serA), sorted(serA))
print('first (a,n)=(1,2) solutions outside series A:',[d for d in A if d not in serA][:8])
