# bn1 nodal identity system: exact checks (sympy). Run: timeout 120 python3 check.py
import random, sympy as sp
random.seed(20260923)
f, u, a, eta, kap, x, y = sp.symbols('f u a eta kappa x y')
PB = lambda A, B: sp.expand(sp.diff(A, f)*sp.diff(B, u) - sp.diff(A, u)*sp.diff(B, f))  # {A,B}=J_(f,u)
g = y**2 - x*(x + eta)**2
gX, gY = sp.diff(g, x), sp.diff(g, y)
ok = []
def rep(name, cond):
    ok.append(cond); print(('PASS ' if cond else 'FAIL ') + name)
def rnd(): return sp.Rational(random.randint(-9, 9), random.randint(1, 5))
# C1 signs of (I1),(I2) and key root, on a random NON-Keller pair with the nodal restriction
e0 = sp.Rational(-5, 3)
P = u**2 + f*sum(rnd()*f**i*u**j for i in range(3) for j in range(4))
Q = u**3 + e0*u + f*sum(rnd()*f**i*u**j for i in range(3) for j in range(5))
GF = sp.expand(g.subs({x: P, y: Q, eta: e0}, simultaneous=True))
H, r = sp.div(GF, f, f)
rep('C1a g(F) divisible by f', r == 0)
J = PB(P, Q)
rep('C1b (I1) H P_u + f{H,P} = -2 J Q', sp.expand(H*sp.diff(P, u) + f*PB(H, P) + 2*J*Q) == 0)
rep('C1c (I2) H Q_u + f{H,Q} = J g_X(P,Q)', sp.expand(H*sp.diff(Q, u) + f*PB(H, Q) - J*gX.subs({x: P, y: Q, eta: e0}, simultaneous=True)) == 0)
R = sp.expand(P**3 - Q**2 + 2*e0*P**2 + e0**2*P)
rep('C1d corrected key root R=P^3-Q^2+2eta P^2+eta^2 P = -f H', sp.expand(R + f*H) == 0)
rep('C1e J(P,R) = -2 J Q', sp.expand(PB(P, R) + 2*J*Q) == 0)
rep('C1f H(0,u) = -J(0,u)(u^2+eta)', sp.expand(H.subs(f, 0) + J.subs(f, 0)*(u**2 + e0)) == 0)
# C2 order-n structure: generic p_k,q_k (deg<=3 in u, symbolic coefficients), n=0,1,2
N = 3
cs = {}
def gen(name, k):
    c = sp.symbols(f'{name}{k}_0:4'); cs[(name, k)] = c
    return sum(c[j]*u**j for j in range(4))
p = [u**2] + [gen('p', k) for k in range(1, N + 1)]
q = [u**3 + eta*u] + [gen('q', k) for k in range(1, N + 1)]
Ps = sum(p[k]*f**k for k in range(N + 1)); Qs = sum(q[k]*f**k for k in range(N + 1))
Js = sp.expand(PB(Ps, Qs))
Gs = sp.expand(g.subs({x: Ps, y: Qs}, simultaneous=True))
for n in range(3):
    Jn = Js.coeff(f, n)
    lead = (n + 1)*((3*u**2 + eta)*p[n + 1] - 2*u*q[n + 1])
    rest = sp.expand(Jn - lead)
    top = set(cs[('p', n + 1)]) | set(cs[('q', n + 1)])
    rep(f'C2a order {n}: J_n = (n+1)[(3u^2+eta)p_(n+1) - 2u q_(n+1)] + (lower)', not (rest.free_symbols & top))
    hn = Gs.coeff(f, n + 1)
    restH = sp.expand(hn - (u**2 + eta)*(2*u*q[n + 1] - (3*u**2 + eta)*p[n + 1]))
    rep(f'C2b order {n}: h_n = (u^2+eta)[2u q_(n+1) - (3u^2+eta) p_(n+1)] + (lower)', not (restH.free_symbols & top))
# C2c solvability: gcd(3u^2+eta,2u)=1 and the constant-p normal form solves any rho
rho = sum(rnd()*u**j for j in range(6)); e1 = sp.Rational(7, 2)
p1 = rho.subs(u, 0)/e1; q1 = sp.cancel(((3*u**2 + e1)*p1 - rho)/(2*u))
rep('C2c constant-p solution of (3u^2+eta)p-2uq=rho is polynomial', q1.is_polynomial(u) and sp.expand((3*u**2+e1)*p1-2*u*q1-rho)==0)
# C3 the formal normal form F0 = G(a(f),u): G(a,u)=(u^2+a, u^3+(eta+3a/2)u), kappa f = eta a + 3a^2/4
G1, G2 = u**2 + a, u**3 + (eta + sp.Rational(3, 2)*a)*u
JG = sp.expand(sp.diff(G1, a)*sp.diff(G2, u) - sp.diff(G1, u)*sp.diff(G2, a))
rep('C3a J_(a,u) G = eta + 3a/2', sp.expand(JG - eta - sp.Rational(3, 2)*a) == 0)
rep('C3b J_(f,u) F0 = kappa (da/df = kappa/(eta+3a/2))', sp.simplify(JG*kap/(eta + sp.Rational(3, 2)*a) - kap) == 0)
# C4 H0 of F0: g(F0)/f = -kappa(u^2+eta+phi), phi = a(4a+5eta)/(3a+4eta); C[f] in C(a) = invariants of a -> -4eta/3 - a
H0 = sp.cancel(g.subs({x: G1, y: G2}, simultaneous=True)*4*kap/(a*(3*a + 4*eta)))
phi = a*(4*a + 5*eta)/(3*a + 4*eta)
rep('C4a H0 = -kappa(u^2 + eta + phi(a))', sp.simplify(H0 + kap*(u**2 + eta + phi)) == 0)
rep('C4b u^2-coefficient of H0 is -kappa (in C[f]); u^0 coefficient phi is deck-noninvariant, so not in C(f)',
    sp.simplify(phi.subs(a, -sp.Rational(4, 3)*eta - a) - phi) != 0)
