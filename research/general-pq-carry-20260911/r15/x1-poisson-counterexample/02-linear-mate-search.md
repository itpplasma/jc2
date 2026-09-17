# Fixed-F linear mate search

The fixed-F equation `{F,G}=1` is linear in the normal-form coefficients of G.
The checker uses exact rational sparse row reduction and returns a left-kernel
identity when inconsistent. It retains both normal-form components after
reducing `w^2` to `w+q^n r`; no q, r or leading coefficient is divided out.

The named F families include q-positive and r-positive terms, mixed w terms,
products and nonhomogeneous supports. The first local cap-4 replay for
`n=2,4,6` has 50 G variables and returns exact nonmembership for every named
F. The cap-8 rehearsal has 162 G variables and again returns exact
nonmembership for all 15 `(n,F)` cases. The cap-8 output is a bounded
diagnostic, not an unbounded theorem.

The sCluster cap-12 extension uses 338 G variables per case and 389, 441,
and 493 retained normal-form rows for n=2,4,6 respectively. It again returns
`EXACT_NO_MATE` for all 15 cases. `scripts/check_cluster_results.py` rebuilds
each of these 15 matrices over `Fraction` and verifies every saved dual on
every input column, so the cluster output is independently replayed rather
than accepted from its status field. This remains a bounded statement.

The cap-16 array uses 578 G variables per case and 645, 713, and 781 retained
normal-form rows for n=2,4,6. All 15 cases again return `EXACT_NO_MATE`; the
independent checker reconstructs and verifies all 15 cap-16 duals over exact
`Fraction` arithmetic. This is still a finite-support diagnostic, not an
unbounded conclusion.

The machine-readable left-kernel certificate has the form

    sum_row l_row * (coefficient row of {F,G}) = 0,
    sum_row l_row * (target row) = nonzero rational.

This certifies that the target constant is not in the image of the fixed-F
linear map for the named finite G support. It does not exclude a different F
or a larger mate support. The exact input generator and cluster job are
`scripts/fixed_f_linear.py` and `scripts/run_linear.sbatch`.

## Predictions before cluster submission

- cap 8 returns `EXACT_NO_MATE` for every named family and every n in
  `{2,4,6}`;
- cap 12 returns the same result with a nonzero rational certificate for all
  15 cases;
- cap 16 returns the same result with an independently replayed certificate
  for all 15 cases;
- every certificate has a nonzero rational right side;
- no candidate F,G is reconstructed, so no native terminal validation is
  triggered by this search;
- higher-cap failure remains only evidence unless the left-kernel family is
  symbolically generalized.

## Independent 27-certificate packet

Status: EXACT-CHECKED BOUNDED NONMEMBERSHIP, over QQ and hence over C for each displayed matrix. No arbitrary-support exclusion follows merely from these matrices. Independent unbounded extensions are in 01 and 05.

Executed in order n=2,4,6. For each n the mate support is exactly all 40 monomials q^i r^j w^k with 0<=i<=4, 0<=j<=3, 0<=k<=1. Both normal-form coefficient rows are retained, including rows outside that input rectangle created by the bracket.

The nine fixed first components are:

    q;
    r;
    q+r+w;
    q+rw;
    q+r+qrw;
    q+w+q^2 r+r^2 w;
    q^2+qr+qrw+r^2w;
    q+r+(2w-1)q^2+q^(n+4);
    q+r+w+q^2r^2w+q^(n+1)r^2.

Thus the search includes mixed q,r,w, positive/negative weights, q-positive and r-positive support, and a nonhomogeneous Poisson-shear calibration. It does not constrain a putative pair to be equivariant.

Every one of the 27 systems returned a rational row functional lambda with

    lambda(M)=0 on EVERY input column,
    lambda(1)=1.

This certifies 1 not in image(M). The complete sparse duals are saved in results/fixed-certificates.json. Each dual entry [i,j,k,c] means c times extraction of the normal-form coefficient q^i r^j w^k. The generating solver checks both identities. scripts/replay_certificates.py independently reconstructs all 1,080 bracket columns and checks the saved functionals, without rerunning or trusting the elimination that found them.

Reproduce discovery:

    python3 scripts/fixed_search.py 2 4 6

Replay the retained certificates:

    python3 scripts/replay_certificates.py

Run these from this packet directory, or use repository-relative script paths. SymPy 1.14.0 was used. No floating point, finite-field inference, omitted zero rows, denominator saturation, or coefficient-parameter inversion enters these certificates.

Universal family information from these tests is kept separate: 01 proves the fixed-q recurrence, while 05 proves weight-halfspace, shear-orbit and constant-coefficient affine-r obstructions. The remaining named mixed F with nonconstant r coefficients receive only their stated bounded certificates here.
