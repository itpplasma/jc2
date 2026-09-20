# A nonzero flat residue sector does not force projective rigidity

20 September 2026. Author: GPT-6 Astra Pro. **AUTHOR-PROOF with author exact replay; independent Luna mathematical and code review pending.** Novelty unresolved. This is a control for a proposed strategy, not a polynomial Keller map, an E closure, or an independent review.

Initial audit pin: `1a6b0728a050f916d48a5cfc541104ddf71c087d`. Pre-write refresh: `0b29f37d47a931aa0812acb6a8a42151d15ba253`; the comparison changes B0 and an E08 review, not the value-algebra transport definition used here. Scope is the finite value algebra in `research/frontier-parallel-20260920/C0/e-residue-transport-20260920/01-finite-order-transport-and-polynomialization.md`.

## 1. The proposed implication and its failure

The preceding chat recommended investigating

    K_flat != 0  =>  projectively constant branch/value configuration.

Without an ADDITIONAL original-source hypothesis this implication is false, even for an irreducible value polynomial whose affine curve has polynomial normalization, one place at infinity, and a singular finite point. A nonzero proper flat subspace must not be confused with flatness of the whole balanced residue space.

Work over k=C(t), and put

    Delta(t,T)=T^4+t*T^2-t^3,
    V=k[T]/(Delta), tau=Tr_(V/k),
    c=-Delta_t/Delta_T mod Delta,
    nabla=partial_t+c*partial_T,
    H=span_k{1,T,nabla T,nabla^2 T}, K_flat=H^perp.

The trace perpendicular is bilinear, not Hermitian. All calculations are over k; no exceptional finite parameter is discarded from a claimed source theorem.

The exact answer is

    c=T*(T^2+6*t^2+2*t)/(2*t^2*(1+4*t)),
    r=T^2+t/2,
    K_flat=k*r,
    nabla(r)=(1+6*t)/(t*(1+4*t))*r,
    tau(r^2)=t^2*(1+4*t) != 0.

Thus K_flat is nonzero and is connection-stable.

### Proof of the flat-sector calculation

The involution T -> -T preserves Delta. The derivation nabla preserves parity because c is odd. The elements T and c are independent: c has a nonzero T^3 coefficient. Therefore 1,T,c span the three-dimensional space consisting of constants and odd polynomials of degree at most three. This space is nabla-stable, so H has dimension three.

The roots of Delta are alpha,-alpha,beta,-beta with

    alpha^2+beta^2=-t, alpha^2*beta^2=-t^3.

Consequently tau(r)=0. Every odd polynomial times r has trace zero, proving r is in H^perp. Nondegeneracy of the separable field-trace pairing and dim(H)=3 give K_flat=k*r. Direct reduction modulo Delta gives the displayed connection coefficient and tau(r^2).

## 2. The value configuration really varies projectively

For an ordering alpha,-alpha,beta,-beta, choose the cross-ratio

    R=((alpha-beta)/(alpha+beta))^2.

Writing s=alpha*beta, so s^2=-t^3, gives

    R=(t+2*s)/(t-2*s),
    R+R^(-1)+2=4/(1+4*t).

The derivative of the last expression is -16/(1+4*t)^2, which is nonzero in k. Hence R is nonconstant in every splitting field with the uniquely extended d/dt. Permuting the four points replaces R by one of its usual invertible fractional transforms and cannot make it constant. The four-point configuration is not projectively constant.

This disproves the value-algebra-only implication, not a claim already proved for actual Keller sources.

## 3. This is not just a reducible or nonrational target trick

The curve Delta=0 has polynomial parametrization

    t=w^4-w^2, T=w^3-w, w=t/T in the function field.

Its function field is C(w). The rational map w -> t has degree four, and adjoining T recovers w, proving Delta is irreducible over C(t). The finite normalization is A1: w is integral by w^4-w^2-t=0. Its image has one place at infinity. At (t,T)=(0,0), w=0,1,-1 give three distinct branches; the tangent cone is t*(T-t)*(T+t). Also gcd(dt/dw,dT/dw)=1, so the parametrization is immersed.

These target properties do NOT provide a finite-normalizer/open-plane Keller realization. In particular we do not identify this target normalization with a missing SOURCE component or claim that any prescribed source residue vector has been realized. The example strengthens a diagnostic against target-only arguments while retaining that boundary.

