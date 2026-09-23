# Sanity check: simple-branched degree-3 covers of a ball branched over an A_{2k} cusp y^2=x^(2k+1).
# Method 1 (group): count transitive reps of the T(2,2k+1) knot group <a,b | (ab)^k a = b (ab)^k>
#   into S_3 with meridians a,b transpositions (Fox 3-colourings); existence iff 3 | 2k+1.
# Method 2 (algebra): for 2k+1=3j, Y_j={z^3-3x^j z+2y=0}: discriminant in z is prop. to y^2-x^(3j),
#   Y_j smooth (dF/dy=2), ramification curve Z = V(F, F_z) projects isomorphically to {z^2=x^j} (singular iff j>=2).
import itertools, sympy as sp
def mul(p,q): return tuple(p[q[i]] for i in range(3))
S3=list(itertools.permutations(range(3))); T=[p for p in S3 if sum(p[i]!=i for i in range(3))==2]
def pw(p,n):
    r=(0,1,2)
    for _ in range(n): r=mul(r,p)
    return r
ok=True
for k in range(1,11):
    n=0
    for a in T:
        for b in T:
            if a==b: continue
            ab=mul(a,b)
            if mul(pw(ab,k),a)==mul(b,pw(ab,k)): n+=1
    exists = n>0
    print(f"k={k} A_{2*k} cusp: #transposition pairs with a!=b = {n}; exists={exists}; 3|2k+1={((2*k+1)%3==0)}")
    ok &= (exists == ((2*k+1)%3==0))
x,y,z=sp.symbols('x y z')
for j in [1,3,5]:
    F=z**3-3*x**j*z+2*y
    D=sp.factor(sp.discriminant(F,z))
    ratio=sp.simplify(D/(y**2-x**(3*j)))
    Fz=sp.diff(F,z)
    G=sp.groebner([F,Fz],y,z,x,order='lex')
    elim=[g for g in G.exprs if not g.has(y)]
    print(f"j={j}: disc={D}; disc/(y^2-x^{3*j})={ratio}; dF/dy={sp.diff(F,y)}; Z eliminant (no y)={elim}")
    ok &= ratio.is_number and sp.diff(F,y)==2 and any(sp.expand(g-(z**2-x**j))==0 or sp.expand(g+(z**2-x**j))==0 for g in elim)
print("ALL OK" if ok else "FAIL")
