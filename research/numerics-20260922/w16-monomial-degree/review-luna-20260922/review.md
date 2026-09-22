# Independent Luna audit: W16 monomial-degree packet

Date: 2026-09-22

Reviewer: Luna, independent proof audit

Frozen review base: `main@db742325e9aafb8d3ee9538f9d1d1e9871fe3cdf`.
The packet is untracked in this checkout.  Its own receipt records the
initial author observation at `2fe2dca8` and the final observation at the
review base; I froze the current worktree bytes rather than treating the
older packet label as the review parent.  No author or authoritative file was
edited.

## Verdict

**REPAIR for the packet's aggregate scan wording; PASS-WITH-SCOPE for the
separated-content lemma, the three displayed integrality certificates, and
the finite-box specifications.** Any universal degree exclusion remains
**FAIL-WITH-SCOPE / open**.

The first invalid bridge is not in the separated lemma or in any of the three
displayed identities.  It is the assertion that the finite scan has found
only the displayed `h=u` pattern (up to target translates) and that every
scan survivor is integral.  The scan prints a second `(4,6)`, `r=1` witness
family, and its affine solver returns one witness per `(A,r)` rather than a
parametrization of all `B` solutions.  The packet's table calls this a
“second integral translate”, but `verify_controls.sage` does not certify it.
This is repairable by qualifying the sentence/table, or by adding the exact
certificate supplied below.  It does not damage the separated lemma or the
three explicit controls.

## Frozen inputs and hashes

The packet files reviewed as worktree bytes have these SHA-256 hashes:

| file | SHA-256 |
|---|---|
| `README.md` | `bfa9ac53bf7b8e28b7db3daccf646782e4df2a2a30400c57a804c02c5e820941` |
| `01-theorem-control-handoff.md` | `1ee133ae0e58e64ef4c87d0758e03296d6d07db4571249a5e43a95bda04f9ac3` |
| `linear_monomial_scan.sage` | `f71da49bbe51177088242c416421a11800fd124f845a650a2ba58805972d1f93` |
| `nonconstant46_scan.sage` | `cad555ffd84ef05ae1cd613f0f2e4ff5bf32505070af9b6eb25620a90805c5d3` |
| `verify_controls.sage` | `cddc9e1c7569460bf36bde1b06da0daeb7531c422a53d963b279999e519d810b` |
| `receipt.txt` | `8d915fa209b51e2e0d042cf323b83b5fb8de5497a8f8c0ed192371e8d9120445` |

The reviewed dependency blobs are the W16 proof
`c2a2f44e0ef13b9f552980d4b1ff39bb35ad0958`, its review
`dda061806cd7b76e69682b3e6f1dd7413ddaa5c3`, the arbitrary-leading result
`4dd876757519c1f5e355c367ba8dfe21f94a9489` and review
`c9ea69a5bfae59fff1f1c6381b38311920753937`, and the CHART-gcd2 result and
review `d7cc1427f6e3c741b8e31afdda7243da005bcfb8` and
`31cf769f249bf058038186544b93bd38bc482192`.

## Independent computations

I wrote a fresh SymPy implementation in
`review-luna-20260922/independent_oracle.py`; it does not import the Sage
packet.  The run was:

```text
python3 research/numerics-20260922/w16-monomial-degree/review-luna-20260922/independent_oracle.py
PASS separated (4,6): Jacobian, monic relation, mutations
PASS h=u scan's second (4,6) witness pair: Jacobian and monic relation
PASS constant (4,10): coordinate map, Jacobian, monic relation, mutation
PASS constant (6,8): coordinate map, Jacobian, monic relation, mutation
PASS finite box specifications: slot counts and signed supports
INDEPENDENT ORACLE: all exact checks passed
```

The author's Sage checker was also replayed, as a cross-check rather than as
an independent proof:

```text
sage -python research/numerics-20260922/w16-monomial-degree/verify_controls.sage
PASS nonconstant (4,6): monomial J, monic u-relation, two mutations
PASS constant (4,10): J=u, monic H-relation, u in QQ[A,H], mutation
PASS constant (6,8): J=4u/9, monic H-relation, u in QQ[A,B,H], mutation
```

All decisive computations here use exact rational arithmetic.  No numerical
or modular evidence is being promoted.

## 1. Separated-content lemma

The lemma in the handoff is correct exactly at its stated scope.  Write

\[
 A=\alpha+h(u)^p f(Z),\qquad
 B=\beta+h(u)^q g(Z),\qquad m=p+q\geq2.
\]

With the packet's orientation `Jac(A,B)=A_Z B_u-A_u B_Z`, direct
differentiation gives

\[
 J=h^{m-1}h'\,K(Z),
 \qquad K=qf'g-pfg'.
\]