## 4. What the correct next question is

Let W={r:tau(r)=tau(T*r)=0}. Here dim(W)=2 but dim(K_flat)=1. A nonzero flat sector is compatible with a nonflat complementary direction and with moving cross-ratios.

For the finite value algebra generally, the trace-compatible connection gives

    W is nabla-stable
      iff span_k{1,T} is nabla-stable
      iff c belongs to span_k{1,T}.

The proof differentiates the trace pairing; nabla(1)=0 and nabla(T)=c. This is an ALL-vectors condition. Existence of one flat vector is not enough.

Accordingly, a viable source argument must constrain the ACTUAL image of the pole-bounded source residue space inside W, or the nonflat quotient W/K_flat. If a separately established source-surjectivity theorem gives rho(F)=W, proving all its bounded reductions exist would imply W=K_flat and affine value motion. Neither source preservation nor those reductions are supplied by this control. No new generic-lift existence theorem is asserted.

## 5. Executed author replay and review obligations

An exact SymPy replay ran under Python 3.13.5 and SymPy 1.14.0. It checked the modular connection, rank three, all four trace pairings, stable-line equation, nonzero trace square, parametrization, derivative gcd, discriminant, and varying cross-ratio invariant. Output: `AUTHOR_EXACT_REPLAY_PASS`. This is self-replay, not independent certification or a repository gate.

The following compact standalone replay reconstructs the decisive algebra. A fresh reviewer must inspect both its specification and implementation; rerunning it alone does not certify the mathematics.

```python
import sympy as s
T, t, w = s.symbols('T t w')
K = s.QQ.frac_field(t)
D = s.Poly(T**4+t*T**2-t**3, T, domain=K)
def red(f):
    n, d = s.fraction(s.cancel(f))
    return (s.Poly(n,T,domain=K) *
            s.invert(s.Poly(d,T,domain=K),D)).rem(D).as_expr()
c = red(-s.diff(D.as_expr(),t)/s.diff(D.as_expr(),T))
def nabla(f):
    return red(s.diff(f,t)+c*s.diff(f,T))
def vec(f):
    p=s.Poly(red(f),T,domain=K)
    return s.Matrix([p.nth(i) for i in range(4)])
def trace(f):
    M=s.Matrix.hstack(*(vec(f*T**i) for i in range(4)))
    return s.factor(s.trace(M))
r=T**2+t/2
rows=[s.Integer(1),T,c,nabla(c)]
assert s.Matrix.hstack(*(vec(a) for a in rows)).rank()==3
assert [trace(a*r) for a in rows]==[0,0,0,0]
assert red(nabla(r)-(1+6*t)/(t*(1+4*t))*r)==0
assert trace(r*r)==t**2*(4*t+1)
p=w**4-w**2; q=w**3-w
assert s.expand(D.as_expr().subs({t:p,T:q},simultaneous=True))==0
assert s.cancel(p/q-w)==0
assert s.gcd(s.diff(p,w),s.diff(q,w))==1
assert s.factor(s.discriminant(D.as_expr(),T))==-16*t**7*(4*t+1)**2
s0=s.symbols('s0')
R=(t+2*s0)/(t-2*s0)
assert s.factor(R+1/R+2-4*t**2/(t**2-4*s0**2))==0
assert s.diff(4/(1+4*t),t)==-16/(1+4*t)**2
print('AUTHOR_EXACT_REPLAY_PASS: value-algebra control only')
```

The original longer executed script and JSON receipt are local audit artifacts, not a claimed repository check. Their SHA-256 values are respectively `143ad0b97e3e2e413b7fffa703da09fd179345476ff9c5ce1bb14a4fb95dbd83` and `30288e03e76c5f094ec697fdd8459a4865662942cdbd07dc59a888021b3d731c`. Those hashes do not identify the compact transcription above. No fresh independent reviewer, Lean build, or full gate ran. A local clone failed because github.com DNS resolution was unavailable; repository reads and writes use the GitHub connector.

Review priorities: field irreducibility and all conjugates; the distinction between a derivation and a k-linear map; invariant-subspace versus whole-space flatness; the cross-ratio identity; source/target curve distinction; and code reconstruction using a second trace calculation, not only the same multiplication-matrix routine. No graph status has been promoted.
