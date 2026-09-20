# Independent Luna review: B0 potential membership and spectral source adapter

20 September 2026. **PASS WITH SCOPE.** Theorem 10, Theorem 11, the
gcd/content pullback lemmas, the four-identity inverse construction, and the
centering transport are correct under their displayed hypotheses. The earlier
shear-control typo is corrected in the frozen candidate below. The first
unsupported bridge is the native finite-orbit implication explicitly left open
by the packet. This review does not edit `PLAN.md`, the proof graph, or the
route ledger, and it does not promote B0 or JC2.

## Frozen inputs

```text
HEAD = origin/main = cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f
The candidate carries a staged worktree patch at this frozen base.
The full `HEAD`-to-worktree patch is frozen by the digest below.
```

| input | SHA-256 |
|---|---|
| `07-potential-membership-and-spectral-source-adapter.md` (final worktree bytes) | `37c8dae2dfd99d5e74ba45aeff6fc0e4db716d93024702106e31da284825be6c` |
| `01-extremal-cancellation-and-euler-rigidity.md` (native-source context) | `c1b744b25cb94d900aa07c5a62f6d101b5c481d1ca6b45295605d5d4f822e239` |
| `05-integration-and-luna-obligations.md` (scope context) | `81b3d69133193fccfd9f0ec9c82d03bc4b8a245c0cc34b50724abc843cf0a6fd` |
| `06-complete-source-target-degree-barrier.md` (consumer context) | `750fd5d645fafbdaa85a1a4853ca5e4122518115dd0c9110a192531134aa8be3` |

```text
git diff --no-ext-diff --binary -- B0/07-potential-membership-and-spectral-source-adapter.md | SHA-256
= 6ac0aeccd41d92684cabe84b384f75fff54021c3e9c695e75063e50aa320fca9
```

No checker is supplied with packet 07. I replayed the displayed identities,
including the author's corrected shear control, with the following exact local
control command (Python 3.14.6, SymPy 1.14.0):

```text
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY' ... PY
```

The script instantiated `r=2,s=3,N=4`, checked the defining potential and
Euler identities for `P=x,Q=y+x^N`, substituted the corrected target
potential into (5)--(8), checked the automorphism control, and checked the
finite lattice sample `2i+3j=5`. Replay output was:

```text
S_x=B_E: PASS
S_y=A_E-Cx: PASS
X(P)=rP: PASS
X(Q)=sQ: PASS
d(omega)=C dxdy: PASS
F(P,Q)=S: PASS
dK_Z=sigma_Z: PASS
dK_T=sigma_T: PASS
U(P,Q)=x: PASS
V(P,Q)=y: PASS
P(U,V)=Z: PASS
Q(U,V)=T: PASS
auto eta: PASS
auto b=Z: PASS
auto S_x: PASS
auto S_y: PASS
corrected shear gcd: Z
spectral weight 5 solutions: [(1, 1)]
REPLAY: PASS (final corrected note controls)
```

The replay checks finite identities only; it is not a proof of the universal
gcd lemma, formal inverse theorem, or native RNS implication.

## Reviewed hypotheses and algebra

The convention is `J(f,g)=f_x g_y-f_y g_x`, with `J(S,-)` the derivation
`-S_y partial_x+S_x partial_y`. Thus

```text
omega = rP dQ-sQ dP = B_E dx+A_E dy,
d omega = (r+s) dx wedge dy,
X = (r+s)x partial_x-J(S,-)=A_E partial_x-B_E partial_y.
```

The identities `X(P)=rP` and `X(Q)=sQ` follow directly from `J(P,Q)=1`.
Theorem 10 uses only `B=C[x,y]`, characteristic zero, `J(P,Q)=1`, and
positive integers `r,s`; it does not require a point over the target origin.

The evaluation map `C[Z,T] -> B` is injective: a minimal-degree kernel
polynomial has both evaluated first derivatives zero by the invertible source
Jacobian, and characteristic zero then forces it to be constant. For Lemma
10.1, a common irreducible source factor maps its source curve into the
finite common zero set of two coprime target polynomials. Irreducibility of
the curve makes that image one point, so the factor divides both `P-z` and
`Q-t`, hence divides `J(P,Q)`, a contradiction. Factoring the target gcd
then gives (4).

For Lemma 10.2, the pulled-back coefficient vector is obtained from
`(a(P,Q),b(P,Q))` by the source Jacobian matrix (or its transpose under the
row-vector convention). Its determinant is one, so the matrix and its
polynomial inverse preserve the generated coefficient ideal. Consequently
the source content is exactly `h(P,Q)` up to a scalar.

If `S=F(P,Q)`, (5) is the exact identity

```text
ev^*((-sT-F_Z)/C dZ + (rZ-F_T)/C dT) = x dy.
```

With `h=gcd(a,b)`, content gives `h(P,Q)=lambda x`. Dividing by this known
target gcd gives a polynomial one-form `sigma` with pullback `dy/lambda`.
Its exterior derivative pulls back to zero; injectivity of evaluation and
`dP wedge dQ=dx wedge dy` force `d sigma=0`. Polynomial exactness on the target
plane supplies `dK=sigma` and `K(P,Q)=y/lambda+c_0`. Therefore

