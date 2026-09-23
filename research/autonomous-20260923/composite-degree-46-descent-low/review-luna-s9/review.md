# Independent Luna review: first coefficient in the d=8, n=36 cell

**Verdict: INDEPENDENT-PASS-WITH-SCOPE** for the proposition that, for an
original-plane Keller pair in `C[f,u]` with
`J_(f,u)(P,Q)=k in C*`, `deg_u(P,Q)=(8,36)`, and
`lc_u(P)=alpha^2` for nonconstant `alpha in C[f]`, one has
`alpha | p7` when `P=alpha^2 u^8+p7 u^7+...`. The stated formulas for the
quartic approximate-root coefficients follow. No divisibility conclusion
for the next coefficient, no target-ring integrality, and no exclusion of
the remaining chart cell follows.

**First bad bridge: none found.** The argument is a genuine extension beyond
the reviewed coprime-degree root argument: it handles the non-coprime
(8,36) pair using `alpha=a^4` and the multiplicity of the section root in
the square leading face. It gives a new necessary coefficient condition,
but it does not advance the prior reviewed numerical degree floor toward
an inverse or source exclusion; the (32,144) chart degrees are not used.

## Frozen inputs

- Base: `5808ce0a0fff3be9221cfc5b51e5dbba77f22382` (matches checkout HEAD).
- Candidate SHA-256:
  `c896cd3f4414f6ce1e1dae8d91ca67ff63b261de3bf42424d09eabed4081dc98`
  (matches the frozen proof file).
- Candidate patch SHA-256:
  `94aab3179c0dfc52369a283ca68e85923d48345fa85a0906a77272f1d0ee1ce2`
  (matches `s9-candidate.patch`).
- Prior reviewed inputs read: `C_cop` review at
  `research/coord-20260922/bb7-c3-faber-prime-degree/review-luna/review.md`,
  and the d=8 refined degree-floor review at
  `research/autonomous-20260923/d8-g16-gghv-bound-low/review-luna/review.md`.

## Reconstruction of the decisive steps

After scaling `Q`, the leading coefficient relation from the top Jacobian
coefficient gives `lc_u(Q)=alpha^9`. With `a^4=alpha` and
`v=a u+b`, `b=p7/(8a^7)`, the polynomial `P` is monic and depressed of
degree eight in `v`; `J_(f,v)(P,Q)=k/a`. This is an auxiliary algebraic
coefficient-field change. The constants of the finite algebraic extension
of `C(f)` remain `C`.

The Faber expansion is applicable without a coprimality assumption: in the
formal branch `P(v(tau))=tau^8`, differentiation at fixed `tau` gives
`D Q=-(k/a)/P_v`, whose Laurent powers have strictly negative `tau` degree.
Thus every nonnegative coefficient is constant. Subtracting the matching
constant-coefficient Faber polynomials leaves a polynomial in `v` with only
negative degree at infinity, hence zero. The top coefficient is one by the
chosen normalization. This use of Faber expansion depends on the constant
Jacobian and original polynomial `Q`; it is not an assertion about a
P-only approximate root.

At a root `f=r` of `alpha`, write `x=f-r`, `eta=ord_x(a)=ord_x(alpha)/4`,
and let `mu=max_i(-ord_x(p_i)/i)` for the depressed coefficients. If all
`p_i` are regular, the Faber expansion makes the Jacobian regular, contrary
to `k/a`; hence `mu>0`. For `W=x^mu v`, the leading forms are
`x^(-8mu)g(W)` and `x^(-36mu)psi(W)`. The leading Jacobian coefficient is
proportional to `36g'psi-8gpsi'`. If this bracket is nonzero, comparison
with `k/a` makes it a nonzero constant. At every root of `g`, both `g'`
and `psi` are then nonzero.

The section `u=0` is crucial and is retained in the original plane:
there `v=b`. Polynomiality of `P(f,0)` first bounds the pole of `b` by
`mu`; its scaled leading value `b0` is a root of `g`. Polynomiality of
`Q(f,0)`, together with the Faber expansion and the strict weight drop of
all indices below 36, forces `psi(b0)=0`. This contradicts the nonzero
bracket case. Therefore the leading bracket vanishes and
`psi^8=c g^36`. Multiplicities and monicity give `g=h^2`, with `h` a monic
depressed quartic. For a root `b0` of `h` of multiplicity `ell`,
`ell` is in `{1,2,3}`: `ell=4` would imply `g=W^8`, excluded by `mu>0`.

The coefficient of `u^(2ell)` in the original polynomial `P` has leading
order `2ell*eta-(8-2ell)*mu` with nonzero leading scalar, since the root
multiplicity in `g` is exactly `ell`. Polynomiality makes that order
nonnegative, so `mu<=ell*eta/(4-ell)<=3eta`. Since
`p7=8a^7b` and `ord_x(b)>=-mu`,
`ord_x(p7)>=7eta-mu>=4eta=ord_x(alpha)` at every root of `alpha`.
This proves divisibility in `C[f]`.

Finally `T^2=P` through degree six gives
`t3=p7/(2alpha)` and
`t2=(4alpha^2 p6-p7^2)/(8alpha^3)`. Once `p7=alpha q`, this simplifies
to `t2=(4p6-q^2)/(8alpha)`, so polynomiality of `t2` is exactly the
remaining divisibility `alpha | (4p6-(p7/alpha)^2)`. No such divisibility
is proved here.

## Controls, scope, and consumer

The displayed `P_e` family checks the important limitation: it is an
original-plane polynomial, is nonsingular along `f=0`, satisfies the local
first-coefficient conclusion, and has a pole in `t2`; it supplies no mate
`Q` and therefore does not challenge the joint Keller proposition. Its
claimed divisor derivatives at `f=0` are `P_f=u^6` and `P_u=96u^5+1`,
which have no common zero. It correctly refutes only a P-only route from
these local conditions to the next coefficient.

The closest prior positive theorem is the reviewed `C_cop` root/section
argument. That theorem does not cover `gcd(8,36)>1`; here the vanishing
bracket yields a square face rather than the coprime theorem's impossible
single-root face, and the second coefficient extraction at multiplicity
`ell` supplies the new bound. The separate reviewed d=8 floor only says a
hypothetical chart pair can begin at total degrees `(32,144)`; those degrees
are not used in this proposition. The three-dimensional normalization
control has no carrier `C[f,u]`, no one-variable Faber expansion, and no
retained plane section `u=0`; the proof makes no inference about it.

Consumer: this can be applied to an actual original-plane Keller pair in
the exact `(d,n)=(8,36)` square-leading subcell to obtain
`alpha | p7` and polynomial `t3`. It does not produce `t2`, a polynomial
relation over `C[P,Q]`, a target automorphism, a chart producer, or an
exclusion. No source class is retired.
