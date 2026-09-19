# R27 packet 13 — independent Luna Max review

19 September 2026. **CONDITIONAL PASS for the 27/30/24 calculation;
dependency closure OPEN.** This review audits the smallest q=3 polar-budget
calculation and its named first-band prerequisite. It does not promote the
graph node or close the inherited normalization dependency.

## Frozen inputs

The review used base commit
`17c39f05314e91ac08a9cf6064223054282dc894` (short `598aacb8`). The audited
file blobs are:

```text
17e6ab2ef22fc3ff0d8a3b8e81c8656336c08f21  13-q3-smallest-source-polar-budget.md
fddb648e55699e61ad09b4ee7287dafaea052ef5  check_q3_smallest_polar_budget.py
4dd78b67421dc1352a775deffad39d3988130464  11-q3-separable-first-band-submersion-obstruction.md
af16a291aebcf6d96fd563582d2502eb01fc2132  12-q3-r2-general-first-band-resultant.md
f0722a558270c49575a1c7edac2a44c680df248b  check_q3_separable_first_band.py
d4fd1b4baa3126d30673518fe66f2909629e40e2  check_q3_r2_general_first_band.py
```

The shared worktree contained a pre-existing modification to
`scripts/frozen-checks.yaml`; it was not changed by this review.

## Dependency matrix

