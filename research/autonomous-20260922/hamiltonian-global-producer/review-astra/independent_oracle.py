import sympy as s
x,y,z,t,u=s.symbols('x y z t u')
a=x+t*y*y
F=s.Matrix([a,y+t*a*a]); J=F.jacobian([x,y]); dp,dq=J.inv().columnspace()
def deriv(f,D): return sum(s.diff(f,v)*c for v,c in zip([x,y],D))
assert all(s.expand(deriv(dq[i],dp)-deriv(dp[i],dq))==0 for i in range(2))
for D in [dp,dq]:
    for f in [x,y]:
        for _ in range(6): f=s.expand(deriv(f,D))
        assert f==0
h=1+x*y
M=s.Matrix([(2*x-3*x*x*y-x**3*z)/2,y+3*x*h*h*z+3*x*y*y*(4+3*x*y),h**3*z+y*y*h*(4+3*x*y)])
Mt=M.subs({x:t*x,y:t*y,z:t*z},simultaneous=True).applyfunc(lambda f:s.cancel(f/t))
Jt=Mt.jacobian([x,y,z]); r=-s.Rational(4,27)
q=s.Matrix([1/(u*(3*u-2)),-3*r*t/u,r*(3*u-2)*(13+6*u-18*u*u)])
up=3*r*t*t/(u*(3*u-2)); qp=q.diff(t)+q.diff(u)*up
sub=dict(zip([x,y,z],q)); relation=27*u*u*(u-1)+4*t**3
res=Jt.subs(sub,simultaneous=True)*qp+Mt.diff(t).subs(sub,simultaneous=True)
def vanishes(f): return s.rem(s.cancel(f).as_numer_denom()[0],relation,t)==0
assert all(vanishes(f) for f in res)
assert not all(vanishes(f) for f in Jt.subs(sub,simultaneous=True)*(-qp)+Mt.diff(t).subs(sub,simultaneous=True))
# Linearized inverse transport implies cotangent conservation: with
# A'= -A Dv, (A^-T p)'=A^-T(Dv^T p+p')=0.
# Test this identity on a fully generic nonsymmetric jet, detecting transpose/sign errors.
A=s.Matrix([[1,2,0],[0,1,3],[0,0,1]])
B=s.Matrix([[2,3,5],[7,11,13],[17,19,23]])
p=s.Matrix([29,31,37]); Adot=-A*B; pdot=-B.T*p
res=-A.inv().T*Adot.T*A.inv().T*p+A.inv().T*pdot
assert res==s.zeros(3,1)
assert -A.inv().T*Adot.T*A.inv().T*p-A.inv().T*pdot!=s.zeros(3,1)
print('PASS: commuting LND generators; direct implicit-branch transport ODE and wrong-sign rejection; cotangent variational sign/transpose oracle')
