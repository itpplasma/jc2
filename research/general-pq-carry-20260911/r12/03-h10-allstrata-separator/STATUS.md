# R12-03 H10 all-strata separator: delivery status

Date: 2026-09-16. Worker: GPT-6 Astra Pro.
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.
Frozen main/base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Initial branch packet: `3090834ce39ca36e81c41d02aa93de9e03cf1ac3`.
First prediction checkpoint: `158ff88c371694f8a073ad2d956f618814d54a4e`.

## Terminal status

**H10_ALL_STRATA: OPEN. UNIVERSAL H10 WAS NOT PROVED IN THIS RUN.**

The branch now closes several substantial structural/all-strata transport
questions and rules out three tempting false shortcuts, but it still lacks the
one H9-specific literal certificate that would make the source nilpotent on
the complete marked forcing algebra.  Therefore it does not certify
unrestricted JC2, H9, B16, or an unconditional Lean endgame.

The explicit user instruction is branch-only.  No `main`, `max`, or sibling
worker branch was modified by this worker.

## Exact literal theorem scope

For every actual prepared H6 corner, with all named units and every source
mark retained, the complete raw translated map is

    T=(B,L_F),
    b_source=(d_marks,-h*kappa*e_(0,rho-h-1)),

where

    S_r={(q,j):0<=q<=rU,
                 rho*q-h*rV<=j<=rho*q,
                 j==rho*q mod h},

`B` is the full inverse-binomial original-source mark matrix, and

    L_F[(p+q-1,l+j-1),(q,j)] += (p*j-l*q) f_(p,l)

on the complete target rectangle.  Identically zero rows, both endpoints,
all middle rows, full highest-y/source faces and every affine mark are kept.
Any H9 equation genuinely involving G remains a nonlinear equation in the
SAME raw variables and auxiliaries; it is not projected to an F-only base.

The homogeneous forcing algebra uses a new variable `h0` and equations

    T*g-b_source*h0,
    H_j^h(g,eta,h0).

**R12-SYM** proves, over the literal possibly nonreduced coefficient ring,
that complete marked-incidence exclusion on `kappa!=0` is equivalent to
nilpotence of `h0` after kappa localization, equivalently to a literal
homogeneous identity

    kappa^a*h0^D in J_h,      D>=1.                     (1)

This is the complete theorem statement equivalent to the correctly typed
all-strata H10 claim.  It does not assert that (1) exists on every H9 record.

## Delivered mathematical results

| Result | Precise scope | Evidence |
|---|---|---|
| R12-SYM | Complete literal raw `T,b_source`; homogeneous marked source algebra; H10 all-ring equivalence to source nilpotence | Author proof, review pending |
| R12-LIFT | Explicit nilpotent lifting, closed/open gluing, named-unit elimination and first-source norm-certificate transport | Author proof, review pending |
| R12-POS | Genuine full-column scalar adjoint for `F=x*p(xy)+` higher strictly positive `x-y` weights, all G degrees/all coefficient rings | Author proof, review pending; not the mixed-weight H9 class |
| R12-TORSION | For `P=x*p(xy)`, the literal source class has exact annihilator `(P)` over `C[P]` although it vanishes over `C(P)` | Author proof, review pending |
| R12-NF1/NF2 | Exact primitive-H6 Newton-sector operator and determinant formula; the only possible leading-pivot resonance is the top common-power ray | Author proof, review pending |
| R12-NF3 | Every nonresonant Newton sector is a split injection with free degree-`<d` cokernel over the literal coefficient ring | Author proof, review pending |
| R12-NF4 | The bounded raw U1 coefficient module is not a `C(P)[Q]`-order; powers of Q escape its fixed source rectangle | Author proof, review pending |
| R12-EX1/EX2 | Exact excess grading and UFD theorem: every source-free pure grade is a common-power block | Author proof, review pending |
| R12-EX3 | First equality-line tangent plus two endpoint coefficients is not a separator; nonlinear common-power completion cancels both for arbitrary coprime `m<n` | Exact negative control / author proof |
| R12-AR1/AR2 | The rational source scalar `W(y)/y` has terminal residue `g0`; hence `g0` descends to the actual original residue field `C((z+A_R)^q)` | Author proof, review pending |
| Angular two-value factorization | `h'k=kappa(m g0-bc)`, `hk'=kappa(n g0+ac)` and the resulting cyclic polynomial `chi` | Author proof, review pending |
| Sharp certificate controls | Arbitrarily large homogeneous certificate degree over a smooth reduced base; arbitrary nilpotent source index | General proofs / exact regressions |

The existing R9/R10 raw-map construction, cofactor atlas, source-response
normal forms and first-source norm relation are cited at their exact upstream
evidence scope and are not relabelled as new theorems here.

## New route decisions and negative controls

### 1. Mixed-weight obstruction is real

The full-column positive-weight adjoint cannot be applied to H6 by dropping
an opposite-weight term.  The exact automorphism

    Q=y+x^2,
    P=x+Q^2

shows that the omitted term carries the entire unit source seen by the false
adjoint extension.

### 2. A Newton first-page obstruction is not enough

For primitive face

    F0=x^r y^s p(x^h y^rho)

and sector `x^i y^j f(x^h y^rho)`, the exact principal operator has only one
possible resonant monomial, geometrically the top-face ray.  Away from that
ray unit polynomial division splits the operator.  Therefore any actual
source cancellation occurs through a finite remainder/common-power
transgression, not through an unexplained generic rank drop.

