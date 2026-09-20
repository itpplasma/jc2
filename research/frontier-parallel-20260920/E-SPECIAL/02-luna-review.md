# Independent Luna review: E-SPECIAL extension defects and Euler replacement

20 September 2026. **PASS, with the explicit conditional scope below.** This
is a fresh proof audit of `01-extension-defects-and-euler-replacement.md`,
its named logarithmic-lift dependency, and the existing `04-luna-review.md`.
It does not promote E-SPECIAL, edit `PLAN.md`, `docs/proof-graph.yaml`, or
`docs/route-ledger.md`, and it makes no universal Keller or JC2 claim.

## Post-review wording repair

After the original audit, the Euler-lemma sentence in the source packet was
reworded to say that zero-defect fibers contribute no separate defect term but
remain counted among the `k` exceptional values. This is wording-only:
equation (6.1), the integer case split, the audited formula, verdict, and
scope are unchanged. The repaired source hash and exact one-line patch digest
are recorded below.

## Frozen inputs

The original audit was frozen at

    main@1cf68a48dfe6f7d2c3a504630993811192ee238e

After synchronization, this post-review repair is replayed against

    main@72c138c322007c263042350196efa5e2219c4039

The source-only wording repair is uncommitted in the shared worktree; the
repaired-file hash and exact patch digest are frozen below. Unrelated
concurrent graph, route-ledger, and D0 changes are outside this repair. The
reviewed inputs are:

| input | SHA-256 |
|---|---|
| `research/frontier-parallel-20260920/E-SPECIAL/01-extension-defects-and-euler-replacement.md` (at synced base `main@72c138c3`) | `b67f71f809075a5fb5209bfa7447ec2e19268b29fcb2b46dcec71b7548530fe5` |
| `research/frontier-parallel-20260920/E-SPECIAL/01-extension-defects-and-euler-replacement.md` (repaired worktree) | `94c2cdd5e540d67f16688d16d915d03eb3bb07abcd707cf1fd1f9cce0be32cbc` |
| source-only wording patch (`main@72c138c3` -> repaired worktree) | `855bda8a9d1a4c6c6abeb657ef0fa7f66a91324a1762ab030971e3a42ccd2c81` |
| `research/r30-general-polar-rules/path-e-high-genus-20260920/01-logarithmic-lift-obstruction.md` | `4fff8d0d07aa00dc9284e7c02a5a32f0149e0ed49f67491a972ae52221842a89` |
| `research/r30-general-polar-rules/path-e-high-genus-20260920/04-luna-review.md` | `03ad9df510138ffafeddb9e87ca38e92607f39d6451b0c6aae0019a65494915e` |
| `research/r30-general-polar-rules/path-e-high-genus-20260920/e_exact.py` (auxiliary replay) | `a79a1c8586b0388a81b53add798be23c2a6b1b62dacb219f87b5a332c231a92e` |
| `docs/proof-graph.yaml` (scope only) | `1ad51afcad8216d666e4757e7adc4d4eebb09c781e63cbe21099a8af175f244e` |

The existing dependency review was written at older short-hash bases, but the
current file contents are frozen above. Its canonical graph node is
`R30_E_LOGARITHMIC_LIFT_OBSTRUCTION`, whose boundary explicitly leaves
`actual polynomial Keller source => o_log=0` open. E-SPECIAL and the
all-finite-value extension are likewise still OPEN graph scopes.

## Reviewed claim and verdict

The packet claims exact conditional statements about (i) the polynomial-frame
denominator, (ii) local logarithmic lifting, (iii) vertical and crossing
boundary obstructions, (iv) two negative controls, and (v) an elementary Euler
characteristic consumer. It does not claim that a Keller source supplies the
generic lift, that the lift extends over special values, or that the Euler
consumer applies to every polynomial family.

`VERDICT: PASS` for those displayed conditional statements. The only repair
needed is a wording clarification: fibers with zero Euler defect do not add a
separate `a` or `b` term, but they still count among the `k` exceptional
values in (6.1). This is already how the displayed formula is used.

## 1. Affine frame and pole criterion

With `J(P,Q)=1`, the polynomial derivations

    D0=Q_y*d/dx-Q_x*d/dy,
    Dq=-P_y*d/dx+P_x*d/dy

satisfy `D0(P)=1,D0(Q)=0,Dq(P)=0,Dq(Q)=1`. If `V(P)=1`, then
`V-D0` is vertical and is uniquely `h*Dq`, with `h=V(Q)`. This is a field
identity, not a coordinate-change assertion.

