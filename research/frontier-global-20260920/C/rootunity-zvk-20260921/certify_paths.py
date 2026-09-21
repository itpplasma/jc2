"""Exact root-motion certificates with rational Newton proposals and bounds.

This is author-written verification code, not independent review.  The
geometric Rouché/homotopy lemma must be reviewed separately.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json, sys, hashlib

if not __debug__:
 raise RuntimeError("Verification requires assertions; do not use Python -O")
# Gaussian rationals; pairs rather than binary complex arithmetic in checks.
def q(r=0,i=0): return (F(r),F(i))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,k):return (k*a[0],k*a[1])
def power(a,n):
 b=q(1)
 for _ in range(n): b=mul(b,a)
 return b
def l1(a):return abs(a[0])+abs(a[1])
def linf(a):return max(abs(a[0]),abs(a[1]))
def t5(a):return add(sub(scale(power(a,5),16),scale(power(a,3),20)),scale(a,5))

SCALE=10**12
ROOT_SCALE=10**40
SQRT3_LOW=F(isqrt(3*ROOT_SCALE**2),ROOT_SCALE)
SQRT3_UP=SQRT3_LOW+F(1,ROOT_SCALE)
assert SQRT3_LOW**2<3<SQRT3_UP**2
ALPHA=(q(1),q(F(-1,2),-SQRT3_LOW/2))
ALPHA_ERROR=(F(0),(SQRT3_UP-SQRT3_LOW)/2)
PROJECTION=q(1,F(1,4))



def divide(a,b):
 den=b[0]**2+b[1]**2
 if den==0:raise ZeroDivisionError("zero Newton derivative")
 return scale(mul(a,(b[0],-b[1])),1/den)

def rounded(a):
 return q(F(round(a[0]*SCALE),SCALE),F(round(a[1]*SCALE),SCALE))

def proposed_centres(x,old,colours):
 # Deterministic rational Newton proposals, NEVER a root certificate alone.
 out=[]
 for seed,k in zip(old,colours):
  z=seed
  try:
   for _ in range(10):
    f=sub(sub(scale(power(z,3),4),scale(mul(ALPHA[k],z),3)),t5(x))
    derivative=sub(scale(power(z,2),12),scale(ALPHA[k],3))
    z=rounded(sub(z,divide(f,derivative)))
  except ZeroDivisionError:
   return None
  out.append(z)
 return out

def residual_upper(c,x,colour):
 p=sub(sub(scale(power(c,3),4),scale(mul(ALPHA[colour],c),3)),t5(x))
 return l1(p)+3*ALPHA_ERROR[colour]*l1(c)


def linear_lower(c,colour):
 d=sub(scale(power(c,2),12),scale(ALPHA[colour],3))
 return linf(d)-3*ALPHA_ERROR[colour]


def variation_bound(x0,x1):
 h=l1(sub(x1,x0))
 coeff=[add(sub(scale(power(x0,4),80),scale(power(x0,2),60)),q(5)),
        sub(scale(power(x0,3),160),scale(x0,60)),
        sub(scale(power(x0,2),160),q(20)), scale(x0,80),q(16)]
 return sum(l1(a)*h**(k+1) for k,a in enumerate(coeff))


def rouche_margin(c,x,colour,radius,variation=F(0)):
 # On |z-c|=R: linear term strictly dominates constant and nonlinear terms.
 return (linear_lower(c,colour)*radius-residual_upper(c,x,colour)-variation
         -12*l1(c)*radius**2-4*radius**3)


def segment_ok(x0,a,x1,b,colours):
 sep=min(linf(sub(a[i],a[j])) for i in range(6) for j in range(i))
 if sep<=0:return False
 R=sep/4
 variation=variation_bound(x0,x1)
 for c,d,k in zip(a,b,colours):
  if l1(sub(c,d))+R/4>=R:return False
  if rouche_margin(c,x0,k,R,variation)<=0:return False
  if rouche_margin(d,x1,k,R/4)<=0:return False
 return True


def trace_segment(x0,a,x1,colours,depth=0):
 b=proposed_centres(x1,a,colours)
 if b is not None and segment_ok(x0,a,x1,b,colours): return [(x1,b)]
 if depth>=28:raise RuntimeError('Exact certification failed: subdivision limit')
 xm=scale(add(x0,x1),F(1,2))
 left=trace_segment(x0,a,xm,colours,depth+1)
 return left+trace_segment(xm,left[-1][1],x1,colours,depth+1)


def polygon(c,r):
 base=F(6,5);height=F(1,5)
 stem=[q(base),q(base,height),q(c+r,height),q(c+r)]
 loop=[q(c+r,r),q(c-r,r),q(c-r,-r),q(c+r,-r),q(c+r)]
 return stem+loop+stem[-2::-1]

LOOPS={'end_plus':polygon(F(1),F(1,100)),
       'mutual_right':polygon(F(951,1000),F(1,500)),
       'self_right':polygon(F(809,1000),F(1,500)),
       'end_minus':polygon(F(-1),F(1,100))}


def braid_crossings(a,b):
 a=[mul(PROJECTION,c) for c in a];b=[mul(PROJECTION,c) for c in b]
 events=[]
 for i in range(6):
  for j in range(i):
   u0=a[i][0]-a[j][0];u1=b[i][0]-b[j][0]
   if u0==0 or u1==0:raise ValueError('Non-generic polygonal vertex')
   if u0*u1<0:
    t=u0/(u0-u1)
    pos=[add(scale(x,1-t),scale(y,t)) for x,y in zip(a,b)]
    ordered=sorted(range(6),key=lambda k:(pos[k][0],k))
    where=sorted((ordered.index(i),ordered.index(j)))
    assert where[1]==where[0]+1, 'nonadjacent crossing'
    left=i if u0<0 else j;right=j if u0<0 else i
    dy=pos[left][1]-pos[right][1]
    assert dy!=0,'collision in proposed polygon'
    # Positive generator: strand travelling left-to-right goes below.
    events.append((t,(where[0]+1)*(1 if dy<0 else -1)))
 if len({x[0] for x in events})!=len(events):raise ValueError('Simultaneous projected crossings')
 return [k for _,k in sorted(events)]


def reduce_word(word):
 out=[]
 for k in word:
  if out and out[-1]==-k:out.pop()
  else:out.append(k)
 return out


def encode_complex(z):return [str(z[0]),str(z[1])]
def decode_complex(z):return q(*z)

INITIAL = [decode_complex(z) for z in [['-793981697/1000000000', '343804159871/250000000000'], ['-793981697/1000000000', '133534920849/125000000000'], ['-793981697/1000000000', '-133534920849/125000000000'], ['-13204155537/25000000000', '-610874001569/500000000000'], ['16526848981/12500000000', '-76734318173/500000000000'], ['793981697/500000000', '0']]]
COLOURS = [1,0,0,1,1,0]

def generate():
 initial=INITIAL
 colours=COLOURS
 result={'scope':'author exact root-motion certificate; independent review pending',
         'colours':colours,'projection':encode_complex(PROJECTION),'loops':{}}
 for name,vertices in LOOPS.items():
  samples=[(vertices[0],initial)];word=[]
  for x in vertices[1:]:
   more=trace_segment(samples[-1][0],samples[-1][1],x,colours)
   for b in more:
    word+=braid_crossings(samples[-1][1],b[1]);samples.append(b)
  # Replace the last proposed centres by the appropriate frozen base centres.
  # The segment test, not distance alone, certifies this closure adjustment.
  final=[]
  for z,k in zip(samples[-1][1],colours):
   choices=[c for c,colour in zip(initial,colours) if colour==k]
   final.append(min(choices,key=lambda c:l1(sub(c,z))))
  assert sorted(final)==sorted(initial)
  assert segment_ok(samples[-2][0],samples[-2][1],samples[-1][0],final,colours)
  samples[-1]=(samples[-1][0],final)
  word=[]
  for (_,a),(_,b) in zip(samples,samples[1:]):word+=braid_crossings(a,b)
  result['loops'][name]={'vertices':[encode_complex(x) for x in vertices],
                       'samples':[[encode_complex(x),[encode_complex(c) for c in a]] for x,a in samples],
                       'word':reduce_word(word)}
  print(name,'certified segments',len(samples)-1,'word',reduce_word(word),flush=True)
 return result


def verify(data):
 assert data['projection']==encode_complex(PROJECTION)
 colours=data['colours'];total=0
 assert colours==COLOURS
 assert set(data['loops'])==set(LOOPS)
 base_radius=min(linf(sub(INITIAL[i],INITIAL[j])) for i in range(6) for j in range(i))/16
 assert all(rouche_margin(c,q(F(6,5)),k,base_radius)>0 for c,k in zip(INITIAL,COLOURS))
 for i in range(6):
  for j in range(i):
   assert abs(mul(PROJECTION,sub(INITIAL[i],INITIAL[j]))[0])>2*base_radius*l1(PROJECTION)
 for name,obj in data['loops'].items():
  vertices=[decode_complex(x) for x in obj['vertices']]
  assert vertices==LOOPS[name]
  samples=[(decode_complex(x),[decode_complex(c) for c in a]) for x,a in obj['samples']]
  assert samples[0][0]==vertices[0] and samples[-1][0]==vertices[-1]
  assert samples[0][1]==INITIAL
  assert sorted(range(6),key=lambda i:mul(PROJECTION,INITIAL[i])[0])==list(range(6))
  # Certify ordered traversal of the specified base polygon, not just endpoints.
  edge=0;previous=F(0);word=[]
  for (x0,a),(x1,b) in zip(samples,samples[1:]):
   while x0==vertices[edge+1] and edge+1<len(vertices)-1:
    edge+=1;previous=F(0)
   d=sub(vertices[edge+1],vertices[edge]);h=sub(x1,vertices[edge])
   assert d!=q(0)
   t=h[0]/d[0] if d[0]!=0 else h[1]/d[1]
   assert h==scale(d,t) and previous<t<=1
   previous=t
   assert len(a)==len(b)==6 and segment_ok(x0,a,x1,b,colours)
   word+=braid_crossings(a,b);total+=1
  assert edge==len(vertices)-2 and previous==1
  assert sorted(samples[-1][1])==sorted(samples[0][1])
  assert reduce_word(word)==obj['word']
  print('VERIFIED',name,len(samples)-1,flush=True)
 return total

if __name__=='__main__':
 path=Path(__file__).with_name('root_motion_rational.json')
 if '--verify-only' in sys.argv:
  data=json.loads(path.read_text())
 else:
  data=generate();path.write_text(json.dumps(data,separators=(',',':'))+'\n')
 if '--generate-only' in sys.argv:
  print('Generated rational proposals; run --verify-only for independent replay of checks.')
  sys.exit(0)
 total=verify(data)
 print('PASS',total,'exact rational segments',flush=True)
 print('certificate_sha256',hashlib.sha256(path.read_bytes()).hexdigest())
 print('code_sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
