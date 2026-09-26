import sympy as sp

s, a, delta, sigma, eta = sp.symbols("s a delta sigma eta", nonzero=True)
alpha, beta, gamma = sp.symbols("alpha beta gamma", nonzero=True)
# Independent source-filtered witness d=4,h=2,k=3; also test a=0 and a!=0.
d, h, k = 4, 2, 3
p, q = d*h, d*k
L = h*k-h-k
w = d*L+2
x = s-a
S = sigma*x**4*(x**2-delta**2)
Z = eta/(2*sigma*delta**2*x**3)
A0 = alpha*x**(2*p)*(x**2-delta**2)**(p//2)
B0 = beta*x**(2*q)*(x**2-delta**2)**(q//2)
G0 = gamma*x**(2*w)*(x**2-delta**2)**(w//2)
A1 = p*A0/x**2
B1 = q*B0/x**2
G1 = G0*(Z+(w/p)*(p/x**2))
lam = beta**h/alpha**k

def zero(expr):
    return sp.factor(sp.cancel(expr)) == 0

assert zero(2*S*sp.diff(Z, s)+sp.diff(S, s)*Z-eta)
assert zero(h*B0**(h-1)*B1-lam*k*A0**(k-1)*A1)
UP = sp.cancel(s**2*A1-p*A0)
UQ = sp.cancel(s**2*B1-q*B0)
UW = sp.cancel(s**2*G1-w*G0)
assert all(sp.denom(v).as_powers_dict().get(x, 0) <= 0 for v in (A1,B1,G1,UP,UQ,UW))
assert zero(A0*UW-(w/p)*G0*UP-s**2*A0*G0*Z)

# The marked-coordinate exceptional locus is exact: a=0 annihilates U_P,U_Q.
assert zero(UP.subs(a, 0)) and zero(UQ.subs(a, 0))
# At generic a, infinity degrees meet the stated caps; check a=1, delta=2.
subs = {a: 1, delta: 2, sigma: 1, eta: 5, alpha: 2, beta: 3, gamma: 7}
assert sp.Poly(UP.subs(subs), s).degree() <= 3*p-1
assert sp.Poly(UQ.subs(subs), s).degree() <= 3*q-1
assert sp.Poly(UW.subs(subs), s).degree() <= 3*w-1
assert sp.Poly(UP.subs(subs), s).degree() == 3*p-1
assert sp.Poly(UQ.subs(subs), s).degree() == 3*q-1
print("PASS: exact ODE, R1, polynomial first coefficients, M1, and both marked-position cases")
print("LIMIT: only d=4,h=2,k=3 is instantiated; no R2/J2, lower membership, endpoints, or full-array verdict")
