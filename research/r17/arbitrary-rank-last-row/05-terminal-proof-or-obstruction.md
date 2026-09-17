# Terminal assessment and the surviving mixed-remainder obstruction

Date: 17 September 2026. Base: `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3`, fetched from CURRENT main before creating `worker/r17-arbitrary-rank-last-row-20260917`.

## Verdict

OPEN

No unrestricted original field-degree-one theorem, terminating legal all-input reduction, or polynomial Keller counterexample was obtained. The two written results below are AUTHOR-PROOF pending independent mathematical review. The finite exact checker is not an independent proof review.

## What the whole-row attack actually produced

Note 01 constructs the single original-fibre determinant

    R(x,p,z)=Norm_(C(x,y)/C(p,x))(z-Q), p=P,

and proves its exact transport, discriminant and index identities, including

    R_x(x,p,Q)=kappa R_z(x,p,Q)/P_y,
    Norm(R_x(x,p,Q))=(kappa/a)^d I^2.

Here a is the original y-leading coefficient, d is the x-projection rank, and I is the full transition determinant from the y-power basis to the Q-power basis. No selected trace channel or companion row is dropped. A self-contained trace/derivation argument proves `C(x,y)=C(p,x,Q)`; it does not remove x. The rational control `P=y^2,Q=-x/(2y)` satisfies all these field identities with Keller field degree TWO. Its forbidden p-denominator is retained explicitly.

Actual polynomiality makes the entire determinant and index polynomial in a legal monic source direction. I did not prove that these polynomial identities force the index to be a unit, force R to have degree one in x, or eliminate every denominator in a nonmonic minimal-rank presentation. The implication from actual polynomiality to those conclusions remains a missing argument, not a consequence of taking a norm.

Note 02 consumes the whole-cluster norm idea further: it proves the unbounded theorem

    L in C[z] nonconstant, L(0)!=0,
    F in C[h] nonconstant, D in C[x] arbitrary
      ==> P=y F(y L(xy))+D(x) has no polynomial Keller mate.

For nonconstant D the proof produces an affine critical point through the divisor of the complete critical norm. For constant D it uses an exact source-line/lowest-weight contradiction instead. This includes any number of repeated F-roots, all multiplicities, zero roots, and zero intermediate coefficients. It extends U2's `F=(h-1)^r` repeated-block theorem without assuming cluster decoupling or a simple first Newton root. This is a family theorem in arbitrary degree, not a fixed-rank experiment.

## Exact falsifier to the next attempted criticality extension

The tempting statement

    replace D(x) by any nonconstant R(x,xy)
      ==> an affine critical point still exists

is FALSE even with the same first block `F=h-1,L=z-1`.

Put

    P0=xy^3-y^2-y,
    P1=P0(x,y+x),
    Rextra(x,z)=3z^2+3x^2z+x^4-2z-x^2-x.

Exact expansion gives

    P1=P0+Rextra(x,xy).

Nevertheless

    P1_x-P1_y=(x+y)^3,
    P1_y(x,-x)=-1.

Thus the gradient of P1 never vanishes: any simultaneous zero would first require y=-x and then contradict -1. The remainder is nonconstant and polynomial in the literal allowed variables x,xy.

This is a falsifier of the stronger CRITICAL-POINT inference, not of the no-mate conclusion. The inverse legal source shear `y -> y-x` sends P1 to P0. If P1 had a polynomial mate, pulling it back by that inverse shear would give a polynomial mate for P0, excluded by note 02. This particular mixed remainder is therefore consumed completely by a legal reduction. There is no theorem that arbitrary mixed remainders admit such a reduction, much less one decreasing a well-founded invariant.

For arbitrary R(x,z), the native derivatives acquire `x R_z` in P_y and `R_x+y R_z` in P_x. For F(z,h) rather than F(h), P_y also acquires `z F_z`. These are genuine coupled terms: they change the critical polynomial, its root behaviour and the norm at infinity. The no-zero-at-infinity argument of note 02 has not been proved with these terms. Dropping them would contradict the explicit P1 control.

