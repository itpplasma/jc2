# Uniform shared-end attempt: exact first new checkpoints and open based-braid bridge

Status: OPEN uniform implication; EXACT-COMPUTATION-SCOPED for two degree-nine samples. Author worker r7_shared_end_uniform_low. No independent review requested, no authority change.

## Carrier and consumer

The desired theorem is that generic translates of every pair of polynomially parametrized plane curves of types (2,3) and (2,2s+1), s>=2, have commuting component-meridian normal closures in the actual affine-complement fundamental group. For an actual Keller map whose complete ramified support is this pair, reviewed SE/Lemma G would exclude the source, with arbitrary original affine contacts and finite normalizer Y. The new theorem is NOT proved here.

The source-pinned known inputs are the (2,7) proof and Luna review in ../r7-shared-end-23-27-low/ and SE in ../../coord-20260922/bb5-shared-end-product/. Their finite-stratum conclusion is not silently made uniform. The information sought beyond local controls is a global four-strand braid presentation with stems retained. The decisive plane-specific property would be the two-sheeted x projections of both curves and their distinct infinity orders. The branch-surface control in docs/control-normalization.md has neither this plane-curve carrier nor the reviewed plane source-local SE input, so no three-dimensional transfer follows.

## Uniform elementary reduction

After the same allowed normalizations as the reviewed (2,7) theorem, C1=(t²,t³+alpha*t), and C2=(b+a*u²,E(u²)+u*H(u²)), with a!=0, deg E<=s, deg H=s. At the common infinity point C1 is a smooth graph v=k*u³+..., while C2 has orders (2s-1,2s+1). Thus the contact is min(3(2s-1),2s+1)=2s+1 for s>=2, independent of all translates. The affine intersection count is 3(2s+1)-(2s+1)=4s+2. This supplies SE(A), not SE(B).

Own singularities of C2 are indexed by the zero multiplicity m0 of H and a partition of s-m0 among its distinct nonzero roots. They are A_(2m0) at the origin if m0>0 and A_(2m-1) at each nonzero root of multiplicity m. Each fixed multiplicity stratum is irreducible by the ordered-root parametrization. The same equisingular-family input as the existing proof would propagate one certified global presentation to generic translates of every pair within that fixed stratum. The number of strata is sum_{k=0}^s p(k), and is unbounded. This reduction does not replace the required all-s braid argument.

## Exact s=4 checkpoints

Run commands, each bounded individually by timeout 120 seconds:

    timeout 120 sage check.sage 0 0 > case-0-0.log 2>&1
    timeout 120 sage check.sage 0 2 > case-0-2.log 2>&1

Both exited zero. Over QQ[x,y], put z=x-1/3 and use

    f1=y²-x³,
    f2=(y-2/7-z⁴/5)²-z*H(z)².

Case 0 uses H=z⁴ (A8). Case 2 uses H=z(z-1)³ (A2+A5). Each resultant in y has exact degree 18 and is squarefree, so these are transverse affine-intersection samples. Sage's certified global Zariski–van Kampen routine gives four generators in both cases, with C1 meridians {2,3} and C2 meridians {1,4}. The JSON records retain the full relators and dictionary, rather than only a pass flag.

In BOTH records the first four relations, possibly reordered, are

    [-3,1,3,-1], [2,1,-2,-1],
    [-4,2,4,-2], [4,3,-4,-3].

These are exactly the four mixed generator commutators up to inversion and cyclic conjugation. Hence the two generated subgroups commute and generate the whole group, so they are normal and equal their respective meridian normal closures. In case 2 the remaining two relations are ordinary length-three braid relations on the separate pairs: the full group is B3 x B3. Thus the first new mixed own-singularity resonance does not falsify the desired theorem. No claim is made that these two cases exhaust degree nine (there are twelve C2 strata).

The unchanged known degree-seven result is a positive calibration for the inherited presentation protocol. The independent behavioral evidence here is the certified global topological presentation, with an exact resultant genericity check; neither a finite permutation quotient nor repository-state comparison is substituted. There is no second independently implemented braid oracle for these samples.

## First unsupported bridge, including stems

In one x-fibre take generators a1,a2 for C1 and b1,b2 for C2. At each mutual node, van Kampen gives

    [w*a_i*w^-1, v*b_j*v^-1]=1

for the actual transport words w,v from that node's vanishing path. Infinity contact and the count 4s+2 do not identify those words. The missing uniform lemma must prove, in the quotient by the complete global relations, all four [a_i,b_j]=1, with w,v computed or eliminated in a justified induction in s. Appending internal twists to the degree-seven braid is not justified: increasing s also adds four mutual nodes and changes their stems. This is the precise failed bridge of this attempt. The numerical/certified output at s=4 confirms the desired endpoint but supplies no induction.

An elementary obstruction to erasing stems blindly: in S3 set a=(12), b=(23), g=ba. Then g*b*g^-1=a, hence [a,g*b*g^-1]=1 although [a,b]!=1. This is only an algebraic control on that invalid inference, not a plane complement counterexample and not a Keller source.

A possible reduction worth preserving is H_t(z)=t^s H(z/t), which specializes to a scalar multiple of z^s. A component-marked surjection from the maximal-cusp special group onto the perturbed group, if rigorously established with infinity held fixed, would transfer commutation FROM a proved special product TO other strata. A surjection in the other direction, or knowing merely that the perturbed target group is product, does not prove the special group is product. This packet neither proves that global specialization map nor uses it. Even a valid map would still leave the uniform maximal-cusp based-braid theorem open.

Cheapest falsifier after these successful checks: compute a finite noncommuting quotient of a correctly based global presentation at a new s or stratum. Failure to find literal commutators alone is not a falsifier. Uniformity is OPEN, not refuted. No route retirement or universal exclusion is warranted.
