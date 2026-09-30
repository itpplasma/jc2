import sympy as sp, sys, subprocess
from gen import system
d=int(sys.argv[1]); m3=int(sys.argv[2])
eqs,vs=system(d,m3)
# drop mu's known? keep all
names=','.join(str(v) for v in vs)
lines=[names,'0']+[str(sp.expand(8*e)).replace('**','^')+',' for e in eqs]
lines[-1]=lines[-1].rstrip(',')
fn=f'full_d{d}_m{m3}.in'; open(fn,'w').write('\n'.join(lines)+'\n')
subprocess.run(['msolve','-f',fn,'-o',fn+'.out','-t','4','-P','1'],timeout=3000)
print(open(fn+'.out').read()[:3000])