Regularity of `V` on the generic affine `P`-fiber puts `h` in
`A tensor_{C[P]} C(P)`, namely `(C[P]\\{0})^{-1}A`. On any open subset `U` of
the original plane, `h=V(Q)` proves the forward direction of

    V regular on U  iff  h regular on U,

and the polynomial frame proves the reverse direction. Thus no cancellation
between the two frame coefficients can conceal a pole of `h`.

If every closed `P-c` fiber is irreducible, then `P-c` is prime in
`C[x,y]`. After cancelling all factors `P-c` from a representation
`h=a/b(P)`, a remaining factor gives a genuine pole at the generic point of
that fiber. If no factor remains, `b` is constant over `C`, so `h` is
polynomial. Therefore (2.2) is exact under the stated irreducible-fiber
hypothesis. No assertion is made for a source with reducible closed fibers.

## 2. Logarithmic ideal criterion and vertical boundaries

For a smooth surface `W`, a reduced SNC divisor `B`, and `p:W->A1`, the
image ideal

    J_log=dp(T_W(-log B))

contains `1` at `w` exactly when a regular logarithmic lift of `d/dt` exists
near `w`. The local generators in the packet are correct:

    B empty:  (p_u,p_v),
    B=(u):    (u*p_u,p_v),
    B=(uv):   (u*p_u,v*p_v).

At a crossing, tangency to `(uv)` forces tangency to each branch because `u`
and `v` are relatively prime parameters. The stated consequences follow:
an interior critical point, a ramified restriction `p|B`, or a boundary
crossing makes the relevant ideal nonunit.

At a generic point of a vertical component `u=0` over `p=c`, write
`p-c=u^m e` with `e` a unit and `m>=1`. A logarithmic derivation has
`V(u) in (u)`, hence `V(p-c) in (u^m)`, so it cannot equal `1`. This is an
exact local obstruction. Blowing up a point over a finite base value creates
such a vertical exceptional divisor, so regularity on a chosen SNC model is
not invariant under arbitrary boundary blowups.

The displayed exact sequence in the horizontal smooth/etale case and its
connecting class correctly warn that pointwise unit ideals do not by
themselves provide a global splitting. This is a warning about gluing, not a
claim that the local criterion is insufficient.

## 3. The `V_bad` control

For the automorphism `P=x,Q=y`,

    V_bad=d/dx+(y/x)d/dy

does satisfy `V_bad(P)=1`; on the generic `P`-fiber it is regular at the
projective boundary `z=1/y=0`, since `V_bad(z)=-z/x`. It is tangent/logarithmic
there but has a genuine pole on the original plane over `x=0`. The alternative
`V_good=d/dx` shows why this is a nonuniqueness control in genus zero, not a
counterexample to the high-genus unique-lift statement. It correctly refutes
only the unqualified assertion that every generic logarithmic lift extends to
the whole polynomial plane.

## 4. Odd-n localized control

For odd `n>=5`, on

    X=Spec C[x,y,y^(-1)],  t=y^2-x^n,  q=x,

the displayed normalized fields satisfy
`D0(t)=1,D0(q)=0,Dq(t)=0,Dq(q)=1`, while `J(t,q)=-2y` is a unit only after
localizing at `y`. The lift

    V=(x/n*d/dx+y/2*d/dy)/t

satisfies `V(t)=1` and `V(q)=x/(n*t)`. On the generic hyperelliptic
completion, `g=(n-1)/2`, the boundary has `n` finite points `y=0` and one
point at infinity, and

    chi(F)=2-2g-(n+1)=2-2n.

The special fiber `t=0` in the localized source is `C*`, via
`x=z^2,y=z^n`, since `gcd(2,n)=1`. Nonzero fibers are mutually isomorphic
after choices of the two roots needed for scaling, and the resulting monodromy
has finite order dividing `2n`; this is only a geometric control. At the
generic point of `t=0`, `x` is nonzero and `V(q)` has a genuine `1/t` pole.
The high-genus uniqueness result rules out repairing this by another generic
logarithmic lift.

The source-global warning is also correct:
`chi(X)=chi(A1)*chi(C*)=0`, whereas the full polynomial plane has Euler
characteristic `1` and retains the critical origin of `t`. This example is
neither a polynomial Keller pair nor a full-plane source, so it cannot be
used as a Keller counterexample or as an exclusion theorem.

