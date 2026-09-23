"""Independent free-word certificate: only four elementary braid/commutation relators."""
import re, ast
from pathlib import Path
from collections import deque
root=Path(__file__).resolve().parent

def inv(w): return tuple(-x for x in w[::-1])
def red(w):
 s=[]
 for x in w:
  if s and s[-1]==-x:s.pop()
  else:s.append(x)
 return tuple(s)
# generators a,c,b,d = 1,2,3,4
relators=[(2,1,-2,-1),(-4,3,4,-3),(3,1,3,-1,-3,-1),(-4,2,4,2,-4,-2)]
rules=set()
for r in relators:
 for rr in [r,inv(r)]:
  for i in range(len(rr)):
   q=rr[i:]+rr[:i]
   for cut in range(len(q)//2,len(q)+1):
    rules.add((q[:cut],inv(q[cut:])))
rules=sorted(rules)
log=[]
for a,b,data in re.findall(r'WORD (\d) (\d) (\[.*?\])',root.joinpath('certificate.log').read_text(),re.S):
 w=red(ast.literal_eval(data));todo=deque([w]);prev={w:None}
 while todo:
  u=todo.popleft()
  if not u: break
  for lhs,rhs in rules:
   for pos in range(len(u)-len(lhs)+1):
    if u[pos:pos+len(lhs)]!=lhs:continue
    v=red(u[:pos]+rhs+u[pos+len(lhs):])
    if v not in prev:
     prev[v]=(u,pos,lhs,rhs);todo.append(v)
  if len(prev)>200000:raise RuntimeError('certificate search limit')
 assert () in prev,(a,b,len(prev))
 path=[];u=()
 while prev[u] is not None:
  old,pos,lhs,rhs=prev[u];path.append((pos,lhs,rhs,u));u=old
 path.reverse()
 log.append(f'PAIR {a},{b}: {len(path)} elementary relator moves; {len(prev)} visited')
 log.extend(map(str,path))
root.joinpath('transport-certificate.log').write_text('\n'.join(log)+'\n')
print('\n'.join(x for x in log if x.startswith('PAIR')))
