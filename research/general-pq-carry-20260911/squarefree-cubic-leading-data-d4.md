# Squarefree cubic leading data at d=4: the thirteen strata

13 September 2026. **PROVED HERE at the stated leading-data scope;
independent Sol audit PASS, recorded in
`chris-wave-independent-reviews-20260913.md`.** Scope: the reviewed
necessary leading-data conditions of `low-leading-root-budget-and-balanced-squarefree.md`
and `horizontal-cubic-double-root-exclusion.md` at d=gcd(p,q)=4, which is
GGV's gcd(deg P,deg Q)=16 corner. This is a finite classification with
explicit normal forms; it excludes no stratum and constructs no Keller pair.
Original unrestricted JC2 remains OPEN.

Frozen candidate SHA256 `b7b289244c59d79d515b49b8736e0994b1c4cc6337ad2bc094d74a58886aff7b`. Companion checker:
`check_squarefree_leading_data_d4.py` (exact replay only).

Working packet, 13 September 2026, at chris `a17f351`.

TERMINAL CLAIM: classify, up to permutation and nonzero root scale, the squarefree cubic leading data satisfying the stated reviewed necessary conditions with d = gcd(p,q) = 4. This bounded classification is not unrestricted JC2 or existence of an actual Keller pair.

ESTABLISHED: the horizontal scalar equation, three simple roots of H, the two centroid equations, nonnegative rational multiplicities unequal to one summing to three, h | 4, and the local conclusions in low-leading-root-budget-and-balanced-squarefree.md §§1–3.

FIRST GAP: determine whether these necessary conditions leave leading-data strata; after their classification, actual polynomial cusp compatibility remains a separate obligation.

FALSIFIER: a missing denominator-four multiplicity triple; coincident constructed H roots; failure of the scalar equation; failure of a_+ = C or squarefreeness of C; or a reviewed local constraint applicable to a purported survivor and contradicted by it.

FORBIDDEN INFERENCES: h is not d; d is not the ordinary-degree gcd (here that gcd is 4d = 16); the d = 2 exclusion of lambda = 1/2 does not apply at d = 4; centroid regularity does not give immersion; a scalar solution is not a polynomial Keller pair; finite symbolic replay is not a universal proof.

CHECK: prove finite rational enumeration exhaustively, solve the centroid kernel algebraically, impose scalar residues and squarefreeness, and independently replay the resulting exact identities with SymPy.

## Prediction before computation

For d = 4, the local theorem's positive low-root hypothesis d*lambda <= 1 applies among quarter-integers only to lambda = 1/4. Its conclusion is 4*(1-1/4) = 3 >= 2, so that inequality alone excludes no such triple. Half-integer roots lambda = 1/2 lie outside that hypothesis. The enumeration below will not reuse the d = 2 half-integer exclusion.

The scalar equation should be equivalent to matching its three simple-pole residues and its behavior at infinity. The two centroid equations determine the root triple up to scale. Before executing a checker, all proposed survivors and exclusions will be stated explicitly here.

## Exhaustive multiplicity enumeration

Write lambda_i = k_i/4 with 0 <= k_0 <= k_1 <= k_2, k_0+k_1+k_2 = 12. The scalar equation excludes k_i = 4. Then k_0 <= 4, and the remaining possibilities are exactly

- k_0 = 0: (0,0,12), (0,1,11), (0,2,10), (0,3,9), (0,5,7), (0,6,6);
- k_0 = 1: (1,1,10), (1,2,9), (1,3,8), (1,5,6);
- k_0 = 2: (2,2,8), (2,3,7), (2,5,5);
- k_0 = 3: (3,3,6).

This list follows by k_0 <= k_1 <= (12-k_0)/2, with k_2 = 12-k_0-k_1, and deletion of any entry 4. The full list deleted for containing 4 is (0,4,8), (1,4,7), (2,4,6), (3,4,5), (4,4,4). A multiplicity one would require 1/H'(rho_i) = 0 at a simple root, impossible.

The exact minimal h is the least common multiple of the reduced denominators of the lambda_i. Indeed a = product_i (y-rho_i)^lambda_i on its monic Laurent branch, so this denominator clears a power into C(y), and local Kummer monodromies generate a cyclic group of exactly that order. Thus h cannot be freely inflated when all denominators divide two.

For h = 1, the sole allowed triple is (0,0,3). Rationality of a and polynomiality of a^p imply that a is a monic polynomial of degree three. It is a cube (y-rho)^3; depression forces rho = 0. Hence C = a = y^3 is not squarefree. Exclude this triple, without asserting that h = 1 forces tau = 0.