## Literal composition with U2 and P1

The integrated U2 BP theorem requires an actual polynomial presentation with one designated unsaturated row and every other row divisible by the displayed power of its boundary polynomial. A generic expansion of the family in note 02 has rows `c_i y^(i+1)L^i`, and arbitrary further R(x,xy) or z-dependent block coefficients need not supply BP's literal divisibility. I did not relabel these rows as saturated or treat rectangular support as divisibility. Note 02 is a new all-branches exclusion for its own exact family; it is not a universal producer of BP's hypotheses.

P1's individual-place result says that the unrestricted differential principal-part cokernel is the ordinary residue. Once a rational primitive exists, all higher local principal parts can be exact. Consequently the norm identities were not converted into a nonexistent extra local annihilator. Opposite residues at different punctures have not been summed to claim local regularity. A sum of conjugate trace-dual products can cancel even when an individual product has a pole; that does not prove original polynomiality or remove a base-parameter denominator.

The E2 binomial controls explicitly retain the rational primitive

    P=x^((m-1)ell)y^m,
    Q=xy/(((m-1)ell-m)P),

when its scalar denominator is nonzero. In the same-field model `w=x^ell y`, the primitive is `x^(1-ell)w/(((m-1)ell-m)p)`. These controls pass exact differential identities but remain outside C[x,y]. No universal denominator-removal conclusion was drawn from them.

## Secondary RNS interface

The pinned-main U5 residual equation was read with its literal rectangular supports and its nonlinear mixed bracket. Neither note 01 nor note 02 proves that an arbitrary RNS solution is in the MC family, has a BP-isolated unsaturated row, or violates a trace identity. RNS was not assumed to be the primary environment or an all-input normalization inside this worker's proof. Its terminal node remains open.

## Four-inverse consumer: input is still absent

The integrated original-degree-one consumer was read at

    research/general-pq-carry-20260911/r15/p1-residue-principalpart/
      05-degree-one-and-four-inverse-assembly.md.

Given `C(x,y)=C(P,Q)`, it expresses x and y as reduced target rational functions. Coprime target numerators and denominators remain coprime after Keller pullback, so the denominators must be constants. This constructs polynomial A,B with `A(P,Q)=x`, `B(P,Q)=y`; injectivity of the target substitution then proves `P(A,B)=U` and `Q(A,B)=V` separately. This worker did not produce the missing field equality for arbitrary input, so those four unrestricted identities have not been claimed.

All four identities ARE verified separately on the constant-L automorphism controls of note 02. They deliberately test the essential nonconstant-L guard, not the terminal theorem.

## Reproducibility and review boundary

Run from the repository root, without Python optimization flags:

    python research/r17/arbitrary-rank-last-row/verify.py

Executed with Python 3.13.5 and SymPy 1.14.0. Result: 657 exact assertions PASS, including seven full critical-norm resultants, six determinant/trace/index cases, repeated-root and zero-coefficient controls, rational primitives, twelve separate inverse identities, and the mixed-remainder legal-shear falsifier. The output is `verification.json` alongside the script.

Executed script SHA256:

    aff8906c63036e8e889ba97beaf8cf3547c304b341a1bfca73950bb98a6a593f

The initial MC-only run had 607 checks; the final 657-check run adds the determinant and mixed-remainder tests. Experiment hypotheses were recorded before their execution; E1-E3 are in the initial committed frontier, with E4/E3b in `experiment-log.md`. The written all-degree proofs, not the sampled degrees, justify the AUTHOR-PROOF statements.

No full repository gate, upstream checker replay, Lean build, independent hostile review, or terminal proof-graph promotion was performed. Main and sibling branches were not written. All work products are confined to this assigned branch and `research/r17/arbitrary-rank-last-row/`.

OPEN
