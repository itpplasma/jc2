# Y2 note 02: independent polynomialization/Kummer review

20 September 2026. **PASS WITH SCOPE; conditional promotion only.** This is
a fresh Luna Max audit of
`02-polynomialization-kummer-and-boundary-points.md`. It is not a JC2 proof,
not an independent proof of the generic boundary normal form, and not a
promotion of notes 03--04 or the simultaneous missing-sheet budget.

## Frozen inputs and hashes

The observed repository head was

    main@410d3b846b9e9d38734f6f3e9d660fad41cc25af.

The worktree was clean at review start. No PLAN, proof-graph, route-ledger,
or frozen-registry file was edited. Input hashes were:

| input | SHA-256 |
|---|---|
| `02-polynomialization-kummer-and-boundary-points.md` | `3f1f4217099555723e7c13169daae01534d2b783055e0b05c37f4fad0e20edde` |
| `frontier-essential-jets-20260920/README.md` | `e61ad57a7e392bec44ac8d0d741876db95667a21e81a664a42162b7cf2109f08` |
| `frontier-essential-jets-20260920/graph-additions.yaml` | `632d2291ad6fec3edc69ed3f9a1635b1e41d3f9abbf5d470947f5f69cb7aeaa3` |
| reviewed boundary note | `2ce5dc6d1ce3ceace3cbec4c952b3490c94738fa33aa5da2e86f81009b2b978a` |
| Y2 boundary review 163 | `d46b10b8e6bf67b00216f0534608ae237142f0a170885bd09238e5940b5b8129` |

No checker or replay receipt is supplied by note 02. The author note itself
correctly states that no CAS or independent review was run.

## Review of the Kummer arithmetic

Assume the displayed algebraic chart, not merely a formal symbol:

    x=z^(-m),  y=phi(z)+z^M w,  M=m+e,

with the selected extension valuation `ord_z` and with `z` an actual local
uniformizer over the normalized divisor. Then the field calculation is sound.
`L'=C(z,w)` and `L'/L` has degree `m`: the `x`-adic valuation of `1/x` is
`-1`, so `T^m-1/x` is irreducible. The automorphism formula

    z -> zeta z,
    w -> zeta^(-M) [w+(phi(z)-phi(zeta z))/z^M]

is correct. A non-invariant supported coefficient of `phi` creates a strictly
negative `z`-order in the bracket, so exactly `mu_g`, with
`g=gcd(m,{r:c_r!=0})`, preserves the selected valuation. Its residue action
has kernel `mu_d`, `d=gcd(g,M)=gcd(m,e,{r:c_r!=0})`, giving residue field
`C(w^(g/d))`. If `z` is genuinely a uniformizer for the normalized E-value,
the restricted value group is already `Z`, hence `d=1` and
`k(E)=C(w^g)`. Zero and negative exponents cause no additional issue when
the gcd is taken using absolute values.

I ran independent finite arithmetic spot checks for
`(m,e,J)=(2,1,{-1}),(4,3,{2}),(6,5,{2,4}),(6,2,{3}),
(5,4,{0,2}),(7,3,{-4,0})`; the computed decomposition and inertia group
orders matched `g` and `d` in every case. These are sanity checks only.

The first scope condition is important: the earlier boundary packet supplies
an analytic/formal root chart at a generic smooth point. It does not, by
itself, prove that the chosen algebraic Kummer place is the unramified
extension with `d=1`, or that one algebraic chart is available over the
generic divisor. Note 02 states this as an assumption (“an ACTUAL normalized
chart”), but the source-to-Kummer adapter must remain explicit in any
downstream use.

## Polynomialization of the actual source

Under that chart and `d=1`, the statement

    b in B has v_E(b)>=0  iff  b(z^(-m),phi(z)+z^M w) in C[z,w]

is correct: the substitution is a finite Laurent polynomial with coefficients
in `C[w]`, and the generic valuation is the least nonzero `z` exponent.
There is no hidden cancellation in `w` at the generic point. Since
`S` is the integral closure of `A` and `S subset B`, every `s in S` regular
at E polynomializes as well. The chain rule then gives the exact polynomial
identity

    J_(z,w)(P~ ,Q~) = -m z^(e-1),

and the induced morphism `h:A2_(z,w)->Y` has `pi h=G`.

The argument correctly does not identify this auxiliary plane with the
original source plane. On `z!=0`, it is the finite root cover of the source
open `x!=0`; the line `z=0` is the proposed boundary axis.

## The finite-point coverage theorem