rep('C4c phi has a pole on the other sheet a=-4eta/3 of f=0, so phi(f) is not in C[f]', sp.limit(1/phi, a, -sp.Rational(4, 3)*eta) == 0)
# C5 formal uniqueness (Newton): random formal Keller extension built by the order-n recursion lies in F0 o sigma
NN, ev, kv = 4, sp.Rational(-3, 2), sp.Rational(5, 7)
def tr(e, n=NN): e = sp.expand(e); return sum(e.coeff(f, k)*f**k for k in range(n + 1))
pp, qq = [u**2], [u**3 + ev*u]
for n in range(NN):
    Pt = sum(pp[k]*f**k for k in range(n + 1)) ; Qt = sum(qq[k]*f**k for k in range(n + 1))
    Jn = sp.expand(PB(Pt, Qt)).coeff(f, n)
    rho = sp.expand(((kv if n == 0 else 0) - Jn)/(n + 1))
    ph = sum(rnd()*u**j for j in range(3))
    p1 = rho.subs(u, 0)/ev; q1 = sp.cancel(((3*u**2 + ev)*p1 - rho)/(2*u))
    pp.append(sp.expand(p1 + 2*u*ph)); qq.append(sp.expand(q1 + (3*u**2 + ev)*ph))
Pr = sum(pp[k]*f**k for k in range(NN + 1)); Qr = sum(qq[k]*f**k for k in range(NN + 1))
rep('C5a random recursion output is Keller mod f^N', tr(PB(Pr, Qr) - kv, NN - 1) == 0)
A = 0
for _ in range(NN + 1): A = tr(kv*f/ev - sp.Rational(3, 4)*A**2/ev)   # kappa f = eta a + 3a^2/4
Ap = sp.diff(A, f)
F0 = lambda sf, su: (tr(su**2 + A.subs(f, sf)), tr(su**3 + (ev + sp.Rational(3, 2)*A.subs(f, sf))*su))
sf, su = f, u
for _ in range(NN + 2):
    X0, Y0 = F0(sf, su); dx, dy = tr(Pr - X0), tr(Qr - Y0)
    a11 = tr(Ap.subs(f, sf)); a12 = 2*su; a21 = tr(sp.Rational(3, 2)*Ap.subs(f, sf)*su); a22 = tr(3*su**2 + ev + sp.Rational(3, 2)*A.subs(f, sf))
    sf, su = tr(sf + (a22*dx - a12*dy)/kv), tr(su + (-a21*dx + a11*dy)/kv)
X0, Y0 = F0(sf, su)
rep('C5b F = F0 o sigma mod f^(N+1)', tr(Pr - X0) == 0 and tr(Qr - Y0) == 0)
rep('C5c sigma = id mod f and sigma(f) in f^2-perturbation, coefficients in Q[u]', sp.expand(sf - f).coeff(f, 0) == 0 and sp.expand(sf - f).coeff(f, 1) == 0 and sp.expand(su - u).coeff(f, 0) == 0 and sp.expand(sf).is_polynomial(u, f))
rep('C5d J(sigma) = 1 mod f^N', tr(PB(sf, su) - 1, NN - 1) == 0)
# C6 the lift cubic Phi(T)=T^3-(2eta+3x)T+2y: G = {Phi(u)=0, a=x-u^2}; disc = 108((x+2eta/3)^3-y^2); formal root T=u on L0
T = sp.symbols('T'); Phi = T**3 - (2*eta + 3*x)*T + 2*y
rep('C6a Phi(u)=0 on G(a,u)', sp.expand(Phi.subs({x: G1, y: G2}).subs(T, u)) == 0)
rep('C6b disc_T Phi = 108((x+2eta/3)^3 - y^2) (cusp Delta)', sp.expand(sp.discriminant(Phi, T) - 108*((x + 2*eta/3)**3 - y**2)) == 0)
rep('C6c Phi(u)=0 and Phi_T(u)=-2eta on L0 (Hensel root T=u mod f)', sp.expand(Phi.subs({x: u**2, y: u**3 + eta*u, T: u})) == 0 and sp.expand(sp.diff(Phi, T).subs({x: u**2, T: u}) + 2*eta) == 0)
rep('C6d fold image: G(-2eta/3,u) lies on Delta', sp.expand(((x + 2*eta/3)**3 - y**2).subs({x: G1, y: G2}).subs(a, -2*eta/3)) == 0)
print('SUMMARY', sum(ok), 'PASS of', len(ok))
