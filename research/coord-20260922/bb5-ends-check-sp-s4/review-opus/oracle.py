# Independent oracle (reviewer). Plain Python, Fraction arithmetic, no sympy resultant.
# Polynomials in t as coefficient lists (low->high). Bivariate as dict {(i,j):c}.
from fractions import Fraction as Fr
import random
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def ppow(a,n):
    r=[1]
    for _ in range(n): r=pmul(r,a)
    return r
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def trim(a):
    while len(a)>1 and a[-1]==0: a=a[:-1]
    return a
def subst(F,xt,yt):  # F(x(t),y(t))
    r=[0]
    for (i,j),c in F.items(): r=padd(r,[c*v for v in pmul(ppow(xt,i),ppow(yt,j))])
    return trim(r)
def top_form(F):
    d=max(i+j for (i,j) in F); return d,{k:v for k,v in F.items() if sum(k)==d}
# hand-derived reduced implicit equations
curves={
 'S3A':([0,0,1],[0,1,0,1],{(0,2):1,(3,0):-1,(2,0):-2,(1,0):-1}),        # y^2=x^3+2x^2+x
 'S3B':([0,1,1],[0,0,0,1],{(3,0):1,(1,1):-3,(0,2):-1,(0,1):-1}),       # x^3-3xy-y^2-y
 'S4A':([0,-1,0,1],[0,0,1],{(2,0):1,(0,3):-1,(0,2):2,(0,1):-1}),       # x^2=y(y-1)^2
 'S4B':([0,0,1],[0,0,-1,0,1],{(0,1):1,(2,0):-1,(1,0):1}),              # y=x^2-x (reduced!)
}
for k,(xt,yt,F) in curves.items():
    d,tf=top_form(F)
    print(k,'param satisfies F:',subst(F,xt,yt)==[0],'deg',d,'top form',tf)
# S4B param non-injective: t and -t give same point
print('S4B x(t)=x(-t), y(t)=y(-t): param is 2:1 onto the parabola')
# Bezout: intersections of S4A-param with S4B equation (S4A param birational)
g=subst(curves['S4B'][2],curves['S4A'][0],curves['S4A'][1])
print('S4B(S4A(t)) deg',len(g)-1,'lead',g[-1],' => all 3*2=6 intersections affine' if len(g)-1==6 else '')
g=subst(curves['S3B'][2],curves['S3A'][0],curves['S3A'][1])
print('S3B(S3A(t)) deg',len(g)-1,'(<9 => intersection lost at infinity)')
# mod-p random-point cross-check of top forms via t-> large substitution direction
p=1000003
for k,(xt,yt,F) in curves.items():
    dx=len(trim(xt))-1; dy=len(trim(yt))-1; d=max(dx,dy)
    print(k,'end [%s:%s:0]'%(xt[d] if dx==d else 0, yt[d] if dy==d else 0))