Theorem 2 is valid at the same conditional scope. The image of the axis in
`E` has coordinate ring `R` contained in `C[w^g]`, with fraction field
`C(w^g)`. Because E dominates an affine target curve, one of the restrictions
`P~(0,w),Q~(0,w)` is nonconstant. Thus a nonconstant polynomial in
`eta=w^g` lies in `R`; consequently `C[eta]` is finite integral over `R`
and is the normalization of E. Hence every finite q in E has an axis
preimage `(0,w0)`. This is a genuine finite-cover adapter, not an assertion
that a local analytic coordinate extends globally as a source coordinate.

The quasi-finiteness argument is also valid: the Jacobian is nonzero off
`z=0`, while the axis maps to a curve rather than a point. Therefore no
positive-dimensional fiber can lie off the axis or equal the axis, and `G`
and then `h` are quasi-finite.

## Theorem 3 and the non-invariant open chart issue

Let `Z` be the integral closure of `S` in `L'`. The inclusions

    S subset Z subset C[z,w]

and the finite Galois quotient `Spec Z -> Spec S=Y` are correct. The
Zariski-main map from the auxiliary plane is an open immersion into
`Spec Z`, and its inverse image of `Y\X` is exactly `z=0`.

The open `U=Spec C[z,w]` does **not** need to be globally `mu_m`-invariant
for the completed-local quotient argument. This point must be stated
explicitly. If `a=(0,w0)` lies in U and a root automorphism `sigma_zeta` with
`zeta not in mu_g` sent `a` to another point of U, the displayed formula for
`sigma_zeta(w)` would have a negative `z`-order pole at `a`, contradicting
regularity of the coordinate `w` near the image point. Such an automorphism
may instead send `a` outside U; that is harmless. The subgroup `mu_g` does
preserve U and acts linearly there. Thus the full stabilizer of a is `mu_d`
at `w0!=0` and `mu_g` at `w0=0` (with `d=1` in the actual chart).

For the finite Galois quotient, the completed local ring at `q=h(a)` is the
invariant completion at `a` under this stabilizer; global invariance of U is
not required. The cyclic quotient germ

    C[[z,w]]^(mu_g),  (z,w)->(zeta z,zeta^(-e)w)

at `w0=0`, smoothness away from it, and smoothness of the image curve E are
therefore valid. The going-down disjointness argument is also valid once one
spells out that a height-one prime over another missing divisor can be chosen
below the height-two point `a`; open subsets are stable under generization,
so it would lie in `z=0`, whose image is only E. Hence distinct missing prime
divisors do not meet under these hypotheses.

The global-open issue is thus a **repairable exposition gap**, not a fatal
counterexample: note 02 should insert the local-stabilizer paragraph above
before using completed invariant rings. Until inserted, Theorem 3 should
remain author-level rather than promoted as a self-contained canonical node.

## Jacobian order restriction

Theorem 4 is correct under the same source-polynomial hypotheses. Invariance
of the two global polynomials under `mu_g` forces, at `w=0`, z-derivatives
to have order at least `g-1` and w-derivatives order at least
`r0=e mod g`. Thus the Jacobian has order at least `g+r0-1`, while the exact
identity has order `e-1`; therefore `e>=g+r0` and `g<e` when `g>1`.

An independent symbolic spot check used invariant monomial polynomials for
`(m,e,g)=(6,3,2),(6,2,3),(8,5,4)` and obtained Jacobian orders at `w=0`
`2,4,4`, respectively, matching the stated lower bounds `2,4,4`. This
does not certify the universal argument, but it catches the derivative-order
orientation and the `w=0` specialization.

## First unsupported bridge and exact scope

The first unsupported implication is not the finite-point coverage theorem
once its chart assumptions are granted. It is the adapter

    generic analytic/formal boundary normal form
      -> an algebraic Kummer chart with z an actual normalized uniformizer,
         d=1, and the original finite-normalizer ring embedded in C[z,w].

Theorem 2 and the disjointness/quotient conclusions are conditional on that
adapter and on the actual finite-normalization setup. They do not prove that
every generic formal endpoint has such a global algebraic realization. Even
after that adapter, note 02 only restricts positive jets; it does not exclude
the `g=1` survivor or prove a source-uniform Keller contradiction. Notes 03--04
and the missing-sheet budget must retain this dependency.

## Verdict

**PASS WITH SCOPE.** The Kummer arithmetic, polynomialization, finite-point
coverage, local quotient, disjointness, and `g<e` calculations are sound
under the explicitly stated actual algebraic-chart hypotheses. The
non-`mu_g` automorphisms may leave the Zariski-main auxiliary open; this does
not invalidate the local stabilizer calculation, but the note must state
that fact and use the stabilizer completion rather than silently assuming
global open invariance. The generic normal-form-to-Kummer/uniformizer
adapter remains the first unproved bridge, and no exact committed checker or
unrestricted JC2 conclusion is certified.
