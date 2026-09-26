"""Bounded exact oracles for the endpoint theorem; not a full-array solver."""
import sympy as S

s, t, u, c = S.symbols("s t u c")
chi = s + s**3*t


def coeff(f, x, n):
    return S.Poly(S.expand(f), x).nth(n)


def h_rows(F, N):
    a = S.Poly(S.expand(F), t)
    return [S.expand(sum((-1)**(ell-j)*S.binomial(ell, j)
                        *u**(2*ell+j)*a.nth(ell).subs(s, 1/u)
                        for ell in range(j, N+1))) for j in range(N+1)]


def jet_lift(A, f, v, N):
    """Exact finite lift in source coordinates, with top A and bottom (f,v)."""
    Ap = S.Poly(A, s)
    F = f.subs(s, chi)
    F += sum(Ap.nth(m)*s**m*t**N for m in range(2*N+1))
    F += sum(Ap.nth(2*N+j)*chi**j*(s*s*t)**(N-j)
             for j in range(1, N))
    vstar = s**3*S.diff(f, s) + Ap.nth(3*N-1)*s**(N+1)
    delta = S.Poly(S.expand(v-vstar), s)
    assert delta.degree() <= N
    F += sum(delta.nth(m)*t*chi**m for m in range(N-1))
    F += delta.nth(N-1)*s*t*chi**(N-2)
    F += delta.nth(N)*s*s*t*chi**(N-2)
    return S.expand(F)


# Independent oracle: raw source expansion and literal chart H rows, not the
# construction's own coefficient constraints. One saturated and one lower case.
for N, A, f in [
    (3, (s-2)**9, s**3+2*s+1),
    (3, (s-2)**6, 2*s*s+s+1),
]:
    v = (N*coeff(A, s, 3*N)*s**(N+2)
         + ((N-1)*coeff(f, s, N-1)+coeff(A, s, 3*N-1))*s**(N+1)
         + 5*s**N-3*s+7)
    F = jet_lift(A, f, v, N)
    assert S.degree(F, t) == N
    assert S.expand(coeff(F, t, N)-A) == 0
    assert S.expand(F.subs(t, 0)-f) == 0
    assert S.expand(S.diff(F, t).subs(t, 0)-v) == 0
    H = h_rows(F, N)
    assert all(x.is_polynomial(u) for x in H)
    # Deliberately violate the forced top coefficient of the bottom endpoint.
    bad = F+s**N
    assert not all(x.is_polynomial(u) for x in h_rows(bad, N))
print("PASS: finite lifts, all literal H rows, and incompatible-jet mutations")


# Source-relevant saturated endpoint witness: d=3, h=2, k=3, p=6,q=9,w=5.
f = s**6+2*s**3+S.Rational(27,2)*s**2-S.Rational(27,2)*s-S.Rational(23,4)
g = (s**9+3*s**6+S.Rational(81,4)*s**5-S.Rational(81,4)*s**4
     -S.Rational(57,8)*s**3+S.Rational(81,4)*s**2
     +S.Rational(1539,32)*s-S.Rational(2333,16))
r = S.expand(g*g-f**3)
C = S.expand(2*f*S.diff(g,s)-3*g*S.diff(f,s))
assert S.expand(r+S.Rational(59049,1024)*(16*s**5-8*s**4+31*s**2+220*s-372)) == 0
assert S.expand(C-S.Rational(59049,64)*(13*s-7)) == 0
assert S.gcd(f,g) == 1
assert S.gcd(S.diff(f,s),S.diff(g,s)) == 1
assert all(S.gcd(a,S.diff(a,s)) == 1 for a in (f,g,r))
assert all(a.subs(s,S.Rational(7,13)) != 0 for a in (f,g,r))
assert S.expand(g*C-(f*S.diff(r,s)-3*r*S.diff(f,s))) == 0

U = -S.Rational(32,1121931)*(104*s**4+56*s**3+36*s**2+176*s+497)
V = -S.Rational(16,373977)*(104*s**7+56*s**6+36*s**5+280*s**4
                          +1255*s**3-288*s**2-310*s+551)
assert S.expand(S.diff(f,s)*V-U*S.diff(g,s)) == 1
P = S.expand(f.subs(s,chi)+t*U.subs(s,chi))
Q = S.expand(g.subs(s,chi)+t*V.subs(s,chi))
assert coeff(P,t,6) == s**18 and coeff(Q,t,9) == s**27
assert S.expand(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s)).subs(t,0) == 1
assert all(x.is_polynomial(u) for x in h_rows(P,6)+h_rows(Q,9))
W = S.Poly(S.expand(Q*Q-P**3), t)
assert W.degree() == 16
assert W.nth(16) == -S.Rational(2768896,419576389587)*s**42
assert S.expand(W.nth(0)-r) == 0
print("PASS: same-source leading profile, all H, endpoint J=1, linear C")
print("NEGATIVE CONTROL: that pair has deg_t(W)=16, required w=5")

# Full finite power and membership control, but zero Jacobian: the omitted
# nonzero forcing is independently detected. No unrelated controls are joined.
P0, Q0 = f.subs(s,chi), g.subs(s,chi)
assert S.expand(S.diff(P0,s)*S.diff(Q0,t)-S.diff(P0,t)*S.diff(Q0,s)) == 0
assert S.degree(S.expand(Q0**2-P0**3),t) == 5
assert coeff(S.expand(Q0**2-P0**3),t,5) == -S.Rational(59049,64)*s**15
print("ZERO-J CONTROL: complete power support w=5 and membership; J=0")
print("No finite check here establishes a universal full-array exclusion.")
