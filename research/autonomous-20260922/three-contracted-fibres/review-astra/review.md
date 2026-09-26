# Independent audit of primitive triad units

22 September 2026. Fresh Astra Low review; no escalation required.

VERDICT: PASS.

REVIEWED SCOPE: The primitive-unit and monomial-valuation theorem in
`../max-proof.md`, its all-positive-multiplicity whole-hyperbola-fibre
corollary, and the two displayed control calibrations. The full geometric
producer and the nonsingular-triad contradiction remain OPEN.

FIRST BAD BRIDGE: none within this scope.

## Frozen inputs

Author base: `c0543bc10febd93180a422ae7bdc968cfc4346c0`.
Independently recomputed SHA-256:

```text
max-proof.md
9f949cfe3428345144fe932e3c027c9767d559f116747542e916c861233da150
max-proof.patch
ba6cb7dcb5aa461aa29af96f665c6252ba24a08b8a57ba4856b5254c647e1ee4
../two-polar-source-sections/rational-residue-triad-max.md
d17f755d65be4d4fa225700989a7aaffc0dcd36b5dc1aeebd1177cb846ce04fc
../two-polar-source-sections/review-triad-astra/review.md
aebb6f23a8e150cfbd54a30150d765ef2f1c66c03dc03135dbb365cef0859c07
../darboux-triad/contraction-countercontrol-max.md
5eded084e5c5d53d658d935ac17d8927eff06f43499d6577afe41cf7f9da5dfe
../darboux-triad/review-contraction-astra/review.md
876fc7f5124dc75b4c5972e987d4fe33712097691fd0630849536939d486bc19
low-handoff.md
e99fe60ad5d0911666502c04f16b1fb298786b9ba3b59ced14f319ca5bec065b
```

I read PLAN and frontier context, the candidate, the exact residue
adapter with its scoped review, the contraction review, the Low control,
and the source-transfer contract and C3 control. Existing unchanged
source and contraction reviews are reused. No proper-family dependency
is re-reviewed here. Only this review file is written; there is no
promotion, commit, or push.

## Proof validity: exact carrier and regularity

The ideal (A,B)=S makes A,B,W pairwise comaximal. Reducing the identity
modulo A and B gives D(A)=Aa and D(B)=Bb, then a-b=W and
D(W)=W(b-A). If p has multiplicity n in one of these polynomials,
reduction after division by p^(n-1) gives n h D(p)=0 modulo p, where
h is nonzero modulo p. Thus D preserves (p) for every n>=1.

The induced derivation on C(E) is nonzero: otherwise p divides both
D(x)=-u_y and D(y)=u_x, contrary to the gradient ideal. Its constant
field is C, since a nonconstant constant would give a finite separable
extension of a one-variable rational field on which the derivation is
zero. Therefore u|E=c. Write u-c=pH. At every closed point of E,
du=H dp is nonzero. This simultaneously proves smoothness of E,
nonvanishing of H on the entire E, and multiplicity one in u-c.
Different components with equal c cannot intersect, since such an
intersection makes the gradient of their product vanish; different
c preclude intersection as well.

These are whole-curve statements, not just generic-point information.
For tau=N/M the denominator has no zeros on E by comaximality.
Every factor of N/p^m defines a different disjoint vertical component,
so it too has no zeros there. On the affine curve, a regular function
with no closed zero is a unit. Consequently N_0/(M H^m) is a unit
on every point of E. There is no hidden singular-point exception or
confusion between the multiplicity m of N and multiplicity one of u-c.

## Proof validity: leading residue and field degree

Direct quotient differentiation gives the three candidate Jacobians,
with signs as stated. In each chart the remaining numerator factors
and denominator are units at E, so the order is exactly m.

For a local uniformizer U=u-c, write T=tau=U^m r. The element r is
regular near the generic point of E. If its residue were a constant k,
then r-k=U s in that local ring, with s regular on some neighborhood
of the generic point. Thus dU wedge dr=U dU wedge ds, contradicting
the exact order m of dU wedge dT. This argument avoids assuming that a
choice of tangential coordinate is globally available. It proves that
R is nonconstant, hence transcendental over C.

Birationality identifies the *entire* valued field with C(U,T).
For each lowest weighted part of F(U,T), substitution T=U^m r yields
a polynomial in R whose different terms have different powers of R.
Its nonvanishing proves the valuation formula, including cases with
several monomials of equal weight. For a valuation-zero fraction F/G,
the weights of numerator and denominator agree and its residue lies
in C(R). Conversely T/U^m has residue R. Every residue of the DVR
S_(p) is a residue of an element of this same field, so its residue
field C(E) is exactly C(R), not a finite extension left uncontrolled.

