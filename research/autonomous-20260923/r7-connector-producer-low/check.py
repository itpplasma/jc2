"""Exact polynomial control; topology remains a proof obligation in proof.md."""
import sympy as S

s, t = S.symbols('s t')
P = t*(t*t-1)**2
F = P+s*t
J = S.diff(F,t)
assert S.degree(F,t)==5 and S.Poly(F,t).LC()==1
crit_s = S.solve(J,s)[0]
crit_z = S.expand(F.subs(s,crit_s))
assert S.expand(J.subs(s,crit_s))==0
assert S.gcd(S.Poly(crit_s,t),S.Poly(crit_z,t)).monic().as_expr()==t*t-1
assert S.factor(F.subs(s,0))==t*(t-1)**2*(t+1)**2
assert J.subs({s:0,t:0})==1
velocities = [S.Matrix([S.diff(crit_s,t).subs(t,a),S.diff(crit_z,t).subs(t,a)]) for a in (1,-1)]
assert S.Matrix.hstack(*velocities).det()==128
assert [S.diff(P,t,2).subs(t,a) for a in (1,-1)]==[8,-8]
# Independent discriminant oracle: the two crossing critical values produce
# exactly a double vanishing at z=0 in the fibre s=0.
z=S.symbols('z')
disc=S.discriminant(F-z,t)
disc0=S.Poly(disc.subs(s,0),z)
assert min(k[0] for k,c in disc0.terms())==2
assert S.Poly(disc0.as_expr()/z**2,z).eval(0)!=0
def transverse_pair(xparam,zparam,a,b):
    if a==b or xparam.subs(t,a)!=xparam.subs(t,b) or zparam.subs(t,a)!=zparam.subs(t,b):
        return False
    v=[S.Matrix([S.diff(xparam,t).subs(t,c),S.diff(zparam,t).subs(t,c)]) for c in (a,b)]
    return S.Matrix.hstack(*v).det()!=0
assert transverse_pair(crit_s,crit_z,1,-1)
# Mutation identifies the two normalization preimages: it is no node.
assert not transverse_pair(crit_s,crit_z,1,1)
# A cusp has no pair of distinct normalization points over its singularity.
assert not transverse_pair(t**2,t**3,0,0)

identity=tuple(range(5))
plus=(1,0,2,3,4)
minus=(0,1,3,2,4)
def mul(a,b): return tuple(a[b[i]] for i in range(5))
H={identity,plus}
assert minus not in H
assert mul(plus,minus)==mul(minus,plus)
assert mul(plus,minus) not in H
assert {i for i in range(5) if plus[i]==i}=={2,3,4}
assert {i for i in range(5) if plus[i]==i and minus[i]==i}=={4}
print('PASS: degree-5 finite map, normalized nodal branch, independent discriminant, 2+2+1 local fibre, unacquired tube longitude')
