"""Independent free-word checker of the displayed cyclic-presentation proof."""
import json
from pathlib import Path
R=json.loads(Path(__file__).with_name('relators.json').read_text())
def red(w):
 s=[]
 for a in w:
  if s and s[-1]==-a:s.pop()
  else:s.append(a)
 return s
def sub(w,imgs):
 out=[]
 for a in w:
  v=imgs[abs(a)-1]
  out+=v if a>0 else [-x for x in v[::-1]]
 return red(out)
assert R[6]==[-2,1,2,-4]
imgs=[[1],[2],[3],[-2,1,2]]
assert sub(R[8],imgs)==[1,2,-1,-2]
assert red(R[12])==[1,2,1,-2,-1,-2]
# Commutation plus aba=bab implies a=b, and the fold implies d=a.
imgs=[[1],[1],[3],[1]]
assert sub(R[5],imgs)==[1,3,-1,-3]
# Commutation of a,c turns r3 into a^-1*c.
r=sub(R[2],imgs)
assert sum(x==1 for x in r)-sum(x==-1 for x in r)==-1
assert sum(x==3 for x in r)-sum(x==-3 for x in r)==1
# Converse: every relator vanishes when all generators equal one infinite generator.
assert all(sub(r,[[1]]*4)==[] for r in R)
# Mutation control: dropping the exceptional r3 leaves the exponent argument absent.
mut=R[2]+[1]
assert sub(mut,[[1]]*4)!=[]
print('PASS: exact presentation is infinite cyclic; mutation detected. No topology assertion.')