```text
U=h/lambda,       V=lambda(K-c_0)
```

give `U(P,Q)=x,V(P,Q)=y`. Evaluating `P(U,V)-Z` and `Q(U,V)-T` at `(P,Q)`
and using evaluation injectivity gives the two right identities. No
surjectivity or generic-degree-one assumption is hidden in this step.

## Theorem 11 and centering

Theorem 11 has the essential additional hypothesis that an actual finite
source point `z_0` satisfies `P(z_0)=Q(z_0)=0`. The formal inverse theorem
then identifies the completed local ring with `C[[P,Q]]`. In that completion,

```text
X(P^i Q^j)=(ri+sj)P^i Q^j.
```

An exact polynomial annihilator `chi(X)f=0` therefore kills every coefficient
whose weight is not a root of `chi`. Positivity of `r,s` makes each equation
`ri+sj=lambda` finite, and the finite root set of `chi` leaves only finitely
many coefficients. Equality in the completed local ring is equality of the
source polynomials. The converse is the finite eigenmonomial expansion of a
target polynomial. Repeated roots of `chi` do not create generalized vectors
because this action is diagonal. No finite jet or approximate annihilator
would suffice.

For a general finite source point, the centering in the note is correct:

```text
P_bar=P-a, Q_bar=Q-b,
S_bar=S-r a Q+s b P  (up to a constant).
```

It preserves `C[P,Q]`, and the inverse is transported by the target
translation `(Z,T) -> (Z-a,T-b)`. The spectral criterion must be applied to
the freshly constructed `X_bar,S_bar`; the note correctly warns that RNS
translation can change the cancellation and potential exponents.

## Scope and first unsupported bridge

### Corrected control and its replay

The pre-review version of packet 07 had a wrong coefficient in the shear
control; the frozen candidate has corrected it. The frozen candidate also
contains the explicit note-06 inverse-source application described below. For
`P=x`, `Q=y+x^N`, the exact calculation is

```text
B_E=-s y+(rN-s)x^N,
S=-sxy+(rN-s)/(N+1) x^(N+1),
F(Z,T)=-sZT+N(r+s)/(N+1) Z^(N+1).
```

The corrected construction has `a=-N Z^N`, `b=Z`, `h=Z`,
`K=T-Z^N`, and returns `U=Z,V=T-Z^N`, the known inverse. The final replay
above checks these identities exactly.

### Consumer bridge (valid, but conditional)

Theorem 10 proves “`S in C[P,Q]` implies `(P,Q)` is an automorphism.” The
current candidate explicitly supplies the following derived use of note 06's
full left/right degree barrier. Under the RNS hypotheses, if `(P,Q)` were an
automorphism, take the polynomial source automorphism `Theta=(P,Q)^(-1)` and
target identity `Psi`. Note 06, Theorem 8 then gives

```text
2 = deg(id_1)+deg(id_2)
  >= (u deg Theta_1+v deg Theta_2)(r+s)
  >= (u+v)(r+s) > 2,
```

a contradiction. This is an exact derivation, not an additional hypothesis,
and is now present in the frozen candidate rather than merely implicit in
this review.
It requires the note 06 hypotheses `u,v>0`, `r,s>1`, and the literal RNS
rectangles; it should not be applied to the rational or non-Keller controls.

### First unresolved mathematical bridge

The first genuinely open implication is the one the packet itself records:

```text
bounded native RNS support equations
  => exact finite X_bar-orbit of the canonical S_bar
```

No bounded rectangle, finite generation of `B`, positivity of the local
spectrum, or arbitrarily deep compatible prefixes supplies this implication.
The source-native construction of `S` and its rectangle is also inherited
from the unreviewed author-proof packet 01, not established by this review.

## Verdict and scope

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: Theorems 10--11; evaluation injectivity; gcd preservation;
  one-form content; four polynomial inverse identities; centering and the
  exact formal spectral argument; supplied automorphism and shear controls.
FIRST BAD BRIDGE: none inside Theorems 10--11 or the inverse construction.
  The first unsupported B0 closure bridge is bounded native support equations
  => exact finite X_bar-orbit of canonical S_bar; the note-06 consumer is
  valid only under its displayed RNS hypotheses and the inverse application
  recorded above.
EVIDENCE: exact SymPy replay above; direct coefficient and completed-local
  derivations in this review.
REPLACEMENT ARGUMENT: the frozen source already contains the corrected shear
  formula; the note-06 inverse-source application is displayed above.
CONDITIONAL SUFFIX THAT SURVIVES: if native equations prove a finite orbit of
  centered S, Theorems 11 and 10 construct an explicit four-identity inverse;
  with the displayed RNS degree-barrier application this contradicts a
  nonautomorphic RNS counterexample.
UNNECESSARY DEPENDENCIES: no classification of polynomial actions, Luroth
  theorem, birational Keller theorem, or rational-control argument is used.
NON-CLAIMS: no proof of the finite-orbit condition; no arbitrary RNS/source
  adapter; no rational Keller coverage; no non-Keller control import; no JC2.
REOPENING CONDITION: supply an exact finite-orbit or independent support
  contradiction for native `S_bar`, with the source hypotheses and note-01
  adapter reviewed separately.
```

No PLAN, proof-graph, or route-ledger file was edited.
