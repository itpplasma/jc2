# R8 mixed low-coordinate support certificates

**EXACT COMPUTATION**, characteristic-zero conclusions at the stated finite degrees only. Branch: worker/r8-resj-ten-generator-fitting-support-gpt-6-astra-pro-20260916. Previous substantive checkpoints: 43281b3 (actual presentation), 64b01b2 (axes), 81a5658 (all-d sharp cubic theorem). The exact presentation theorem and the high-section theorem remain AUTHOR PROOF inputs, not independently promoted.

## Hypotheses and conclusion

For each d=10,11,12,13, let r<h be either (1,2) or (d-5,d-4). Retain q_r,q_h,u=q_(d-3),v=q_(d-2),c=mu3 and set ONLY the other low coordinates to zero. Then this entire five-variable section of the actual residual algebra has finite characteristic-zero colength, at BOTH leading roots. Consequently its support over K[q_r,q_h] is exactly the origin, and its zeroth Fitting ideal has radical (q_r,q_h).

This excludes mixed points on these eight coordinate planes, not just sampled values or the two axes. Every zero stratum inside each plane is retained. No equality between miner c=mu3 and Route-B jet c is used. No full-origin-support statement at any d follows from testing only these planes.

## Exact graded matrix construction and lifting

Use the full polynomial matrices M_u,M_v,M_c and seed columns from r8-ten-generator-fitting-presentation-20260916.md, with both low variables indeterminate. For a weight T, list all basis elements

    q_r^a q_h^b e_i,  r*a+h*b+wt(e_i)=T.

The relation columns are ALL available ordered products

    q_r^a q_h^b M_u^alpha M_v^beta M_c^gamma S_j,
    0<=alpha,beta,gamma<10,

of the matching total weight. Only products of weight <= the chosen search bound are needed. Entries are constructed from the corrected original square, retaining both low polynomials. Thus this is a finite K-linear presentation of the homogeneous component, not a fraction-field computation in the low variables.

At a split good prime, select a full square minor by exact modular elimination. Every division in the construction is a scalar pivot; the checker asserts each is nonzero in the residue field, including all seven border-rule normalizations. Hence the complete straight-line construction is defined over a localization of Z[w]/(w^2-3d) admitting this reduction. A nonzero reduced minor proves that its characteristic-zero lift is nonzero. This is an exact spanning certificate, not promotion of a modular rank deficiency. At d=12 the two rational field factors w=+6 and w=-6 are checked separately; in the irreducible quadratic cases a nonzero field element also remains nonzero under conjugation, and both reductions are nevertheless checked.

The ten-state special fiber has top weight 3d-6. Above that weight the section M satisfies

    M_T=q_r M_(T-r)+q_h M_(T-h).

Therefore a full-rank window of h consecutive weights beginning above 3d-6 proves all later components zero. This is the stopping rule, not an extrapolation of Hilbert data.

## Certificates

For (r,h)=(1,2), the two consecutive zero weights and their exact selected minor residues are:

| d | prime | weights | dimensions | root index 0 minors | root index 1 minors |
|---|---|---|---|---|---|
|10|30071|41,42|147,154|15741,15644|19842,7070|
|11|30071|43,44|150,155|9881,11295|14323,29881|
|12|30071|46,47|158,161|22846,29650|959,8241|
|13|30089|49,50|164,169|21035,5328|26091,23599|

Root indices follow sorted roots of w^2=3d modulo the displayed prime. They are not identified with a preferred real sign. These are UPPER bounds on the characteristic-zero top weight; ranks below the window are not promoted to exact Hilbert dimensions.

For (r,h)=(d-5,d-4), both roots give full windows:

    d=10: 37..42; d=11: 37..43; d=12: 41..48; d=13: 43..51.

The checker prints and exports every selected column label, multiplier, pivot row and determinant residue. Example commands:

    python3 check_r8_two_low_window.py --d 12 --r 1 --h 2 --maxweight 47 --root 0 --out d12-plane0.json
    python3 check_r8_two_low_window.py --d 12 --r 1 --h 2 --maxweight 47 --root 1 --out d12-plane1.json
    python3 check_r8_two_low_window.py --d 13 --r 8 --h 9 --prime 30089 --maxweight 51

Every individual finished run is under one minute. The defining square is independently reconstructed in ascending y-powers by the core checker. The finite minors are not a substitute for an all-d derivation.

## Failed computational strategy, then replacement

**FAILED ROUTE (implementation strategy, not a mathematical impossibility):** direct characteristic-zero polynomial Euclidean closure after normalizing q_r=1. At d=12,(r,h)=(7,8), it did finish, producing all ten unit vectors in the relation module over Q[q8] using scalar divisions only. But at d=12,(1,2) and at d=10,(5,6), the same eager polynomial elimination exceeded the bounded run cap before a certificate. No result is inferred from those aborted runs. The graded finite-minor method above replaces it and finishes both of those sections without dividing by a low polynomial.

A batching run also reached its cap after already completing d10 both roots and d11 root0; d11 root1 was rerun alone with the certified shorter window and passed. The initial choice p=30071 does not split w^2=39; the checker rejected it BEFORE any d13 calculation, and p=30089 was used. These are recorded implementation/prediction corrections, not omitted mathematical strata.

## First gap and controls

The actual arbitrary mixed low-coordinate support, including planes not listed here and points with three or more nonzero low coordinates, is not settled. There is no all-d recurrence for these selected minors in this note. The next obstruction analysis distinguishes the seven-row border quotient from the full residual algebra: they have the same ten-state fiber but very different possible support. No main/max, other worker file, canonical contract or dashboard is changed.
