"""Independent exact-rational check of the fixed d=4 J7/W8 eliminant."""
from fractions import Fraction as F

# Polynomials are ascending coefficient lists of exact Fractions.
def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a): c[i] += x
    for i, x in enumerate(b): c[i] += x
    return trim(c)

def scale(a, k): return trim([x * k for x in a])
def sub(a, b): return add(a, scale(b, -1))
def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return trim(c)
def deriv(a): return trim([F(i)*a[i] for i in range(1, len(a))] or [F(0)])
def degree(a): return len(trim(a))-1

def div_exact(a, b):
    a = trim(a); b = trim(b)
    q = [F(0)] * max(1, len(a)-len(b)+1)
    while degree(a) >= degree(b) and a != [0]:
        d = degree(a)-degree(b); c = a[-1]/b[-1]; q[d] += c
        term = [F(0)]*d + scale(b,c)
        a = sub(a,term)
    assert a == [0]
    return trim(q)

# A=-s^13+u*s+v, with the exact constants from the input control.
u = F(-10571456,531441)
v = F(-45371264,3720087)
A = [v,u]+[F(0)]*11+[-F(1)]  # degree 13
Ap = deriv(A)
s_plus_1 = [F(1),F(1)]
c = [F(2),F(2),-F(3)]
numU = add(scale(A,-2), scale(mul(s_plus_1,Ap), F(2,7)))
U = div_exact(numU,c)
V = sub(U,scale(Ap,F(1,7)))
assert degree(U)==11 and degree(V)==12

# S=s^3(s-1), rho=S^2, then rho^2 has degree 16.
S = [F(0)]*3+[F(-1),F(1)]
rho = mul(S,S)
rho2 = mul(rho,rho)
assert degree(rho2)==16
# Substitute b8=rho^2-U'/8 into W8.
W8 = add(sub(mul(sub(scale(s_plus_1,F(2)),[F(0),F(0),F(3)]),rho2),
              scale(mul(s_plus_1,deriv(U)),F(1,4))),
         scale(V,F(2)))
assert degree(mul(scale([F(0),F(0),F(1)],-3),rho2)) == 18
assert degree(W8)==18 and W8[18] == -3
assert degree(mul(scale(s_plus_1,F(2)),rho2)) == 17
assert degree(mul(s_plus_1,deriv(U))) <= 11
assert degree(V)==12
print('PASS: exact constants give deg(U)=11, deg(V)=12, deg(rho^2)=16')
print('PASS: eliminated W8 has degree 18 and leading coefficient -3')
print('PASS: all competing summands have degree at most 17')