For h = 2 the complete list is

    (0,1/2,5/2), (1/2,1/2,2), (0,3/2,3/2).

For h = 4 the complete list is

    (0,1/4,11/4), (0,3/4,9/4), (0,5/4,7/4),
    (1/4,1/4,5/2), (1/4,1/2,9/4), (1/4,3/4,2),
    (1/4,5/4,3/2), (1/2,3/4,7/4),
    (1/2,5/4,5/4), (3/4,3/4,3/2).

At a positive quarter-integer with lambda < 1, the hypothesis 4*lambda <= 1 selects only lambda = 1/4. The required inequality 4*(1-lambda) >= 2 is then 3 >= 2. Thus the stated local inequality excludes none of these 13 candidates.

## Root kernel and scalar reconstruction

Let (lambda_0,lambda_1,lambda_2) be any listed noncube triple. The two row vectors (1,1,1) and (lambda_0,lambda_1,lambda_2) are independent: dependence would force every lambda_i = 1. Their common kernel is spanned by

    (lambda_1-lambda_2, lambda_2-lambda_0, lambda_0-lambda_1).

Hence rho_i = b*s_i, with b != 0 and a fixed rational root triple s spanning this kernel. For this displayed kernel vector, s_0-s_1 = 3*(1-lambda_2), s_1-s_2 = 3*(1-lambda_0), and s_2-s_0 = 3*(1-lambda_1). Thus lambda_i != 1 ensures distinctness; repeated multiplicities cause no lost stratum.

Put F(y) = product_i (y-rho_i) = y^3+S2*y-S3 and L(y) = sum_i lambda_i/(y-rho_i). The centroid equations and sum lambda_i = 3 give the polynomial identity

    F' - F*L = K,
    K = -sum_i lambda_i*rho_i^2 - 2*S2.

At rho_i its value is (1-lambda_i)*F'(rho_i), which is nonzero. Therefore all three required scalar residues hold simultaneously with

    tau = 1/K,  H = F/K,  C = F+(K/2)*y.

This proves H'-(a'/a)*H = 1, with a = product_i (y-rho_i)^lambda_i, as an identity in the algebraic function field. No sampled identity is used in this proof.

The branch of a is specified at infinity by a/y^3 -> 1. Its Laurent expansion gives

    a_+ = y^3 - (sum_i lambda_i*rho_i^2)/2*y
               - (sum_i lambda_i*rho_i^3)/3.

Since rho_i^3 = -S2*rho_i+S3, the constant here is -S3. Consequently a_+ = C, exactly. The leading coefficients are

    A_p = product_i (y-rho_i)^(p*lambda_i),
    B_q = gamma*product_i (y-rho_i)^(q*lambda_i), gamma != 0.

All exponents are integers because h divides d = 4 and hence p,q. This retains all compatible p,q, every c != 0 and d0 in the source R = x*C-c*y+d0, and all later coefficients and Magnus constants as unresolved data.

### Prediction for the exact table

The 13 noncube triples above are predicted to give nonzero discriminants of C and hence to survive all scalar and squarefree leading-data constraints. The calculation now requested has only two information targets: exact rational coefficients of each normal form and its discriminant. Any zero discriminant will falsify this prediction and be reported as an exclusion.

## Explicit normal forms for all 13 surviving strata

The exact calculation confirms the prediction. The following table is also an explicit finite certificate: each entry is rational and can be checked by multiplication. In every row b is an arbitrary nonzero complex number, the roots are b times the ordered vector s, and the displayed lambda entries correspond in that same order. The subscripts 0,1,2 label positions, not a requirement that a multiplicity or root vanish.

For each row use its k,U,V and polynomial D_b as follows:

    tau = 1/(k*b^2),
    H = product_i(y-b*s_i)/(k*b^2),
    C = y^3+U*b^2*y+V*b^3,
    a = D_b^(1/h) on the monic Laurent branch,
    A_p = D_b^(p/h),  B_q = gamma*D_b^(q/h).

Thus each row explicitly determines tau,H,C,A_p,B_q; At the scalar leading-data level p,q are any positive multiples of four with gcd(p,q)=4; for an actual reduced chart retain all its additional degree and nondivisibility hypotheses. No choice of small p,q here is asserted to realize that chart. The squarefree cubic source is R = x*(y^3+U*b^2*y+V*b^3)-c*y+d0, with c != 0 and d0 arbitrary at this leading-data level. Here gamma != 0. No extra relation among b,c,d0,gamma or later Magnus data is asserted.

