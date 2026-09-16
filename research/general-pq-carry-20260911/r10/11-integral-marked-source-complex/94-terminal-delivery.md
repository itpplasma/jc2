# R10-11 terminal delivery and remote handoff

2026-09-15. Remote worker branch:

    worker/r10-11-integral-marked-source-complex-20260915

Base main used by this lane:

    2eee20e8262c66033c8242ba76061f175d71436d

This file records the final extension of the integral-marked-source lane
performed after the original README handoff.

## New terminal commits

1. `de542545b56143d99291fcb48999fc71f363eabc`
   - adds `10-complete-smooth-family-cokernel.md`;
   - computes the whole cokernel for `P_s=x+x^(s+1)y`:

         C[x,y]/J(P_s,C[x,y])
           ~= C[P_s]*[x^s] direct-sum C[P_s,P_s^-1]/C[P_s];

   - identifies `[1]` with `P_s^-s/s` in the local-cohomology summand;
   - proves every finite physical-base module target kills that entire
     divisible summand.

2. `dd8ce1a83133c3a5cba257ec4e57ad624120f25a`
   - adds `check_complete_smooth_family_cokernel.py`;
   - exact symbolic checker for the explicit monomial adjoint, R-linearity,
     source pole, derivative image and smoothness controls.

3. `959013e2f43351f4744c375f9fe440a03d80279b`
   - adds `11-primary-strategy-no-go-and-exact-replacement.md`;
   - proves the requested single finite `C[P]`-module additive strategy is
     impossible in its stated category;
   - freezes the exact three-layer replacement:
       (I) finite coefficient-base source plane / literal marked complex,
       (II) vertical local-cohomology polynomial-descent obstruction,
       (III) complete nonlinear incidence/Koszul object.
   - maps all five mandatory calibrations into this replacement.

4. `a1ad17d8c89132719909b0b5c2d6f1b22875db01`
   - adds `93-complete-cokernel-replay.md`;
   - records `PASS 2946 exact checks` for the new cokernel checker.

## Mission verdict

The primary request for ONE finite additive physical-base class has a
rigorous negative answer, not merely a failed experiment:

- a nonzero bounded literal primitive space cannot be a finite `C[P]`-module;
- the smooth family above has a nonzero integral source in a divisible local
  cohomology tower invisible to every finite `C[P]`-module-valued linear map;
- on the actual coprime corner the unchanged affine marked source class has
  a nonzero constant term and is not canonically `kappa` times a fixed class;
- B16 and positive-contact controls require nonlinear graph/all-row data.

The exact replacement invariant has therefore been developed and tested.
For a fixed supplied generic primitive it gives a reversible decision chain:
vertical pole removal -> literal marked membership -> nonlinear incidence.
It uses no forbidden `C(P)` enlargement of the literal support.

## Universal boundary

This delivery does **not** claim the remaining all-corner theorem

    R_inc[1/kappa]=0

for every actual H9/H10 incidence. Proving that statement, or an equivalent
all-corner nonvanishing statement in the faithful replacement tower, would
close the two open assembly arrows and imply unrestricted JC2 at the
foundations recorded in `docs/jc2-assembly.md`.

Thus the lane is terminal for the requested single-class strategy and for
its exact replacement construction, while the universal Jacobian-conjecture
nonvanishing theorem remains mathematically open. No main/max/sibling branch
or project status registry was modified.