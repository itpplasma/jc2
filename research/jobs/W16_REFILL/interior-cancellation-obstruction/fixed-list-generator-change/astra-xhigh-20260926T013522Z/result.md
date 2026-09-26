# Fixed-list cancellation is the existing derivation lattice

26 September 2026. **AUTHOR-LEVEL; independent Astra xhigh review required.**
Consumer: `W16_SCOPE_ASSEMBLY`. Mode: scoped no-go with exact transformation
law. Frozen starting HEAD: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Exact scope and delta

Keep one hypothetical actual polynomial Keller pair
`P,Q in S=C[x,y]`, `J(P,Q)=kappa != 0`, literal `R=C[P,Q]`,
`K0=Frac(R)`, `L=Frac(S)`, `mu=[L:K0]`, and the finite normalization
`R subset A subset S`. Keep the actual open `X=Spec(S) subset Y=Spec(A)`
and its complete nonempty boundary `union_i M_i`, with ideals `p_i`,
ramification indices `e_i`, and `b=intersection_i p_i`. The two derivations
are the reviewed lifts `delta_P,delta_Q`. No source or target coordinate
change, Kummer-field substitution, boundary deletion, or endpoint relaxation
is made below.

**New delta.** Any finite generating list of the *reduced boundary ideal*
tests extension of every target-frame derivation with coefficients in A.
Its full numerator congruence kernel is exactly the already reviewed module
`image(Der_C(A) -> A^2)`, and its scalar denominator-clearing ideal is exactly
the reviewed divisorial different. Moreover, after one finite stabilization,
elementary shears of a fixed-length list make the monic denominator's norm
quotient have arbitrarily large degree, without changing any missing-prime
valuation. The joint numerators have the exact compensating transformation.

Thus the invariant regularity part of this proposed mechanism is dominated
by the reviewed derivation-lattice result; raw norm degree is presentation
data. This is stronger than a compatible divisor ledger, but is not a new
source exclusion.

## 1. Boundary generators detect the entire regularity module

For any list `G=(g_1,...,g_m)` generating b, use its actual monic minimal
polynomials over K0, `F_alpha(T) in R[T]`, and put

```
D_G = product_alpha F'_alpha(g_alpha),
n_(alpha,epsilon) = D_G delta_epsilon(g_alpha) in A,
N_G = (n_(alpha,P),n_(alpha,Q) : all alpha) in A,
K_G = {(a,c) in A^2 : a n_(alpha,P)+c n_(alpha,Q) in D_G A for all alpha}.
```

Every factor in D_G is nonzero. Zero or constant redundant generators have
degree-one minimal polynomial and derivative one, so cause no exception.
Then the following are exact equalities, including at closed points:

```
K_G = G_A := {(a,c) in A^2 : (a delta_P+c delta_Q)(A) subset A},       (1)
(D_G A :_A N_G)
    = {h in A : h A^2 subset G_A}
    = intersection_i p_i^(e_i-1)
    = Fitt_0(Omega_(A/R))**.                                       (2)
```

Here `p_i^(n)` means the symbolic power `A intersect p_i^n A_(p_i)`;
exponent zero means A. In particular, (2) is not a claim that the ordinary
Fitting ideal equals its reflexive hull at quotient points.

Proof of (1). The forward test in the definition is equivalent to
`D(g_alpha) in A` for `D=a delta_P+c delta_Q`. At a boundary DVR O,
some g_alpha has order one, since `b O` is its maximal ideal. Use the
reviewed adapted completed frame `U=H(t,z), V=z`, obtained by a constant
invertible target recombination at this prime. In that frame

```
D = rho partial_t + beta partial_z,
rho = (alpha-H_z beta)/H_t,       alpha,beta in O,
g_alpha=t u,                     u a unit in O.
```

The derivatives `(g_alpha)_t` and `(g_alpha)_z` have orders zero and at
least one, respectively. Consequently
`rho = (D(g_alpha)-beta (g_alpha)_z)/(g_alpha)_t` is in O. Thus D
preserves the completed DVR, hence the original DVR. At every height-one
prime in X, D is already regular by the polynomial Keller frame and
`a,c in A subset S`. For every h in A, D(h) therefore belongs to all
height-one localizations of A; normality gives D(h) in A. The reverse
inclusion follows by applying a derivation of A to the g_alpha. This also
explains why no untested codimension-two extension obstruction remains in
this particular kernel.

Proof of (2). At a boundary prime, every lifted target derivative of an
element of O has order at least `1-e_i`, by the reviewed local frame.
For a valuation-one generator, the adapted derivative
`delta_U(g_alpha)=H_t^(-1)(g_alpha)_t` has order exactly `1-e_i`.
Since delta_U is a constant linear combination of delta_P and delta_Q,
the minimum order over all tested derivative values is exactly `1-e_i`.
The scalar h therefore clears them precisely when `v_i(h)>=e_i-1`.
At every retained prime the derivatives are regular and h is already in A.
Normality turns these necessary conditions into sufficiency for all
numerators. This proves the symbolic-power intersection; the reviewed
Fitting calculation identifies it with the final term of (2).

## 2. Exact list-change law and arbitrary inflation

For an elementary change, or any `U in GL_m(A)`, write `G'=UG` as column
vectors and recompute D_G' from the new minimal polynomials. In L^m,

```
n'_epsilon = (D_G'/D_G) U n_epsilon + D_G' (delta_epsilon U) G.       (3)
```