The exact supplied control consumer was replayed, without modifying the
worktree:

    PYTHONDONTWRITEBYTECODE=1 python3 \\
      research/r30-general-polar-rules/path-e-high-genus-20260920/e_exact.py \\
      --self-test

It returned `status: AUTHOR_EXECUTED_EXACT_CONTROLS`, exact supplied-system
outputs for `n=5,7`, and `script_sha256:
a79a1c8586b0388a81b53add798be23c2a6b1b62dacb219f87b5a332c231a92e` under
Python 3.14.6/SymPy 1.14.0. The replay explicitly says geometric source
certification is false and is not evidence for a universal theorem.

## 5. Euler replacement lemma

Interpret all Euler characteristics here as compactly supported Euler
characteristics. Let `R` be the finite set of exceptional values, `k=|R|`,
`a` the number of `A1` fibers, and `b` the number of `C*` fibers. A fiber with
`chi=chi(F)` is included in `k` but contributes no defect. Additivity and
local triviality over `A1\\R` give

    chi(X) = chi(F)*chi_c(A1\\R) + a*1 + b*0
            = -d + k*d + a
            = a + (k-1)d.

With `chi(X)=1` and `d>=2`, `k=0` gives `-d`, while `k>=2` gives at least
`d`; hence `k=1`, and then `a=1,b=0`. The Euler lemma is therefore correct
under its explicitly strong hypotheses: connected smooth affine fibers,
finite exceptional set, topological local triviality off it, and the
three-way classification of exceptional fibers.

For the high-genus branch, `d=2g+s-2>=3` because a nonconstant function on a
projective curve has at least one pole, so `s>=1`. The lemma itself does not
supply the three-way special-fiber classification; deriving that classification
from a generic lift is the stated remaining geometric problem.

## Dependency and source-to-Keller boundary

The named logarithmic-lift theorem is correct at the full-conjugate,
finite-separable-base-extension scope. In particular, its local formula

    V(z)=(h-delta_0(q))/q_z

handles `e=1`, its infinity condition is exactly `h in L(E)`, and the divisor
identities, injectivity, cokernel dimension, and descent warning in the
existing review are consistent. A guessed polynomial-in-`q` subspace is not
all of `L(E)`.

The first unsupported bridge toward a Keller/JC2 conclusion is

    actual polynomial Keller source  =>  o_log(C,Q,S,delta)=0.

Even if that bridge were supplied, the next bridge

    generic logarithmic lift  =>  regular extension across every finite
    parameter on one proper compactification of the same source

remains open and is negatively controlled by the `1/t` pole example. The
Euler replacement adds a conditional numerical consumer only after its
special-fiber trichotomy is independently proved.

## Required audit output

`VERDICT: PASS`

`REVIEWED SCOPE:` all displayed frame, local-ideal, vertical-boundary,
`V_bad`, odd-n, and Euler arithmetic statements under their stated
hypotheses; the named Riemann--Roch lift theorem at the full-conjugate
finite-separable scope.

`FIRST BAD BRIDGE:` `actual polynomial Keller source => o_log=0`; this is
deliberately a conditional input in E-SPECIAL and remains OPEN in the named
review/graph.

`EVIDENCE:` direct derivation of every local formula above; exact replay of
`e_exact.py --self-test` as a supplied-control check; no gate or source
normalization was inferred.

`REPLACEMENT ARGUMENT:` none required for the load-bearing conditional claims.
Clarify only that zero-defect fibers still count in `k` in (6.1).

`CONDITIONAL SUFFIX THAT SURVIVES:` exact affine denominator detection;
pointwise logarithmic obstructions and the global gluing warning; the two
negative extension controls; the odd-n localized Euler contrast; and the
Euler lemma whenever the exceptional-fiber trichotomy is independently
certified.

`UNNECESSARY DEPENDENCIES:` no horizontal-lift existence or special-value
extension is needed to prove the affine/local criteria or the Euler arithmetic;
they are only needed for any terminal Keller consumer.

`NON-CLAIMS:` no source-uniform vanishing of the distinguished jet, no
extension over exceptional values, no constant-genus theorem, no classification
of all special fibers, no polynomial inverse, and no JC2 conclusion.

`REOPENING CONDITION:` prove the actual-source jet-vanishing bridge and then a
same-source all-finite-value extension theorem (or an independent replacement)
that preserves every boundary component and residue-degree/conjugate datum.
