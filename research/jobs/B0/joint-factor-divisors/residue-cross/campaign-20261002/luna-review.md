# Independent Luna review: residue cross and complete Hamiltonian boundary

VERDICT: PASS WITH SCOPE on the frozen candidate's canonical primitive and
rational controls; NO NEW SOURCE-SIDE BOUND on the two corner residues. This is
a reusable review delta for `B0/joint-factor-divisors/residue-cross`, consumer
`B0_NEW_GLOBAL_INPUT`. It does not promote a graph claim.

## Frozen review inputs

- Workspace base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Pre-review tracked patch SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Assigned candidate `astra-ultra-wave-20260926/result.md` SHA256:
  `79ab920943790b5e9f10919d9477f10abc73bf26e8bb6666e816d0bdcde487b4`.
- Strict-rectangle input `source-constraints-20261002/general-hamiltonian.md`
  SHA256: `3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47`.
- Its independent review SHA256:
  `8b21909fdb50662e7dd1f9ecc956dd8a2c8cd28c87d592ac604805e1ee3368df`.
- Primitive remainder and invariant-line constraints consulted:
  `odd-remainders.md` SHA256
  `9be4e5e311dad99410361688efb39fcb6be457367f25be8988ea68337e7779cf`;
  `invariant-lines.md` SHA256
  `a4c6562e26d02485cb087ec56e1348b73c96ede07186200337e57f30aab5afb7`.
- Literal rectangle entrance consulted: `rectangle-source.md` SHA256
  `7fdefba08b1dd11a547bfc8c815a570985212109480022e42a138cbd5945ce67`;
  review SHA256
  `ffef5e9bf29de54ee363b5c9fffa21c9a6ec4099f3d8ff0b49455567db2f6a4f`.

The listed research files are uncommitted working-tree inputs. The review
does not change or promote any shared state.

## Audit of the frozen primitive/control calculations

The canonical primitive is correct on the actual common source. Since
`J(P,Q)=kappa`, the polynomial one-form `P dQ-kappa*x dy` is closed and has a
polynomial primitive `G`. Differentiating
`H=(s*P*Q/(r+s)-G)/kappa` gives

    dH = x dy + (s*Q dP-r*P dQ)/(kappa*(r+s)).

On every normalized factor `P=z^r`, `Q=beta*z^s`, the last numerator is zero,
so `x dy=dH` on the full normalization, including every retained, missing,
and infinity point. This verifies exactness without dropping branches. The
identification with the archived Euler potential is a change of scale and
constant, not a new source invariant.

The conductor/CRT conclusions in the candidate follow at their stated scope:
the `beta*z^(r+s)` term lies in `C[z^r,z^s]`, and distinct affine factors of
the literal `T` are comaximal, so the affine quotient is their product. This
does not assert projective gluing or a degree bound on the ambient primitive.
The weighted residue formula depends on the indicated Laurent coefficient
of `H`; it has no sign over `C` and its complete sum includes infinity.

The repaired `m=2` control checks out as a rational full-J source. With
`P=x^2-a`, `Q=(x^2*y-1)/(2*x^3)`, direct differentiation gives `J=1`. On
`x^2=z^2+a`, `y=2*x*z^3+x^-2`, one has `P=z^2`, `Q=z^3` and
`x dy=d(F(z)+2/x)`, `F=8*z^5/5+2*a*z^3`. The displayed rational formulas
recover `x` and `y` from `P,Q,H`; hence the primitive field claim is valid.
Its two finite marked points each contribute `e-1=1`. This is a rational
source on `D(x)`, so it is not a counterexample to any theorem requiring
`P,Q` to be polynomials on the original plane. The candidate correctly keeps
that source-transfer barrier explicit. Its controls establish a scoped no-go
for deducing zero finite ramification from exactness, complete periods,
conductor descent, and primitive-field generation alone.

## Actual strict-rectangle rows and the boundary terms