Since `J=lambda*u^r` is nonzero and has no `Z` dependence, `K` is a
nonzero constant.  Therefore

\[
 (h^m)'=mK^{-1}\lambda u^r,
 \qquad h^m=c u^{r+1}+d,
\]

with `c != 0`.  If `d != 0`, the binomial on the right has a nonzero simple
root over `C` (every root is nonzero and its derivative is nonzero), whereas
every root of the `m`-th power `h^m` has multiplicity divisible by `m`.
Thus `d=0`; unique factorization gives `h=gamma*u^s` with `s>=1`.
The conclusion `K in C*` also follows because `J` is nonzero.

Consequently `A(Z,0)=alpha` and `B(Z,0)=beta`.  This is a contracted
boundary.  The reviewed W16 source-admission theorem states, under its
actual partial-open hypotheses, that the same chart restriction `Pi(c,0)`
is finite onto the boundary curve with degree `f>=1` and is therefore
nonconstant (W16 proof, lines 43--45 and 237--240).  Hence the lemma removes
this separated branch **only after** the W16 actual-source hypotheses and the
same chart coordinates have been supplied.

The lemma does not address a general common lowest face
`H^(d/2), H^(N/2)` with mixed degree-two `H`.  The reviewed arbitrary-leading
result explicitly leaves that reduction open.  No inference from the lemma
to arbitrary common-`H` faces is valid.

## 2. Exact displayed controls

### Nonconstant-leading `(4,6)`

For `a != 0`, the packet's

\[
 A=u^2(Z^4+aZ),\qquad
 B=u^3\left(Z^6+\frac{3a}{2}Z^3+\frac{3a^2}{8}\right)
\]

has `J=(9a^3/8)u^4`.  With `D=A^3-B^2`, direct substitution verifies

\[
3a^8u^{12}+64a^6Bu^9-384a^4Du^6-4096D^2=0.
\]

As a polynomial in a formal `u` over `C[A,B]`, its leading coefficient is
`3a^8`, a nonzero constant.  After division by that coefficient, `u` is
integral over `C[A,B]`.  The restriction at `u=0` is constant, so this
control is not itself an admitted W16 source chart.

The stated mutation of the constant term gives the coefficient
`12*epsilon*a^2*u^4*Z^3`, and replacing `u` by `u+1` gives
`(9a^3/8)(u+1)^4`; both mutation checks pass and demonstrate that the exact
identity is load-bearing.

### Constant-leading `(4,10)`

With `H=Z^2+u`, `C=H^2+Z`, the exact coordinate calculation gives
`Jac(C,H)=1`.  For

\[
 A=C,\qquad B=H^2/2-C^2H+(2/3)CH^3-H^5/5,
\]

the `Z`-degrees are `(4,10)` and `J=u`.  The verified identity

\[
6H^5-20AH^3-15H^2+30A^2H+30B=0
\]

is monic after division by `6` as an equation for `H` over `C[A,B]`.  Since
`u=H-(A-H^2)^2`, this proves `u` integral.  The `B+epsilon H^5` mutation
has Jacobian `u+5epsilon H^4`, as claimed.

### Constant-leading `(6,8)`

With the same `(C,H)`, for

\[
 A=CH,\qquad B=(2C^2+8CH^2-H^4+4H)/9,
\]

the exact `Z`-degrees are `(6,8)` and `J=4u/9`.  The verified relations are

\[
 H^6-(8A+4)H^3+9BH^2-2A^2=0,
\]
\[
 u=3H+6AH-(3/2)H^4-(9/2)B.
\]

The first is monic in `H`, and the second puts `u` in the resulting integral
extension.  The `B+epsilon C^2` mutation has Jacobian
`4u/9-2epsilon C^2`.  These checks refute the tempting but false claim that
literal monomial Jacobian implies that no pair exists.

## 3. First repair: what the finite h=u scan actually shows

The packet's `nonconstant46_scan.sage` replay is exact at its finite
specification and returns the declared totals `A_cases=289`, `survivors=12`
for `h=u`, and `A_cases=289`, `survivors=0` for `h=u+1`.  But the printed
`h=u` output includes, for example,

\[
 A=u^2Z^4+uZ,\qquad
 B=u^3Z^6+\frac32u^2Z^3+\frac38u,
 \]

with `r=1`, in addition to the displayed separated family (which has the
`(3/8)u^3` term).  Constant shifts of `A` account for the other analogous
printed cases.  Thus the sentence in handoff lines 77--79 saying that the
survivors are only specializations/constant target translates of the
displayed pattern is too strong.  Table line 135 notices a “second integral
translate,” but the author checker does not prove that assertion.

There is an exact, short repair for the printed second base witness.  For
`epsilon=+-1`, put