### 3. First-escape tangent is not enough

After the terminal excess substitution `w=z*t^-ell`, a source-free grade is

    H=a R^(A/g),   K=b R^(B/g).

If `R(-a_L)=0`, both leading inverse-image endpoint coefficients vanish.  In
particular `(w+a_L)^m,(w+a_L)^n` defeats the tempting linear inference that
simultaneous endpoint cancellation would force `m=n`.  The radial chain is
the nonlinear completion of precisely this mechanism.

### 4. The bounded raw module is not the stable lattice

The R12 stable-order theorem would be terminal if a finite full-rank
`C(P)[Q]`-module stable under `partial_Q` were constructed.  The raw U1
rectangle cannot be that module: it contains 1 and Q but cannot contain
`Q^2,Q^3,...` in the same bounded rectangle.  A new order producer is still
required.

### 5. Residue descent is weaker than scalar globalization

For the exact target derivations and terminal face,

    g_raw=W(y)/y in C(x,y),
    res(g_raw)=g0(z),
    g0=(a h'k+b h k')/kappa.

Thus original source rationality already gives

    g0 in C((z+A_R)^q).

But the V-constant scalar would have to lie in the smaller invariant residue
field `C(psi)`.  The terminal quotient has

    [C((z+A_R)^q):C(psi)]=mnE/q >= 2.

The q=2 Davenport--Zannier control shows the larger residue descent can be
strict.  Taking traces or norms descends to the original field only by
averaging branches, which destroys the single-branch mixed-fibre information.

## All-strata compatibility now proved conditionally on one certificate

The permanent unit strip and first-source finite-algebra relation use

    Delta*Norm(class(B0'))=kappa^d,     d=mV-1.          (2)

Suppose the remaining cap-preserving small system supplies an ACTUAL
homogeneous certificate

    Delta^a*kappa^b*h0^D in J_h.                        (3)

Then the explicit difference-of-powers identity proved in note 02 yields

    kappa^(d*a+b)*h0^(D+d*a) in J_h                    (4)

on the COMPLETE raw system.  Formula (4) includes the Delta=0 locus, all
rank drops, collisions and every nilpotent thickening.  No point is required
to factor through a geometric rank stratum.

Likewise a certificate on a reduced quotient lifts constructively through a
nilpotent ideal of known exponent, and finite closed/open certificate trees
are glued by explicit polynomial identities.  Thus specialization and
nilpotent transport are no longer the missing H10 step.

## Exact remaining mathematical implication

The single unsupplied universal implication is now:

> On EVERY actual post-H9 cap-preserving marked presentation, prove the
> literal homogeneous source-nilpotence identity (3), retaining the same
> nonlinear H9 variables, both endpoints, all inverse-source marks, every
> residual row, constant modes, common-power resonances and high quotient
> modes.

R12-10/R12-15 give an exact unit-pivot normal form for all nonresonant low
response coordinates.  What remains there is finite and explicit:

- constant modes;
- the complete finite list of common-power resonant modes;
- high quotient/cap modes;
- the transported original inverse-image and endpoint marks.

The first non-common contact coefficient occurs at

    c=(m+n)E-1

and R12-15 gives it as a literal unit multiple of kappa.  Contact algebra
alone is compatible with it.  The missing theorem is that the GLOBAL
transported marks annihilate a power of that affine transgression, or an
alternative exact separator on the retained modes.

A fieldwise bypass would also suffice at the routed terminal scope: force the
algebraic logarithmic scalar from the original residue field
`C((z+A_R)^q)` into the invariant residue field `C(psi)`, or construct the
finite stable lattice/equivalently force the corrected finite different to
zero.  Neither fieldwise statement has been upgraded here to the literal
all-strata certificate above.

## Exact role of H9

The algebraic forcing criterion, Newton operators and all-strata transport do
not require H9.  H9 is required exactly to provide the actual terminal/radial
family and its complete additional incidence/mark equations on which (3)
must be proved.  No projected H9 image or contact-only system is substituted
for those equations.

## Files added in the continuation

- `05-newton-face-predictions.md`
- `06-newton-face-operator-and-transgression.md`
- `07-excess-common-power-predictions.md`
- `08-excess-common-power-and-endpoint-no-go.md`
- `09-angular-residue-bridge-predictions.md`
- `10-angular-residue-bridge-and-cyclic-no-go.md`
- `check_newton_face.py`, `check-newton-face-results.json`
- `check_excess_common_power.py`, `check-excess-common-power-results.json`
- `check_angular_residue_bridge.py`, `check-angular-residue-results.json`

## Validation

Exact regression totals recorded on this branch:

- `check_allstrata_separator.py`: **1323 PASS, 0 FAIL**;
- `check_newton_face.py`: **1958 PASS, 0 FAIL**;
- `check_excess_common_power.py`: **1989 PASS, 0 FAIL**;
- `check_angular_residue_bridge.py`: **2160 PASS, 0 FAIL**.

Combined: **7430 PASS, 0 FAIL**.  These are coefficient/matrix/regression
assertions, not 7430 H9 cases or independent universal proofs.  Universal
claims are the written algebraic arguments at their stated scopes.

No repository-wide gate, Lean verification, or independent referee run was
performed.  No proof-graph node or `main` dashboard was promoted.
