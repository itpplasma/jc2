# A1: source-area residues beyond the oversized-root time-form filter

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. **NOVELTY-UNRESOLVED.**
Frozen start and dependency base: `c4ddf3fadd5efce67cf9d5104198c138783e484b`.
Pre-write main: `9b5eb29b08ef2eecbf51b024f8115d09451912c4`; its only
changes are a separate connection-lane packet, with no changed A1 dependency.

## 1. Result, carrier, and the exact limit

The original carrier is `S=C[x,y]`, not a Laurent replacement plane. For
`P in S` and every integer `n>=0`, define the polynomial one-form

    alpha_n = W_n(x,y) dx,
    W_n(x,y) = integral from 0 to y of P(x,v)^n dv.

The integral means coefficientwise polynomial integration in characteristic
zero. In particular `alpha_0=y dx` and

    d alpha_n = -P^n dx wedge dy.                         (1)

**Theorem AM.** If `Q in S` and `Jac(P,Q)=kappa in C*`, then `alpha_n`
restricts to an exact rational differential on every smooth geometric
generic component of `P=T`, for every `n>=0`. Its pullback to every finite
normalized cover has zero residue at every complete-curve point.

This gives a source-polynomial obstruction that is stronger than merely
asking for a rational primitive of `dx/P_y`. It applies inside the exact
A1 source before any W16 change of chart. A nonzero residue at even one
point and one adaptively chosen n contradicts the original polynomial mate.
It is NOT an assertion that such a residue exists for every hypothetical
A1 source, and it is NOT integrality of u over literal C[A,B].

**Theorem SC (sharp all-degree control).** Let `k>=1` and let `h in C[z]`
be squarefree, of degree `a>=2`, with `h(0)!=0`. On the original plane put

    z=s^k t,   P=s h(z),
    I(z)=integral from 0 to z of h(w)^(k-1) dw,
    Qrat=I(z)/P^k.                                      (2)

Then P is a polynomial submersion and `Jac(P,Qrat)=1`. On its complete
geometric generic fibre every area moment `alpha_n`, `0<=n<k-1`, is exact,
but `alpha_(k-1)` has a nonzero residue. Consequently P has no polynomial
Jacobian mate of ANY degree. The rational-mate denominator has pole order
exactly k on at least one component of P=0.

Thus no fixed finite prefix of these source-area moments is a sufficient
polynomial-mate test without a pole-order bound. Unlike a finite search,
this assertion covers arbitrarily large k. A rational mate and exactness
of alpha_0 alone do not suffice once k>=2.

This family is a hostile control and a calibration, not a new class of
Keller exclusions: `P(s,0)=s h(0)` already meets the reviewed injective-line
consumer. No stricter novelty or enlargement of known Keller classes is
claimed. Its value here is an exact, unbounded detection-depth theorem
inside the oversized-root residual, including genuinely rational mates.

## 2. Proof of AM, without a target-linear retraction

Consider on the WHOLE original plane

    beta_n = alpha_n + P^(n+1) dQ/(kappa*(n+1)).          (3)

Equations (1) and `dP wedge dQ=kappa dx wedge dy` give `d beta_n=0`.
Every closed polynomial one-form `A dx+B dy` on A2 has a polynomial
primitive: integrate A in x, then correct the resulting discrepancy in B
by a polynomial in y. Therefore `beta_n=dH_n` with `H_n in S`.
On `P=T` this yields the explicit identity

    alpha_n = d(H_n - T^(n+1) Q/(kappa*(n+1))).          (4)

This is source exactness, not a claim that H_n belongs to C[P,Q]. A rational
function on a smooth complete curve has an exact differential with zero
residues. Pullback preserves exactness, including under ramification.
Nothing is inferred from a finite list of moments or from a normalizer's
smoothness. The same proof works componentwise if the geometric generic
fibre is disconnected.

The test is invariant under changing the polynomial primitive in (1):
two choices differ by a closed polynomial form, hence by a polynomial
exact form. A determinant-one linear source change also preserves the
residues, since its pulled-back primitive has the same exterior derivative.
No rational coordinate change is being promoted to a source automorphism.