This is just the product rule. The correction term must be retained;
neither `D_G'/D_G in A` nor `delta_epsilon(U) in Mat_m(A)` is asserted.
Equations (1)-(2), rather than an invalid termwise integrality inference
in (3), prove invariance for arbitrary A-coefficient list changes.

There is a particularly sharp exact law even for R-coefficient shears.
Choose `g in b\R`, of minimal-polynomial degree d>=2. Such a g exists:
if mu=1, normality gives A=R, where the intersection b of height-one primes
is principal, contradicting the reviewed nonprincipality theorem. If
`b subset R`, choose nonzero r in b. Then `ar in b subset R` for every
a in A, forcing `A subset K0`, again mu=1. Thus b contains a non-target
element, whose degree is at least two since `A intersect K0=R`.

Adjoin g twice to the original list. Let B be the original list followed
by the first copy of g, and set

```
G_0=(B,g),       G_N=(B,a^N g),       a=P-lambda,       N>=1.
```

Choose lambda so the target line `a=0` is not any of the finitely many
boundary image curves. Thus `v_i(a)=0` for EVERY missing prime, including
unramified primes and primes with coincident images. For every N the list
G_N is obtained from G_0 by the single elementary shear adding
`(a^N-1)` times the retained copy of g to its duplicate. The list length
and generated ideal stay fixed throughout this family.

If F is the monic minimal polynomial of g, that of `a^N g` is exactly
`F_N(T)=a^(Nd) F(T/a^N) in R[T]`: it is monic, annihilates the element,
and is minimal since multiplication by a nonzero K0-scalar preserves the
generated field. Hence

```
F_N'(a^N g) = a^(N(d-1)) F'(g),
D_N = a^(N(d-1)) D_0,
N_(L/K0)(D_N)/delta_pi
    = a^(N mu(d-1)) [N_(L/K0)(D_0)/delta_pi].                       (4)
```

All monic factors are accounted for: those belonging to B stay unchanged.
The reviewed cross-prime result puts the bracketed nonzero quotient in R.
Its target total degree therefore increases by exactly `N mu(d-1)`, and
its order at the generic line at infinity decreases by that same number.
At every actual missing prime, the orders of D_N and D_0 are identical.
At every retained prime Z the exact change is
`N(d-1) v_Z(a)`. The nonconstant source polynomial P-lambda has a nonempty
zero fiber in X; it is reduced because dP never vanishes on the Keller
source. Thus there are actual interior zero components with arbitrarily
large added multiplicity, without altering the actual source or its boundary.

The corresponding joint numerator ideals satisfy the exact A-ideal law

```
N_(G_N) = a^(N(d-1)) (N_(G_0) + a^(N-1) D_0 g A),       N>=1.      (5)
```

Indeed, the old rows are multiplied by `a^(N(d-1))`, while the last
P-row, before that factor, is
`a^N D_0 delta_P(g) + N a^(N-1) D_0 g`; the last Q-row is
`a^N D_0 delta_Q(g)`. The retained g-row permits subtraction of the first
term, and the nonzero scalar N is a unit. In particular, all factors added
to the denominator have corresponding interior cancellation. Formula (5)
does not identify the raw numerator ideals with each other.

## 3. Controls, first gap, and next action

The two-prime hostile ledger and the target-infinity ledger remain compatible:
(2) recovers their allowed different orders, while (4) adds interior zeros
and the exact compensating infinity pole. Neither ledger is upgraded to an
actual source. The rational tame control `P=t^e,Q=z` verifies the shear
and monic-factor identities, but still fails the polynomial-source adapter
recorded in the reviewed derivation-lattice packet. The affine-plane-open
control with `R not subset A` is not used to infer (1) or (2).

An independent symbolic oracle eliminates t from `t^e=P` and
`T=(P-1)^N t`, differentiates directly, and checks the numerator correction
and the norm scalar. It also tests regular tangential and pole-bearing
normal derivations on valuation-one generators. It passed 43 exact checks
and rejected 12 deliberately omitted-correction or pole-bearing controls,
for e in {2,3,5}, N in {1,2,4}, plus an unramified control. This bounded
oracle checks identities, not universal source existence. Its compact
script is retained; the proofs above establish the uniform assertions.

**First gap.** Nothing places the constant target frame `(1,0),(0,1)` in
G_A, removes ramification, or constrains a canonically normalized numerator
presentation using the actual polynomial source. The freedom (4) rules out
any finite upper bound on the raw norm-quotient degree that depends only on
the unchanged source/boundary and is claimed for all generating lists,
even for a fixed length after stabilization. It does not rule out a bound
for a specified normalized/minimal list or a minimum over lists.

**Surviving conditional suffix.** Any independent same-source theorem that
forces the constant target frame into this congruence kernel forces
`e_i=1` for all i by (2), contradicting the reviewed nonempty-boundary
ramification result. The literal reciprocal-integrality consumer also
remains unchanged. No such producer is supplied here.

**Strongest next discriminator.** Retire generator manipulation and scalar
denominator colons as sources of extra regularity: they reconstruct the
already reviewed G_A and different. Before further computation, demand an
additional condition from the SAME polynomial P,Q that either places the
constant frame in G_A or supplies a justified normalization and a bound
not invariant under (4). A proposed bound must first survive (4)-(5), and
a proposed extension obstruction must be distinct from (1). This changes
the next action from changing lists to identifying that missing source
condition. The conclusions are uniform in all admitted q,e,beta profiles;
they transfer no q=1 coefficient theorem to q>1 and give no W16/JC2 closure.

Exact input and output digests and the frozen base are in `provenance.json`.
