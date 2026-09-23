# Independent review: nodal differential and aggregate no-go

VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.

REVIEWED SCOPE: The corrected Keller differential, pointwise plane conductor equations (A), the reduction of their aggregate to the existing nodal-fibre count (B), and the exact localized-surface sign control. No original NQ boundary-data production or all-degree exclusion is established.

FIRST BAD BRIDGE: None within that scope. The positive-sign alternative fails already at the wedge coefficient, which is minus P+eta, not plus P+eta.

## Frozen inputs

Base commit `7fd12672774d596936d5a1bb151a10fa588ccc49` exists. Candidate patch SHA-256 `c2847e12a7dcc84c274f28e3be25a59a9e84af1e4c50aed8615cf29c02389e4b` and proof SHA-256 `049a1d2ef94c0b0301409e75584d2bd9d7d8128465cbfa254cdbb254bd35cd8e` match. The new-file patch reconstructs the proof byte for byte. All seven pinned dependency hashes match. Review is against that base plus patch, not an assumption that the shared checkout remains at the base. I fetched origin and inspected status; no authority files, index, commits or pushes were changed.

## Independent reconstruction

The target parametrization x=t², y=t³+eta*t has g_x=-(x+eta)(3x+eta) and g_y=2y. Substituting into dg wedge dt gives -(x+eta) dx wedge dy. Consequently f{H,t}=-kappa(t²+eta). Evaluating the tangent field H_u partial_f-H_f partial_u gives dt(V)=-{H,t}; thus kappa(t²+eta)df=fH_u dt. This verifies both signs independently of the claimed final expression. Dividing meromorphically gives the residue differential omega=f dt/[kappa(t²+eta)]. Where a denominator in df/H_u is identically zero on a component, the equivalent residue expression -du/H_f is understood instead; this is standard notation, not an extra hypothesis.

Here is a local check of the infinity coefficient in adjunction. In the Y=1 chart put x=X/Y, z=Z/Y and h(x,z)=z^m H(x/z,1/z). Along h=0, H_f=z^(1-m)h_x and -du=z^(-2)dz. Therefore omega=z^(m-3) dz/h_x. The residue generator dz/h_x has order minus the branch conductor exponent on the normalization of a reduced plane curve. The other projective chart gives the same conclusion. This proves the displayed divisor identity with the conductor of the entire reduced curve, including intersections of different components; it is not merely the conductor of each component separately.

At a boundary branch, ord(f)=lambda-rho. At a finite nonnodal target value the right-hand differential has order lambda-rho+e-1; at a nodal value it has order lambda-rho-1 because ord(t²+eta)=e; at infinity it has order lambda-rho+k-1. Equating each to (m-3)rho-c gives precisely the three equations (A). In particular the omitted nodal index cancels completely. Constant nonzero kappa is essential to these formulas; a varying Jacobian adds its order.

The source-line identity also follows directly, without a boundary hypothesis: at f=0 the Keller identity reads (3u²+eta)P_f-2u Q_f=kappa, so differentiation of g(F)=fH yields H(0,u)=-kappa(u²+eta). Thus both line intersections are simple, f is not a component of H, and Bezout gives total boundary line contact m-2. The line-at-infinity contact total is m. These statements require no irreducibility of H.

Write S=sum over B_0 of e. Direct summation of (A) gives

    2 delta_infinity = m(m-2)+r-R+S-n-(m-2).

The affine normalization is unramified because the original map is étale and normalization separates the two nodal branches. Hence R=n+r+2G-2q. The reduced, possibly reducible plane genus formula gives 2G-2q=(m-1)(m-2)-2 delta_affine-2 delta_infinity-2. Substitution leaves exactly S=2n-2-2 delta_affine.

This aggregate is redundant: the only affine singularities of H are ordinary nodes over the target node, while H is smooth at its two intersections with f=0. The complementary branch at u=u_0 has t=-u_0. Thus each of t=a and t=-a has 1+delta_affine affine preimages, each of index one, so each omitted fibre has index n-1-delta_affine. Summing is (B). Completion to P¹ is finite; no assertion of properness of the affine map was needed.

## Independent exact control

`oracle.py` starts with the polynomial P,Q on C* times A¹, independently differentiates their determinant and computes H by exact division of g(P,Q) by f. It substitutes the explicit normalization, verifies both target coordinate identities, and checks the corrected differential as a rational-function identity for all z. The wrong-sign expression at z=3 is 560/81; each corrected side is 280/81. The run passed and is recorded in `oracle.log`. This is an exact behavioral check of the source functions, not a patch-consistency test.

The source is localized at c, and its Jacobian 3c/2 is a nonconstant unit. It is not an original-plane constant-Jacobian counterexample and cannot be used to validate (A) without the additional Jacobian divisor. Its previously reviewed unramified nonproper normalization remains a valid control against curve-only properness arguments.

REPLACEMENT ARGUMENT: None required.

CONDITIONAL SUFFIX THAT SURVIVES: Actual branchwise conductor and line-contact data could be inserted into (A); this review supplies no such data.

UNNECESSARY DEPENDENCIES: The specialized key-root, Galois and dicritical weight packages are contextual controls, not prerequisites for this local adjunction and nodal-fibre reconstruction. Étaleness, the explicit nodal line restriction, reduced plane adjunction and Riemann–Hurwitz suffice.

NON-CLAIMS: No NQ branchwise application, new h_N exclusion, row-8c closure, universal proof or Keller counterexample. The no-go retires only exclusion through the aggregate of these equations and the already listed counts. It does not retire the pointwise equations or other global information.

REOPENING CONDITION: Supply the actual original-plane NQ branch conductors and contacts (or rigorous bounds strong enough to contradict (A)), including omitted places over both nodal parameter values. Degree and total line contact alone do not supply them.