## 3. Proof of SC: nonsingularity and the actual rational mate

Using the original variables s,t, differentiation gives

    P_s = h(z)+k z h'(z),    P_t=s^(k+1) h'(z).

At s=0 the first derivative is h(0), which is nonzero. At s!=0, simultaneous
vanishing would require h'=h=0, excluded by squarefreeness. Thus P is a
submersion at every affine source point.

Further,

    Jac(P,z)=s^k h(z)=P s^(k-1).

Since `I'=h^(k-1)` and `Jac(P,P)=0`, the chain and quotient rules give

    Jac(P,I(z)/P^k)
       = h(z)^(k-1) P s^(k-1)/P^k = 1.                  (5)

This is an identity in C(s,t); Qrat is not called polynomial.

On the generic fibre P=T, the SAME source functions have the rational
parametrization

    s=T/h(z),   t=z h(z)^k/T^k.                         (6)

Its inverse parameter is the original `z=s^k t`. Hence the complete generic
curve is P1 over an algebraic closure of C(T). These maps prove the carrier
identification; they are not assumed to be global plane isomorphisms.

## 4. Direct calculation of every tested source primitive

Set

    J_n(z)=integral from 0 to z of h(w)^n dw.

Integrating in the original variable t at fixed s gives exactly

    W_n(s,t)=s^(n-k) J_n(s^k t).                         (7)

Although written with a possibly negative power of s, the expression is
polynomial: every monomial of J_n has positive z-degree, and its substitution
has s-exponent `n+k*(degree_z-1)>=0`. Applying the exact map (6) gives

    alpha_n = -T^(n-k+1) h'(z) h(z)^(k-n-2) J_n(z) dz.  (8)

For `n<=k-2` this is a polynomial differential in z, so its rational primitive
is a polynomial in z. There are no omitted residues at infinity.
For `n=k-1`, (8) becomes

    alpha_(k-1) = -h'(z) I(z)/h(z) dz.                  (9)

At a simple root rho of h its residue is exactly `-I(rho)`.
At least one such value is nonzero. Otherwise h divides I. Since
`I'=h^(k-1)`, at every root rho the zero of I would have order at least k.
Squarefreeness would imply `h^k | I`, whereas

    deg I=a*(k-1)+1 < a*k=deg(h^k)     because a>=2.

This is impossible. Equation (9) therefore contradicts AM for every possible
polynomial mate, with no bound on its degree. It also proves that the rational
mate in (2) has an actual pole: near a root with I(rho)!=0,
`Qrat=I(rho) P^(-k)+regular`, since I-I(rho) vanishes to order k in z-rho.

The nonzero residue is on the actual complete source curve. It is not a
residue of a surrogate finite surface and it is not a numerical moment.

For the explicit subfamily `h=1+z^a`, every root rho satisfies

    I(rho)=rho*C_(a,k),
    C_(a,k)=sum_(j=0)^(k-1) (-1)^j binom(k-1,j)/(a*j+1)
           =product_(j=1)^(k-1) (a*j)/(a*j+1) !=0.       (10)

The empty product at k=1 is one. The product identity follows, for example,
by integrating `(1-v^a)^(k-1)` from 0 to 1 and applying integration by parts
recursively. Thus the first nonzero residue occurs at precisely the stated
moment index, not just at some unknown later index.

## 5. Exact relation to A1's oversized-root residual

For `h=1+z^a`, P is `s+s^(ka+1)t^a`. Make the legitimate linear source
change `x=s+t,y=t` and a nonzero constant rescaling to make P monic in y.
Its total and y-degree are

    d=(k+1)*a+1.

With the outer weight eta=q=1, its normalized first polynomial has the
same root multiplicities as

    f(Z)=Z^a (Z-1)^(ka+1).                              (11)

The root ka+1 is strictly greater than d/2 for EVERY k>=1. The reviewed
ST bound therefore does not exclude this family; indeed its time form
has the rational primitive Qrat on the generic fibre. The area residue
in (9) supplies additional polynomial-source information, not another
application of ST.

