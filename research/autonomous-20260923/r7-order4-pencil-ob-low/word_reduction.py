import ast
from pathlib import Path
s=(Path(__file__).parent/'certified_c0.g').read_text()
loc=ast.literal_eval(s.split('loc := ')[1].split(';')[0])
def inv(w):return [-x for x in w[::-1]]
def red(w):
 out=[]
 for x in w:
  if out and out[-1]==-x:out.pop()
  else:out.append(x)
 return out
def nf(w):
 # b,c commute: canonical sort maximal blocks
 w=red(w)
 while True:
  z=[];i=0
  while i<len(w):
   if abs(w[i])==3:z.append(w[i]);i+=1;continue
   ex=[0,0]
   while i<len(w) and abs(w[i])!=3:ex[abs(w[i])-1]+=1 if w[i]>0 else -1;i+=1
   for j,n in enumerate(ex):z.extend(([j+1] if n>0 else [-j-1])*abs(n))
  z=red(z)
  if z==w:return z
  w=z
b=[1];c=[2];d=[3];B=b+d+inv(b);A=B+c+inv(B);subs={1:A,2:B,3:B,4:b}
def ev(w):return nf(sum((subs[x] if x>0 else inv(subs[-x]) for x in w),[]))
out=[[l[:3], [ev(w) for w in l[3]]] for l in loc]
assert out[0][1]==[[-3,1,3],[-3,-2,-3,-1,2,3,2,-3,1,-2,3,2,3]]
assert out[1][1]==[[3],[-3,1,-2,3,-1,2,3]]
assert out[2][1]==[[1],[2]]
assert out[3][1][0]==out[3][1][1]
import json
print(json.dumps(out,indent=2))
