"""Exact finite etale arithmetic with shared-denominator integer vectors."""
from fractions import Fraction
from math import gcd,lcm
from functools import lru_cache
import sympy as sp
MOD=None

def _trim(a):
 while a and a[-1]==0:a.pop()
 return a

def _normalize(a,d):
 _trim(a)
 if not a:return (),1
 if d<0:a=[-v for v in a];d=-d
 g=d
 for v in a:
  g=gcd(g,v)
  if g==1:break
 if g!=1:a=[v//g for v in a];d//=g
 return tuple(a),d

def _reduce(a,d):
 n=len(MOD)-1
 for k in range(len(a)-1,n-1,-1):
  z=a[k]
  if z:
   for j in range(n):a[k-n+j]-=z*MOD[j]
 return _normalize(a[:n],d)

def setup(high):
 global MOD
 mod=tuple(int(c) for c in reversed(high))
 if mod[-1]!=1:raise ValueError('monic integer modulus required')
 if MOD is not None and MOD!=mod:raise ValueError('changing modulus forbidden')
 MOD=mod

@lru_cache(maxsize=512)
def _inverse(a,d):
 if not a:raise ZeroDivisionError('zero inverse')
 if len(a)==1:return _normalize([d],a[0])
 x=sp.Symbol('x')
 f=sp.Poly.from_list(list(reversed(a)),x,domain=sp.QQ)
 m=sp.Poly.from_list(list(reversed(MOD)),x,domain=sp.QQ)
 g=sp.invert(f,m)*d
 vals=[Fraction(str(c)) for c in reversed(g.all_coeffs())]
 den=lcm(*(v.denominator for v in vals))
 return _normalize([v.numerator*(den//v.denominator) for v in vals],den)

class ANP:
 __slots__=('n','d')
 def __init__(self,high,mod=None,dom=None):
  if mod is not None:setup(mod)
  vals=[Fraction(str(c)) for c in reversed(high)]
  den=lcm(*(v.denominator for v in vals))
  self.n,self.d=_reduce([v.numerator*(den//v.denominator) for v in vals],den)
 @classmethod
 def frompair(cls,nd):
  z=object.__new__(cls);z.n,z.d=nd;return z
 def __bool__(self):return bool(self.n)
 def __eq__(self,b):
  if isinstance(b,int):return (not self.n and b==0) or (len(self.n)==1 and self.n[0]==b*self.d)
  b=coerce(b);return self.n==b.n and self.d==b.d
 def __add__(self,b):
  if isinstance(b,int):
   if not b:return self
   a=list(self.n or (0,));a[0]+=b*self.d
   return self.frompair(_normalize(a,self.d))
  b=coerce(b)
  if not b:return self
  if not self:return b
  g=gcd(self.d,b.d);u=b.d//g;v=self.d//g
  a=[x*u for x in self.n]+[0]*max(0,len(b.n)-len(self.n))
  for i,z in enumerate(b.n):a[i]+=z*v
  return self.frompair(_normalize(a,self.d*u))
 __radd__=__add__
 def __neg__(self):return self.frompair((tuple(-v for v in self.n),self.d))
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return (-self)+b
 def __mul__(self,b):
  if isinstance(b,int):
   if b==1:return self
   return self.frompair(_normalize([v*b for v in self.n],self.d))
  b=coerce(b)
  if not self or not b:return self.frompair(((),1))
  a=[0]*(len(self.n)+len(b.n)-1)
  for i,v in enumerate(self.n):
   for j,w in enumerate(b.n):a[i+j]+=v*w
  return self.frompair(_reduce(a,self.d*b.d))
 __rmul__=__mul__
 def __truediv__(self,b):
  if isinstance(b,int):
   if b==0:raise ZeroDivisionError('zero inverse')
   return self.frompair(_normalize(list(self.n),self.d*b))
  b=coerce(b);return self*self.frompair(_inverse(b.n,b.d))
 def __rtruediv__(self,b):return coerce(b).__truediv__(self)
 def __pow__(self,k):
  if k<0:return (1/self)**(-k)
  z=coerce(1);a=self
  while k:
   if k&1:z=z*a
   a=a*a;k//=2
  return z
 def to_list(self):return [str(Fraction(v,self.d)) for v in reversed(self.n)]
 def __repr__(self):return 'Exact('+','.join(self.to_list())+')'

def coerce(x):return x if isinstance(x,ANP) else ANP([x])