There is also a polynomial, nonconstant-boundary first-output chart. Choose
rho with rho^a=-1 and use, in the linear source frame just specified,

    x=u^(-1),  y=rho*u^k+u^(k+1)c,
    q=1, n=k+1, e=k, beta(w)=-rho*w.                    (12)

The full pullback P is polynomial and has boundary `a*rho^(a-1)c`, before
any target rescaling. To see polynomiality, put
`s=u^(-1)-y=u^(-1)(1-u*y)` and note

    s^k y=(1-u*y)^k*(rho+u*c).

The expression `1+(s^k y)^a` is a polynomial divisible by u, and its u-linear
coefficient is `a*rho^(a-1)c`; `u*y` begins at order k+1>=2. Multiplication
by `u^(-1)(1-u*y)` proves the claim exactly, without truncating the pullback.
The source-chart determinant in order (c,u) is `u^(k-1)`.
For rational arithmetic replay use h=1-z^a and rho=1, which gives boundary
`-a*c` instead and has the same multiplicities and argument.

This verifies a first-output entrance, the source relation n=q+e, and the
strict-majority root. It does NOT provide a polynomial second output, a
Keller map, or an actual missing prime in its finite normalizer. Those
unavailable hypotheses are precisely not supplied by this control.

## 6. What remains open and how to use this result

The actual A1 source already has a polynomial Q. AM therefore supplies an
infinite family of zero-residue conditions on that SAME source. To close A1
by this mechanism one must prove that its remaining source geometry forces
a nonzero residue of at least one alpha_n, with an all-degree argument and
all corrections retained. No such universal producer is established here.
The sharp control shows why a fixed n cutoff cannot be substituted.

This packet preserves the reviewed common-face/ST results and their
oversized-root residual. It changes no authoritative proof-graph status,
PLAN allocation, previous review, or claimed target-ring inclusion. A fresh
review must separately check the new theorem and any future actual-source
application. Self-checks do not constitute independent review.

## 7. Replays and literature scope

`python3 check_exact.py` passed **247** exact identity, primitive, residue,
source-adapter and mutation checks in this session. SymPy works over QQ and
symbolic rational-function fields. A behavioral oracle computes W_n in the
original s,t variables and pulls it back, then independently recovers all
simple-root residues by modular inversion. It is compared with (8)-(9).
Actual rational Jacobians, a polynomial-automorphism positive control,
deliberately mutated mates, the triangular residue decoder used by the
continuation, and the whole first-output pullback are also checked.

SHA-256 of the executed `check_exact.py`:
`534c12cc120c4f8e697f78b48d9e659613eb2a7c7bdd4fa3cee57487a0c8d57b`.
The finite replay supports the displayed examples and identities; the
all-degree statements are the paper proofs above, not an extrapolation.

Source-pinned repo dependencies read: W16-DEGREE-COVERAGE/02-result.md and
its retained (8,12) control; A1-face-time-source-dd6f65e5/proof-1.md,
proof-2.md and the independent ST and actual-adapter reviews; current PLAN,
strategy, target, AGENTS and mathematical carrier contract. These are under
`research/frontier-prompts-20260922/` and `research/route-A-20260922/` as in
PLAN. The source-polynomial de Rham distinction is recorded by the current
route ledger; no target-linear projection is asserted.

Primary literature comparison located: Bustinduy, Giraldo and
Mucino-Raymundo, *Jacobian mates for non-singular polynomial maps in C^n
with one-dimensional fibers*, Journal of Singularities 9 (2014), 27-42,
DOI 10.5427/jsing.2014.9b. Its publisher abstract gives a time-form exactness
theorem with irreducibility and infinity hypotheses. Read depth here is
publisher abstract, not a full-proof audit; it is background, not an imported
lemma or a priority clearance. Classical polynomial Poincare exactness and
complete-curve residues are proved/used explicitly above. No novelty claim
is inferred from failure to find the exact moment formulation online.

The two-dimensional step is the residue of a one-form on a complete curve
fibre. The repository's three-dimensional control has surface fibres, so
this argument does not assert inversion for that control.