| ID | h | Ordered lambda | s = rho/b | k | U | V | D_b = a^h |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H2a | 2 | (0,1/2,5/2) | (-4,5,-1) | 27 | -15/2 | -20 | (y-5b)(y+b)^5 |
| H2b | 2 | (1/2,1/2,2) | (-1,1,0) | 1 | -1/2 | 0 | y^4(y^2-b^2) |
| H2c | 2 | (0,3/2,3/2) | (0,1,-1) | -1 | -3/2 | 0 | (y^2-b^2)^3 |
| H4a | 4 | (0,1/4,11/4) | (-10,11,-1) | 189 | -33/2 | -110 | (y-11b)(y+b)^11 |
| H4b | 4 | (0,3/4,9/4) | (-2,3,-1) | 5 | -9/2 | -6 | (y-3b)^3(y+b)^9 |
| H4c | 4 | (0,5/4,7/4) | (-2,7,-5) | -27 | -105/2 | -70 | (y-7b)^5(y+5b)^7 |
| H4d | 4 | (1/4,1/4,5/2) | (-1,1,0) | 3/2 | -1/4 | 0 | y^10(y^2-b^2) |
| H4e | 4 | (1/4,1/2,9/4) | (-7,8,-1) | 135/2 | -93/4 | -56 | (y+7b)(y-8b)^2(y+b)^9 |
| H4f | 4 | (1/4,3/4,2) | (-5,7,-2) | 27 | -51/2 | -70 | (y+5b)(y-7b)^3(y+2b)^8 |
| H4g | 4 | (1/4,5/4,3/2) | (-1,5,-4) | -27/2 | -111/4 | -20 | (y+b)(y-5b)^5(y+4b)^6 |
| H4h | 4 | (1/2,3/4,7/4) | (-4,5,-1) | 27/2 | -57/4 | -20 | (y+4b)^2(y-5b)^3(y+b)^7 |
| H4i | 4 | (1/2,5/4,5/4) | (0,1,-1) | -1/2 | -5/4 | 0 | y^2(y^2-b^2)^5 |
| H4j | 4 | (3/4,3/4,3/2) | (-1,1,0) | 1/2 | -3/4 | 0 | y^6(y^2-b^2)^3 |

The normalized discriminant is Disc_y(C)/b^6 = -4*U^3-27*V^2. Its values are all nonzero:

| ID | Disc_y(C)/b^6 |
| --- | --- |
| H2a | -18225/2 |
| H2b | 1/2 |
| H2c | 27/2 |
| H4a | -617463/2 |
| H4b | -1215/2 |
| H4c | 893025/2 |
| H4d | 1/16 |
| H4e | -550395/16 |
| H4f | -131949/2 |
| H4g | 1194831/16 |
| H4h | 12393/16 |
| H4i | 125/16 |
| H4j | 27/16 |

Because b != 0 these are universal squarefreeness certificates for the entire scale families. In particular H2c reproduces the balanced formula from the d=2 note. H2a and H2b are reinstated at d=4 because the d=2 local exclusion does not apply.

## Further reviewed conditions and their exact scope

1. **Residue-free centroid regularity.** `low-leading-root-budget-and-balanced-squarefree.md` §1, item 2, and §1.3 prove regularity where 4*lambda < 2. At d=4 this applies precisely to lambda = 0 or 1/4 among these data. The residue-free input itself is `logarithmic-root-trace-primitive-elimination.md` §4.1 with x,y interchanged. The packet in `nonmonic-immersed-squarefree-keller-reduction.md` also gives xi = c/y^2+O(y^-3). None of the 13 triples is excluded by these centroid conditions: each has a root sigma with lambda_sigma > 1, at which xi = c/(y-sigma)^2 supplies a rational, residue-free centroid with the required infinity term, regular at every low root. Moreover -p*A_p*xi and -q*B_q*xi are polynomials because p*lambda_sigma and q*lambda_sigma are integers at least five. This is only a compatibility check for the leading two coefficients. It is not construction of a full source polynomial Keller pair.

2. **Newton-face alignment.** `low-leading-root-budget-and-balanced-squarefree.md` §1, item 1, and §1.2 apply for 0 <= lambda < 1 and only if max(n_P,n_Q) >= 1. They then require n_P=n_Q <= 4*lambda. At lambda = 1/2 or 3/4, this permits aligned maxima up to 2 or 3, respectively. At lambda = 1/4, §1.3 gives the stronger n_P,n_Q < 1. At lambda = 0 there are no polar roots. The actual maxima require lower coefficients, which the leading data do not determine. Thus these statements supply no additional multiplicity-triple exclusion. In particular, the bound is not an assertion of either an integer Puiseux slope or a strict bound when 4*lambda > 1.

