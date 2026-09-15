# R8 exact axis Fitting ideals, d=10,11,12,13

**EXACT COMPUTATION**, characteristic zero, all 60 low-coordinate axes at both leading roots. The univariate module algorithm and its interpretation below are **AUTHOR PROOF**, unreviewed. Source branch: worker/r8-resj-ten-generator-fitting-support-gpt-6-astra-pro-20260916; preceding checkpoint 43281b3dc4cb8f6f45e683181e8285f7d221b2cc. The actual presentation is defined in r8-ten-generator-fitting-presentation-20260916.md.

Hypotheses: corrected miner algebra A_d, d in {10,11,12,13}, c=mu3, b=mu2, all high variables u,v,c unrestricted. Let

    M_(d,r)=A_d/(q_i: 1<=i<=d-4, i!=r), s=q_r.

Conclusion: M_(d,r) is supported only at s=0. We compute its EXACT zeroth Fitting ideal and annihilator, not just a generic rank or a nonzero minor. No statement about a base point with two nonzero low coordinates follows.

## 1. Exact univariate relation basis

Normalize s=1 only to compute constant coefficients. Each homogeneous column v of weight W has entries

    v_i(s)=a_i s^((W-w_i)/r),

where a_i is its value at 1; nonzero entries necessarily have W-w_i a nonnegative multiple of r. Therefore its full polynomial lift is recoverable from W and its ten constants.

Process the actual commutator/residual seed columns in increasing weight. Retain a column only if its vector at s=1 is independent of previous retained columns. Whenever a column is retained, enqueue its three matrix images, with their actual increased weights. When eliminating a dependent column of weight W against a previous one of weight V, a nonzero coefficient can occur only for W=V mod r, and W>=V by queue ordering. Lift the scalar elimination coefficient a to a*s^((W-V)/r). This is polynomial elimination, not localization at s.

At most ten columns are retained. A discarded column and every one of its matrix images are polynomial combinations of retained columns and their images. When the queue empties, the retained columns generate the invariant closure of the seeds. If ten columns have been found, all later columns reduce polynomially, because their weights are no smaller. The checker nevertheless verifies explicitly that EVERY seed and every matrix image of each retained column reduces with nonnegative integral exponents. Thus the selected ten columns are a B=k[s]-basis of the relation submodule N, not just a fraction-field basis.

Write W_j for the ten relation weights and w_i for the ten generator weights. The resulting square presentation has determinant a*s^L with a!=0 in the exact coefficient field and

    L=(sum W_j-sum w_i)/r.

Therefore Fitt_0(M_(d,r))=(s^L), and dim_K M_(d,r)=L. The latter is length of the entire axis section, NOT length ten of its s=0 fiber.

Invert the constant ten-by-ten matrix at s=1 over the coefficient field. If a_ij is the expansion coefficient of e_j in relation column i, its polynomial coefficient for s^n e_j is a_ij*s^(n+(w_j-W_i)/r). Thus

    Ann_(K[s])(e_j)=(s^N_j),
    N_j=max(0, max_(a_ij!=0) (W_i-w_j)/r).

The checker verifies all congruences and obtains all ten N_j. Because A is a unital algebra, Ann(1)=Ann(M); this is separately checked by N_0=max_j N_j. This inverse-matrix computation is legitimate only AFTER the exact polynomial relation-basis certificate above.

## 2. Frozen characteristic-zero results

In each row entries are ordered by r=1,...,d-4. The results agree at BOTH roots, which are checked separately, including the two rational roots w=+6,-6 when d=12.

| d | Fitting exponent L = exact axis-section length | module annihilator exponent N_0 |
|---|---|---|
|10|170,88,57,45,35,30|32,17,11,9,7,6|
|11|168,84,57,43,34,29,25|34,17,12,9,7,6,5|
|12|168,87,61,44,34,31,25,23|36,19,14,10,7,7,5,5|
|13|170,85,57,43,37,30,26,23,21|39,19,13,10,9,7,6,5,3|

For example, d=10,r=6 has Fitt_0=(q6^30), Ann(M)=(q6^6). The earlier determinant q6^53 was a valid nonminimal minor, not the Fitting generator. No mathematical claim from that checkpoint is retracted.

Commands (one degree per run):

    python3 check_r8_axis_fitting.py --d 10 --out axes10.json
    python3 check_r8_axis_fitting.py --d 11 --out axes11.json
    python3 check_r8_axis_fitting.py --d 12 --out axes12.json
    python3 check_r8_axis_fitting.py --d 13 --out axes13.json

Each JSON records the exact nonzero determinant, seed/word labels, relation weights, all ten annihilator exponents, and both roots. The core reconstructs every residual from the corrected original square and checks it independently by ascending-y convolution. No modular arithmetic was used for this table. The --prime option is scouting only and never supplies this characteristic-zero conclusion.

## 3. What the computation does not prove

All coordinate-zero strata WITHIN each stated section are retained: s=0 is the original length-ten fiber and s!=0 is excluded by the exact monomial determinant. Coordinates outside the section are set to zero only for this finite computation; the all-d presentation retains them.

The decrease of the q1-axis length from 170 at d=10 to 168 at d=11 is a warning against a naive monotone/free tower or extrapolated recurrence. No recurrence in d has been proved. No full multi-coordinate Fitting ideal has been computed here. B16, the all-d origin-support theorem, and even full finite colength at d=10 remain unproved by this checkpoint. Subsequent steps must use the actual mixed low-coordinate relations.
