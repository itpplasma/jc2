# Fixed-F linear mate searches and exact duals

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