3. **Full low-root degree budgets.** The stronger budgets in `low-leading-root-budget-and-balanced-squarefree.md` §§1, 2.2 are also arithmetically feasible at lambda = 1/4. Here sum_E h_E*ell_E = 1 forces exactly one escaping place with h_E=ell_E=1. Then 4 = ell_0+e_E and e_E>1, ell_0>=1 leave exactly (e_E,ell_0)=(2,2) or (3,1). Their pole slopes are 1/2 or 1/3. This proves feasibility of the integer constraints, not existence of the actual places or a characteristic norm. No positive-root strict-budget conclusion applies at lambda=0 or at 4*lambda>1.

4. **Horizontal scalar and active constants.** `horizontal-cubic-double-root-exclusion.md` §§1–2 supply precisely the scalar/residue/depression equations used above; all 13 normal forms satisfy them. `horizontal-corner-comparison.md` §§2–3 additionally identify the first scalar Magnus coefficient as a_(1-p) = kappa*tau/p != 0 and put every other active pre-scalar index in h*Z. With the displayed tau and h, these prescribe the first coefficient and the possible active indices. No reviewed condition here requires an incompatible further index to be nonzero. Arbitrary allowed constants and all later rows remain to be determined, so this supplies no additional exclusion.

The centroid compatibility example in item 1 and the integer possibilities in item 3 are separate necessary-data controls, not simultaneous full Keller realizations. Inferring a full polynomial pair from either is an unsupported step.

## Calibration and exact remaining gap

The cited calibration paragraph of `PLAN.md` at lines 875–909 identifies the cubic chart (alpha,beta)=(1,3) with ordinary degrees (4p,4q), so d=4 means gcd(deg P,deg Q)=16, GGV's remaining B=16 corner. The same recorded published constraints exclude cubic d=2,3,5: ordinary gcd 8 and 12 are below 16, and 20 violates the stated B=16 or B>20 condition. This uses the repository's reviewed calibration as given, without re-auditing external literature or transferring an additional opposite-face constraint into the present coordinates.

**Result and evidence class:** PROVED HERE within this candidate, by finite exhaustive rational case separation and uniform algebraic formulas, the stated leading-data conditions leave exactly the three h=2 and ten h=4 strata in the table. Their exact symbolic verification is replay evidence, not an independent proof of JC2. The imported local theorems remain reviewed repository inputs; this new candidate has not received an independent review or project promotion.

**First unsupported inference:** that any of these scalar leading-data solutions extends to full original polynomial P,Q with the actual source regularity and constant nonzero Jacobian, or conversely that its required cusp is impossible. No such inference is made. The missing task is to exclude or genuinely reduce the full cuspidal models for each of these 13 strata, with every lower coefficient and Magnus parameter retained.

`nonmonic-immersed-squarefree-keller-reduction.md`, its packet and §§1–7, already produce a smaller genuine polynomial Keller counterexample under coprimality of F_r(r,0),G_r(r,0), for F,G obtained by x=c*w^2+r*w^3, y=1/w. Hence a globally degree-sum-minimal counterexample in any surviving stratum must have a common derivative zero on that boundary. Producing a proper original coefficient field or a complete polynomial quotient at those cusps remains OPEN. Neither a leading-data table nor centroid regularity produces the missing immersion/parity hypothesis.

## Checker predictions

`check.py` will print PASS for each of the 13 rows after direct differentiation in the algebraic root field, the two centroid equations, the residues, the positive part at infinity, the minimal Kummer denominator, and the nonzero cubic discriminant. It will enumerate all 19 sorted nonnegative quarter-integer triples of sum three: five containing one must fail the scalar root condition; (0,0,3) must pass a scalar control but fail squarefreeness; the remaining 13 must be exactly the table. A perturbed scalar scale must fail in each survivor. The checker will also verify the two integer budget possibilities. It does not test or claim a full polynomial Keller pair.

## Execution result

Python 3 / SymPy 1.14.0 completed `check.py` with exit status zero. The log `check.log` records PASS for all 13 scale families, all five multiplicity-one exclusions, the integral cube's squarefreeness exclusion, exhaustive enumeration, and both low-root budgets. The checks retained symbolic nonzero b and symbolic p=4m, q=4n for the logarithmic derivatives of A_p,B_q. The centroid check used c=1, with its arbitrary nonzero c extension following by linearity.

All deliverables and the execution log are in the requested scratch directory. No repository file was edited, no state-changing git command was run, and no agent or other model was used. The classification is complete for the specified necessary leading data; cusp compatibility remains the first unresolved dependency.
