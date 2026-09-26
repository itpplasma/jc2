#!/usr/bin/env python3
"""Exact control oracle; no finite computation claims a universal theorem."""
import json
import sympy as z
c,y,s,t = z.symbols('c y s t')

def dd(f):
    return z.cancel((f.subs(y,s)-f.subs(y,t))/(s-t)).expand()

def jac(p,q):
    return z.expand(z.diff(p,c)*z.diff(q,y)-z.diff(p,y)*z.diff(q,c))

def collision(p,q,S,T):
    return [z.factor(f.subs(y,S)-f.subs(y,T)) for f in (p,q)]

out={}
# Whole-plane Keller positive control; an explicit inverse exists.
p,q=c+y*y,y
assert jac(p,q)==1 and dd(q)==1
out['keller_empty']={'J':1,'unit_divided_difference':1}

# Stable degrees: eliminate t using the first divided difference.
p,q=y*y,y**4+c*y**3-y
assert dd(p)==s+t
assert z.expand(dd(q).subs(t,-s))==c*s*s-1
assert z.diff(q,y).subs(y,0)==-1  # where P_y can vanish
assert jac(p,q)==-2*y**4
# Multiplication by delta=2s in the independent basis 1,s.
M=z.Matrix([[0,2/c],[2,0]])
assert z.factor(M.det())==-4/c
# Local Puiseux endpoint: c=u^2, s=1/u, t=-1/u.
u=z.symbols('u',nonzero=True)
assert collision(p.subs(c,u*u),q.subs(c,u*u),1/u,-1/u)==[0,0]
assert (s-t).subs({s:1/u,t:-1/u})==2/u
out['stable_escape']={'ideal':'s+t, c*s^2-1','norm':'-4/c','J':str(jac(p,q))}

# Constant norm with genuine degree drop and loss of both collisions.
p=c*y*y-2*y
q=c*c*y**3-3*c*y*y+(3-c*c)*y
assert z.expand(dd(p)-c*(s+t)+2)==0
q_elim=z.factor(dd(q).subs(t,2/c-s))
assert z.factor(q_elim-(c*c*(s-1/c)**2-c*c))==0
assert collision(p,q,1/c+1,1/c-1)==[0,0]
assert z.factor(z.diff(q,y).subs(y,1/c))==-c*c
assert z.diff(p,y).subs(c,0)==-2
assert dd(p).subs(c,0)==-2  # no collision at the exceptional fibre
assert z.factor(((s-t).subs({s:1/c+1,t:1/c-1}))*
                ((s-t).subs({s:1/c-1,t:1/c+1})))==-4
assert jac(p,q).has(y)
out['degree_drop_escape']={'norm':-4,'sigma':[0],'J':str(jac(p,q))}

# Finite positive rank: exact collision solutions, with immersion.
p,q=y*y-1,y**3-y
assert z.expand(dd(q).subs(t,-s))==s*s-1
assert z.diff(q,y).subs(y,0)==-1
assert collision(p,q,1,-1)==[0,0]
assert jac(p,q)==0
out['finite_nonempty']={'ordered_length':2,'norm':-4,'J':0}

# Deliberate mutation: infinite fibre, immersion fails at zero.
p,q=y*y,y**4+c*y**3
assert z.expand(dd(q).subs({c:0,t:-s}))==0
assert z.diff(p,y).subs(y,0)==z.diff(q,y).subs(y,0)==0
out['mutation_rejected']={'infinite_collision_fibre':0,'nonimmersive_at_y':0}

# Reviewed formal control: independent algebraic chain-rule and norm check.
h,hd=z.symbols('h hd')
p=y*y-1-h
q=y**3-y-z.Rational(3,2)*h*y
J_h=z.diff(p,h)*z.diff(q,y)-z.diff(p,y)*z.diff(q,h)
assert z.expand(J_h-(3*h+2)/2)==0
assert z.cancel(J_h/(1+z.Rational(3,2)*h))==1
assert z.expand(dd(q).subs(t,-s))==s*s-1-z.Rational(3,2)*h
assert z.expand((1+z.Rational(3,2)*h)**2-
                (1+3*(h+z.Rational(3,4)*h*h)))==0
out['formal_exact_J']={'rank':2,'norm':'-4*(1+3*h/2)=-4*sqrt(1+3*c)'}
print(json.dumps(out,indent=2,sort_keys=True))
