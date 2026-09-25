import sympy as sp
z=sp.symbols('z'); r2,r3,r4,d5,d6,d7,d8=sp.symbols('r2 r3 r4 d5 d6 d7 d8')
r=1+z+r2*z**2+r3*z**3+r4*z**4
D=d5*z**5+d6*z**6+d7*z**7+d8*z**8
f=sp.expand(r**2+D); fc=[f.coeff(z,i) for i in range(9)]
f5=sp.Poly(f**5,z)
# Unique formal w=f^(5/2) through degree 27, from w^2=f^5 and w0=1.
w=[sp.Integer(1)]
for n in range(1,28):
    prev=sum(w[i]*w[n-i] for i in range(1,n))
    w.append(sp.expand((f5.nth(n)-prev)/2))
assert w[1]==5
# R2 gives g2=(5/2)f2+15/2; R3...R20 then recursively give the same w_i.
g=[sp.Integer(1),sp.Integer(5),(5*fc[2]+15)/2]
assert sp.expand(g[2]-w[2])==0
for n in range(3,21):
    g.append(sp.expand((f5.nth(n)-sum(g[i]*g[n-i] for i in range(1,n)))/2))
    assert sp.expand(g[n]-w[n])==0
W=sum(w[i]*z**i for i in range(21))
rows=sp.Poly(sp.expand(W**2-f**5),z)
q=sp.symbols('q21:28')
qmap={q[j-21]:w[j] for j in range(21,28)}
qval={q[j-21]:sp.Integer(0) for j in range(21,26)}
c=sp.Rational(1,2**52*3**13)
qval.update({q[5]:-c/2,q[6]:sp.Rational(23,32)*c})
# The two marked fibers have identical x=2 normalized data.
A0f=2**16*3**4; B0f=2**40*3**10; G0f=2**28*3**7
assert sp.Rational(G0f,B0f**2)==c
assert sp.Rational(1,2*2**3)+sp.Rational(14,2**2)==sp.Rational(57,16)
# C(a+2) makes f2 arbitrary; the corrected lambda=1 R2 row then fixes g2.
Cval=sp.expand(A0f*(fc[2]-sp.Rational(7,4)))
assert sp.expand(sp.Rational(7,4)+Cval/A0f-fc[2])==0
g2=(5*fc[2]+15)/2
assert sp.expand(2*g2+5**2-5*fc[2]-10*2**2)==0
# Exact omitted-tail identity for R_m, m<=27.
for m in range(21,28):
    tail=-2*sum(w[j]*w[m-j] for j in range(21,m+1))
    assert sp.expand(rows.nth(m)-tail)==0
# These seven rows are equivalent to q21..q25=0, q26=-c/2,q27=23c/32.
for m in range(21,26):
    formal=-2*sum(q[j-21]*({0:1,1:5}.get(m-j,sp.Symbol(f'w{m-j}'))) for j in range(21,m+1))
    # Earlier tail coefficients vanish inductively, leaving -2 q_m.
    assert sp.expand(formal.subs({q[j-21]:0 for j in range(21,m)})+2*q[m-21])==0
assert sp.expand((-2*q[5]).subs(qval)-c)==0
assert sp.expand((-2*q[6]-10*q[5]).subs(qval)-sp.Rational(57,16)*c)==0
# Exact differential compression. Let E=w-W, then L=2fW'-5f'W=-2fE'+5f'E.
L=sp.Poly(sp.expand(2*f*sp.diff(W,z)-5*sp.diff(f,z)*W),z)
assert L.degree()<=26
assert all(sp.expand(L.nth(n))==0 for n in range(20))
for n in range(20,27):
    expected=sum((7*i-2*(n+1))*fc[i]*q[n-i+1-21] for i in range(n-20+1))
    assert sp.expand(L.nth(n)-expected.subs(qmap))==0
assert sp.expand(L.nth(27))==0
assert all(sp.expand(L.nth(n))==0 for n in range(28,32))
# Under the seven R-row targets, L has exactly the displayed two coefficients.
for n in range(20,25):
    expected=sum((7*i-2*(n+1))*fc[i]*q[n-i+1-21] for i in range(n-20+1))
    assert sp.expand(expected.subs(qval))==0
expected25=sum((7*i-52)*fc[i]*q[25-i+1-21] for i in range(6))
expected26=sum((7*i-54)*fc[i]*q[26-i+1-21] for i in range(7))
assert sp.expand(expected25.subs(qval)-26*c)==0
assert sp.expand(expected26.subs(qval)-sp.Rational(131,16)*c)==0
# Independent square-root decomposition of high coefficients.
struct=sp.expand(sp.Rational(5,16)*D**3*sp.series(r**-1,z,0,13).removeO()
                 -sp.Rational(5,128)*D**4*sp.series(r**-3,z,0,8).removeO()
                 +sp.Rational(3,256)*D**5*sp.series(r**-5,z,0,3).removeO())
for m in range(21,28):
    assert sp.expand(struct.coeff(z,m)-w[m])==0
print('PASS: both marked x=2 fibers have the same c and G1/G0=57/16; C frees f2 and R2 fixes g2.')
print('PASS: R2 and R3-R20 force the same formal-power coefficients; R21-R27 map to w21..w27.')
print('PASS: those seven targets are equivalent to L=2fW\'-5f\'W=c*z^25*(26+131*z/16).')
print('PASS: independent r^2+D binomial expansion reproduces the high-tail coefficients.')
print('LIMIT: exact pointwise reduction only; no fiber solution/no-go or global-array conclusion.')