Use both full eigenoutput identities

    E(P)=d*kappa*P,  E(Q)=e*kappa*Q,

with the same polynomial `P,Q`, and the actual common-gap carrier. The
reviewed general-Hamiltonian derivation gives the uniform lower-row
restriction

    [x^(dp-1)y^(dq-1)]P = 0,
    [x^(ep-1)y^(eq-1)]Q = 0.                         (R)

The cross-derivative calculation for the polynomial Hamiltonian and the
coefficient comparison in `E(rho)=kappa*rho` support (R); it is not merely
the top Jacobian row. This is a real source-side gain for every common-gap
source in its stated `p>q>=2` scope.

For primitive Hamiltonian `N=1` only, the reviewed lower-row equations give
the further actual-source system (9)-(17) in `general-hamiltonian.md`; for
the `r=2,s=3,g=1` endpoint, the odd-remainder work adds divisibility and
whole-edge restrictions while retaining the `a` and `delta` forcing terms.
Those are valid scoped constraints. They cannot be applied to general
`N>1`: the Hamiltonian classification explicitly says that its formal
identity does not extract `rho` when `N>1`. Nor do the primitive restrictions
yet compute either compactification residue.

For the strict Hamiltonian rectangle `H_top=a*x^m*y^n`, the corner residue
can be written concretely in the reciprocal chart. At `(infinity,0)`, put
`u=1/x`, `v=y`, `f=u^m*(H_y+lambda*x)(1/u,v)`, and
`g=u^(m-1)*(-H_x)(1/u,v)`. The local form underlying the corner term is

    -kappa^2 * u^(2*m-3) du wedge dv / (f*g).

The opposite corner has the symmetric chart. Under the strict-edge support
hypothesis there are no other boundary common zeros. These formulas retain
the complete local ideals and all lower Hamiltonian rows; neither residue
can be replaced by its leading monomial or discarded. Applying the global
residue theorem gives exactly

    mu/(r*s) + R_(infinity,0) + R_(0,infinity) = 0,

and the complete intersection ledger is

    ell_(infinity,0)+ell_(0,infinity)=2*m*n-m-n+1-mu.

Thus the combined residue is nonzero and fixed, while the length sum gives
only a nonnegative total intersection length. Neither identity determines
the two summands or bounds the marked finite ramification budget.

The actual lower-row restriction (R) is on two coefficients of `P,Q`.
Passing from (R), or from the primitive-only remainders, to a restriction on
the complete local ideals `(f,g)` at both opposite corners is the missing
bridge. No reviewed equation here proves either corner residue vanishes,
has a real sign, or has a one-sided bound. Since the values are complex,
real-order language itself would require an additional theorem. The first
unsupported implication is therefore:

    (R) + all remaining actual lower rows of E(P), E(Q)
      => a bound on R_(infinity,0)+R_(0,infinity)
         sufficient to force R_fin<=0.

The two corner terms must both remain in any attempted proof. The complete
identity already says their sum is `-mu/(r*s)`; any useful new implication
must control the source-derived *difference/allocation* between them, or
relate them to the marked finite points while retaining every infinity
branch. Generic translation does not remove their shared boundary roots.

## Scoped conclusion and next falsifier

The frozen candidate's canonical primitive and rational controls pass this
independent audit. The strict-rectangle source constraints provide (R), but
I find no deduction from (R) to the two complete boundary residues. This is
a scoped no-go for the proposed residue/primitive implication, not for all
polynomial-source residue arguments. No actual polynomial Keller control
with positive `R_fin` is supplied, and no universal source theorem is
refuted.

Next falsifier: derive an exact relation from the remaining literal
polynomial coefficient rows to the complete reciprocal-chart ideals at
both corners (or to their full Grothendieck residues), and then relate that
joint relation to the original marked finite set. It must retain all
branches, both polynomial eigenoutputs, infinity corrections, and the
original polynomial source. No q=1, e=2, pure-beta, bounded-delay, or
rational-source shortcut is in scope.