\[
 A=u^2Z^4+\epsilon uZ,qquad
 B=u^3Z^6+\frac{3\epsilon}{2}u^2Z^3+\frac38u.
\]

Then `J=(3 epsilon/8)u`, and direct elimination gives

\[
 3u^4+64Bu^3+384(B^2-A^3)u^2
       -4096(B^2-A^3)^2=0.
\]

The leading coefficient is the nonzero constant `3`, so these two printed
base witnesses are also integral.  Replacing `A` by `A+constant` does not
change the subalgebra `C[A,B]`.  This verifies the likely intended “second
integral translate,” but it is not present in the author packet and should
be added there or the aggregate wording should be weakened.

There is a second, independent reason not to write “every survivor” without
qualification.  In both scan scripts, for a fixed `A` and `r`, the full
`B`-box equations are solved as an affine linear system.  The code returns
one solution (and, if needed, one kernel direction witnessing `lambda != 0`)
and then breaks after the first `r`.  It neither parametrizes all `B`
solutions nor proves that every free direction preserves integrality.  The
reported `survivors` therefore counts successful `A`/`r` witnesses, not all
solutions in the box.  The safe statement is: “the scan found these exact
witnesses; the displayed witnesses have the following certificates.”

This is a local wording/certificate repair, not a refutation of the exact
controls or of the separated lemma.

## 4. Box specifications and finite-scan semantics

The finite specifications themselves replay correctly.  The strict box uses
`t*i+g*j < t*degree`, omits the depressed `i=degree-1` slot for `A`, and
keeps the full strict box for `B`.  Independent slot/count reconstruction
gives:

| scan | `A` slots | `B` slots | signed sparse cases |
|---|---:|---:|---:|
| `(4,10)`, `t=1`, support `<=2` | 5 | 30 | 51 |
| `(6,8)`, `t=1`, support `<=2` | 11 | 20 | 243 |
| `(4,6)`, `t=1`, support `<=3` | 5 | 12 | 131 |
| `(4,6)`, `t=2`, support `<=2` | 9 | 21 | 163 |
| nonconstant `(4,6)` rectangle | 12 | 24 | 289 |

For example, the first count is
`sum_(k=0)^2 2^k binom(5,k)=51`; the nonconstant count is
`sum_(k=0)^2 2^k binom(12,k)=289`.  The scripts solve over `QQ`, and the
computed Jacobian support gives a finite list of possible `r` values for each
fixed box.  The replayed outcomes are exactly the receipt's

```text
(4,10) t=1 support<=2: A_cases=51 survivors=6
(6,8) t=1 support<=2: A_cases=243 survivors=2
(4,6) t=1 support<=3: A_cases=131 survivors=0
(4,6) t=2 support<=2: A_cases=163 survivors=0
h=u: A_cases=289 survivors=12
h=u+1: A_cases=289 survivors=0
```

These are valid exact finite controls.  They do not cover arbitrary
coefficients, support, weights, degree, common `H`, or arbitrary `h`; they do
not prove an empty class; and they do not construct an actual Keller source.
In particular, “none for `h=u+1`” means none in this specified 12-slot/24-slot
box with the stated alphabet and support, not a theorem for all translated
leading factors.

## 5. Source applicability and remaining gap

The consumer implication is sound in the following conditional form:

* if an actual W16 chart has the literal separated-content shape, the lemma
  forces its boundary map to be constant, contradicting W16's finite
  nonconstant boundary map;
* if a chart belongs to one of the three displayed exact families, its chart
  variable is integral, so the family is an integrality-positive control and
  cannot be used as a nonintegrality obstruction.

The first genuinely open implication remains:

> Given an arbitrary actual common-`H` lowest face in a composite-gcd chart
> with `Jac(A,B)=lambda*u^r`, either force it into the separated-content
> branch (in the same W16 coordinates), or derive a noncontracted invariant
> that contradicts the W16 boundary map; alternatively, derive a monic
> approximate-root/resultant-leading certificate for the general
> `(4,10)`/`(6,8)` Newton systems.

Neither the scan nor the three controls supplies that adapter.  No statement
about arbitrary residue degree, singular partial normalization, multiple
missing primes, reducible support, or full JC2 is promoted here.

## Status summary

* separated-content lemma: **PASS-WITH-SCOPE**;
* displayed `(4,6)`, `(4,10)`, `(6,8)` identities and integrality: **PASS-WITH-SCOPE**;
* exact finite box definitions and reported counts: **PASS-WITH-SCOPE**;
* “all scan survivors are integral” as currently worded: **REPAIR**;
* universal composite-gcd degree exclusion / W16 coverage: **FAIL-WITH-SCOPE, open**.
