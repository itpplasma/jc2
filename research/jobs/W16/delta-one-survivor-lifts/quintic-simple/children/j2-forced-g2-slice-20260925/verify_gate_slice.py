#!/usr/bin/env python3
"""Exact corrected-J2 gate check for one admissible quintic-simple prefix."""
from pathlib import Path
import subprocess
import sys
import sympy as sp

s, u, z, v = sp.symbols("s u z v")
a, b = sp.Integer(2), sp.Integer(5)
d, h, k = 4, 3, 2
p, q = d*h, d*k
w = d*(h*k-h-k)+2
D = d*(h+k)-2
rho = (s-a)**5*(s-b)
A0, B0, G0 = rho**6, rho**4, rho**3
lam = sp.Integer(1)
assert (p,q,w,D) == (12,8,6,18)
assert (a,b) != (0,0) and a != b
assert D+2 == p+q and p*k == q*h and p*k-(p+q) == w-2

# The exact R2/top-cap sample already used in verify_qcap.py.
A1 = 12*(s-a)**15*(s-b)**3*s**16
K = 42*s**20 + 1260*s**19
A2 = sp.expand(sp.Rational(1,6)*A1**2/A0 + rho**2*K)
B1 = sp.cancel(sp.Rational(k,h)*rho**((q-p)//2)*A1)
B2 = sp.Rational(k,h)*K
R2 = sp.expand(h*B0**(h-1)*B2 + sp.binomial(h,2)*B0**(h-2)*B1**2
               - k*A0**(k-1)*A2 - sp.binomial(k,2)*A0**(k-2)*A1**2)
assert R2 == 0

# Independently rerun the source sample's exact P/Q top-cap and mutated-K
# behavioral control; this remains a prefix check, not an all-H verifier.
old = Path(__file__).resolve().parents[1]/'qcap-j2-20260925'/'verify_qcap.py'
run = subprocess.run([sys.executable,str(old)],text=True,capture_output=True,check=True)
assert 'R2 and literal H_' in run.stdout

# J1's forced nonsquare-root ODE correction; compute kappa directly from E1.
Z = (2*(s-a)+(b-a))/(27*(s-a)**4)
G1 = sp.cancel(sp.Rational(w,p)*rho**((w-p)//2)*A1 + G0*Z)
E1 = sp.expand((w-1)*sp.diff(A0,s)*G1 - p*A0*sp.diff(G1,s)
               + w*sp.diff(A1,s)*G0 - (p-1)*A1*sp.diff(G0,s))
kappa = sp.factor(E1/(h*B0**(h-1)))
assert kappa == -2
assert sp.expand(E1 - h*kappa*B0**(h-1)) == 0

# Behavioral oracle for the corrected factor: extract [z]B^(h-1) directly.
Bjet = B0 + B1*z + B2*z**2
rhs_direct = sp.expand(h*kappa*sp.expand(Bjet**(h-1)).coeff(z,1))
rhs_formula = sp.expand(h*(h-1)*kappa*B0**(h-2)*B1)
assert sp.expand(rhs_direct-rhs_formula) == 0
rhs_old = sp.expand(h*kappa*B0**(h-2)*B1)
assert sp.expand(rhs_direct-rhs_old-3*kappa*B0*B1) == 0
assert sp.expand(rhs_direct-rhs_old) != 0

N2 = sp.expand((w-1)*sp.diff(A1,s)*G1 - (p-1)*A1*sp.diff(G1,s)
               + w*sp.diff(A2,s)*G0 - (p-2)*A2*sp.diff(G0,s))
F2 = sp.factor(N2-rhs_direct)
assert sp.degree(F2,s) == 49

# Exact local valuation oracle at both marked roots.
def order_and_lead(root):
    X=sp.symbols('X')
    poly=sp.Poly(sp.expand(F2.subs(s,root+X)),X)
    order=min(i[0] for i,c in poly.terms() if c != 0)
    return order,poly.nth(order)
ord_a,lead_a=order_and_lead(a)
ord_b,lead_b=order_and_lead(b)
assert (ord_a,lead_a) == (14,sp.Integer(-208735410585600))
assert (ord_b,lead_b) == (2,sp.Integer(120271149091422557830810546875000))
need_a,need_b=5*p//2-1,p//2-1
assert (need_a,need_b)==(29,5)
assert ord_a < need_a and ord_b < need_b

# Check that the later power row really identifies G2 with the reversed
# coefficient at w-2. Use generic coefficient symbols as an independent oracle.
Ai=sp.symbols('A0:'+str(p+1)); Bj=sp.symbols('B0:'+str(q+1))
Ag=sum(Ai[i]*z**i for i in range(p+1))
Bg=sum(Bj[j]*z**j for j in range(q+1))
G2_forward=sp.expand(Bg**h-lam*Ag**k).coeff(z,D+2)
Arev=sum(Ai[i]*v**(p-i) for i in range(p+1))
Brev=sum(Bj[j]*v**(q-j) for j in range(q+1))
G2_reverse=sp.expand(Brev**h-lam*Arev**k).coeff(v,w-2)
assert sp.expand(G2_forward-G2_reverse)==0

# Uniform algebraic normal form: the displayed residual differs from M'+T*M
# by a scalar multiple of p+q+w-2-h*q, which vanishes in this profile.
P,W,H,Q=sp.symbols('P W H Q')
TT,aa,bb,ZZ=sp.symbols('T aa bb ZZ')
aap,bbp,ZZp=sp.symbols('aap bbp ZZp')
g1=W*aa/P+ZZ
g1p=W*aap/P+ZZp
Nnorm=(W-1)*(aap+P*TT*aa/2)*g1-(P-1)*aa*(g1p+W*TT*g1/2)\
      +W*(bbp+P*TT*bb/2)-(P-2)*bb*W*TT/2
# J1 says h*kappa*B0^(h-1)/(A0*G0)=-p*(Z'+T*Z/2); R1 says B1/B0=q*a1/p.
Fnorm=Nnorm+(H-1)*Q*aa*(ZZp+TT*ZZ/2)
M=W*bb+W*(W-P)/(2*P)*aa**2+(W-1)*aa*ZZ
Mp=W*bbp+W*(W-P)/P*aa*aap+(W-1)*(aap*ZZ+aa*ZZp)
assert sp.simplify(Fnorm-(Mp+TT*M) + aa*(TT*ZZ+2*ZZp)*(-H*Q+P+Q+W-2)/2) == 0
assert sp.simplify((P+Q+W-2-H*Q).subs({P:p,Q:q,W:w,H:h})) == 0

print('R2/top P-Q caps pass; J1 gives kappa=-2; direct [z]B^(h-1) gives corrected RHS;')
print(f'corrected F2 root orders are (a,b)=({ord_a},{ord_b}), below required ({need_a},{need_b});')
print('therefore no polynomial G2 can satisfy J2 for this exact prefix; high-row formula checked')