Since E is smooth, its smooth completion is P1 and this field generator
has degree one on the completion. The restriction is an isomorphism
onto an open subset of P1; regularity and invertibility exclude both
0 and infinity. The complement is finite. Thus the asserted open
subset of Gm follows, without assuming an a priori rationality theorem
for E or silently upgrading a birational map of a singular curve.

The weighted valuation formula alone describes generic information;
the preceding separate regular-unit argument supplies the whole-affine-
curve assertion. Both are proved under the stated hypotheses.

## Independent all-m hyperbola reconstruction

No CAS lemma is required. An independent coordinate computation on
x!=0 makes both the sign and the absence of higher-jet assumptions
transparent. Put p=xy-1, so y=(p+1)/x and Jac(x,p)=x. In this chart
write u=c+pH, A=lambda p^m and B=B(x,p). Partial derivatives below
hold p fixed. The full triad defect divided by lambda p^m is

```text
x [m B H_x - p H_x B_p + (H+p H_p) B_x]
    - B(B-lambda p^m).
```

This follows directly from the determinant in the coordinates (x,p),
not from the proposed Laurent coefficient characterization. Restricting
p=0 gives x(m b h'+h b')-b^2=0. No B_p or H_p term survives, so
arbitrary normal jets and all m>=1 are covered.

Units on E have the form b=beta x^k and h=gamma x^ell, for arbitrary
integers k,ell. Substitution gives

```text
beta gamma (m ell+k) x^(k+ell)=beta^2 x^(2k).
```

The right side is nonzero, ruling out cancellation of the coefficient.
Consequently ell=k, beta=(m+1)k gamma, and k!=0. The leading residue
is lambda/(b h^m), with exponent -(m+1)k. Its absolute exponent is
at least two, so it cannot generate C(x). For completeness, the
extension degree for x^n is exactly |n|: its equation bounds the degree
above, and the |n| distinct root-of-unity automorphisms bound it below.
This contradicts the local theorem.

Swapping A,B preserves the identity and field condition. Replacing
(A,B,u) by (W,B,-u) also preserves them; its projective coordinate is
t/(t-1). Thus the B and W corollaries follow with no lost hypothesis.
The claim excludes an entire marked polynomial lambda(xy-1)^m. A
hyperbola component accompanied by other factors has an additional
leading unit and is not excluded by this argument.

## Controls, applicability, and novelty

For the sole-C* control, u=x(xy-1), t=(xy-1)/y give t/u=1/(xy),
whose residue on xy=1 is 1. Direct differentiation gives Jac(u,t)=-t^2,
so its order is two rather than m=1. This is exactly the condition
which the local argument uses; the older control stays valid.

For the Low three-fibre control, write z=xy. Dividing the relevant
projective coordinate by u=x(z-1)(z-2)(z-3) and evaluating at z=1,2,3
gives respectively 1/(4x), -2/x, -1/(4x), as claimed. Independently,
Jac(u,z)=x f(z), whence B D(A)-A D(B)=2x f(z), whereas ABW=2f(z).
The additional x factor and contracted x=0 line persist. These are
exact hand checks; no computational run is claimed or needed.

The reviewed actual three-polar source adapter supplies every premise
on the original C[x,y], so applicability to its components is valid.
It does not prove that one of those components has the whole-hyperbola
form. The new conclusion beyond the previous unit obstruction is the
prescribed unit's degree-one field generation and precise weights;
this is a substantive scoped strengthening. Historical novelty was
not investigated and is not asserted.

The argument uses a one-dimensional residue field and exhaustion of
the source field by two birational coordinates. It makes no inversion
claim for the C3 control and does not transfer a coframe or smoothness
condition into a global finiteness theorem.

REPLACEMENT ARGUMENT: none required; the calculations above independently
expand the existing local argument and hyperbola corollary.

CONDITIONAL SUFFIX THAT SURVIVES: A global contradiction for the exact
triad, retaining all missing boundary curves, would combine with the
reviewed residue adapter to exclude the rational three-polar case.
This theorem alone supplies no such contradiction.

UNNECESSARY DEPENDENCIES: No classification of contractions, factorization
into blowups, Euler calculation, polynomial mate, CAS cutoff, or global
normalizer theorem is needed for the algebraic result. Birationality is
needed for primitivity, but not for regularity or nonconstancy of R.

NON-CLAIMS: No exclusion of arbitrary hyperbola factors, no proof of the
complete three-fibre producer, no directional upper bound, and no
unrestricted JC2 result. All conclusions retain the nonsingularity,
unit ideal, exact identity, and (for primitivity) birationality premises.

REOPENING CONDITION: A changed decisive candidate or source adapter, or
a concrete defect in the scoped reconstruction. The next global step
requires additional information controlling the entire missing divisor,
not another review of these unchanged local statements.