| Component | Audit | Exact scope and residual |
|---|---|---|
| Literal packet reconstruction | PASS | Solving the rectangle cancellation equations gives exactly the displayed (A_0,B_0,C_0,D_0,E_0) family: 13 free coefficients and no omitted native bands. |
| Infinity point ([0:1:0]) | PASS, conditional on λ=(b_1+d_0\ne0) | (F=\tau^9f), (G=\tau^{12}g), with (f_0=4U(U^2-1)), (g_0=2(U^2-1)(3U^2-2)). The two local branches contribute order 9 each, giving projective intersection 27. |
| Infinity point ([1:0:0]) | PASS, conditional on squarefree (A_0) | The blow-up gives (P_y^h=s^5\Psi_u), (P_x^h=s^6(4\Psi-s\Psi_s)). The strict transforms (A_0') and (4A_0) are disjoint exactly when (A_0) is squarefree, so the local contribution is (5\cdot6=30). |
| Common-component branch | PASS | A common projective component cannot be the line at infinity because the leading polar forms are (4x^3y^6) and (6x^4y^5). Any other common component meets the affine chart and contradicts submersion. |
| Bezout accounting | PASS under the above hypotheses | Both gradient polars have degree 9 and only the two coordinate points occur at infinity. Hence (9\cdot9-27-30=24) affine critical length. |
| First-band prerequisite | PASS at its own author-proof scope, but not load-bearing here | Notes 11/12 exclude sources consisting only of the zeroth plus complete first transverse band. Note 13's full-band budget calculation does not logically require that exclusion. |

## Independent derivation

### Source-coordinate reconstruction

Start with a generic polynomial in the literal rectangle
([0,4]\times[0,6]), normalize the (x^4y^6) coefficient to one, and use

```text
x=t*Z,       y=t^(-2)*Z^(-1),       Z=1+t^4*W.
```

Equating all negative powers of (t) to zero, setting the (t^0) row to
(W^2), and requiring the (t^1) row to be independent of (W), gives

```text
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
A0=u^6+a5*u^5+a4*u^4+a3*u^3+a2*u^2+a1*u+a0,
B0=b0+b1*u+b2*u^2,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0-b2*u,
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2).
```

This is a reversible linear coefficient calculation once the terminal
normalization and nonzero first leakage are assumed. The leakage scalar is

```text
lambda=b1+d0 != 0.
```

### The 27 contribution

At ([0:1:0]), in the chart

```text
Phi(sigma,X)=sigma^10*P(X/sigma,1/sigma),
F=Phi_X,
G=10*Phi-sigma*Phi_sigma-X*Phi_X,
```

put (σ=τ^2), (X=τ^3U). Direct substitution gives

```text
F=tau^9*f(tau,U),       G=tau^12*g(tau,U),
f(0,U)=4*U*(U-1)*(U+1),
g(0,U)=2*(U-1)*(U+1)*(3*U^2-2).
```

The roots (U=\pm1) of (f(0,U)) are simple. The corresponding (f)-
branches satisfy (U=\pm1+O(\tau^6)); the first possible motion is order
6, but it can start later on a legal coefficient divisor. The combinations

```text
g-(epsilon/2)*f,       epsilon=+1,-1,
```

have a double zero in (U-\epsilon) at (τ=0), while their constant-on-
the-branch terms begin with (-\epsilon\lambda\tau^9/2). Thus each branch
contributes order 9 to (\mathrm{Res}_U(f,g)), giving order 18 in that
resultant.

The change (X=\tau^3U) subtracts (3\cdot3\cdot4=36) from the resultant
valuation, while the displayed factors contribute (9\cdot4+12\cdot3=72):

```text
ord_tau Res_X(F,G) = 72 - 36 + 18 = 54.
```

Since σ=τ², the local projective intersection is (54/2=27).

### The 30 contribution

At ([1:0:0]), use (x=1/s), (y=v/s), then blow up (v=su). The exact
pullbacks are

```text
P_y^h=s^5*Psi_u,
P_x^h=s^6*(4*Psi-s*Psi_s).
```

The exceptional strict transforms at (s=0) are (A_0'(u)) and (4A_0(u)).
Under (gcd(A_0,A_0')=1) they have no common exceptional point, so the
center contributes (5+6=30).

### Common components and affine accounting

The leading homogeneous form of (P) is (x^4y^6), so the leading forms of
the two degree-nine gradient polars are (4x^3y^6) and (6x^4y^5). Their
only common points on the line at infinity are ([0:1:0]) and ([1:0:0]).

If the homogenized gradient polars share a component, it cannot be the line at
infinity because neither leading polar vanishes identically there. Any other
component meets the affine chart, giving a common affine zero of (P_x,P_y),
which contradicts the Keller-component submersion condition. Otherwise
projective Bezout gives

```text
9*9 - 27 - 30 = 24.
```

Therefore the squarefree opposite-face branch has affine critical length 24,
and a critical-point-free source must lie on \mathrm{Disc}(A_0)=0.

## First missing bridge

The first dependency gap is the asserted “standard normalization” sending the
finite nonzero face root to α=1 and the terminal zeroth row to (A(W)=W^2).
The packet calculation is reversible once this normalization and
λ≠0 are granted, but note 13 does not provide the diagonal/source-target
scaling lemma showing that every source in the claimed passport reaches this
normal form. The named first-band exclusion does not supply that lemma; it is
logically context-only for the 27/30/24 calculation. This missing bridge must
be made explicit before promoting the dependency closure.

There is also a minor wording repair: “the root moves first at order τ⁶”
should read “the root moves at order at least τ⁶.” The 27 valuation remains
valid because the λ-dependent order-nine term is unchanged.

## Checker replay and exact scope

The following commands passed on the frozen tree:

```text
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
python3 research/r24-common-prefix/check_q3_separable_first_band.py
python3 research/r24-common-prefix/check_q3_r2_general_first_band.py
```

The checker replay is corroboration: it tests the symbolic leading system and
one exact squarefree sample, not the universal 27/30 calculation by itself.

The reviewed conclusion is therefore **conditional PASS** for the normalized
smallest (q=3,\ell=0,r=2) calculation under λ≠0, squarefree (A_0), and
submersion/common-component exclusion. The dependency closure is **OPEN**
until the normalization bridge is supplied and independently reviewed. The
result does not address repeated-root (A_0), (r>2), ℓ=1, the immersed
(g=1) endpoint, other passports/source cells, or unrestricted JC2.
