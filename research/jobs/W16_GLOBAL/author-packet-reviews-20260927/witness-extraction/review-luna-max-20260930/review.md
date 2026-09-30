# Independent Luna MAX review: restricted witness extraction

Date: 30 September 2026. Candidate frozen at commit `b748b5ac9a1cd6c8aa0c63a83ed0c86612415792`, blob `4f32a4558d792cbbbadb318590f102e6e83fae5a`.
Reviewer route: the controller reports an accepted `spawn_agent` invocation requesting `gpt-6-luna`, reasoning effort `max`, and `fork_turns=none`; serving identity was not independently queried.

VERDICT: PASS

REVIEWED SCOPE: For every integer d>=1, the bracket map is injective on `exterior^2_C W_d`; each nonzero constant fiber there is a singleton of rank eight; no pair in `C+W_d` has nonzero constant Jacobian; and the same conclusion holds for polynomial recombinations of any fixed two elements of `C+W_d`.

FIRST BAD BRIDGE: None inside that scope. Inferring injectivity on `exterior^2_C I_d`, reducing every pair of `I_d` to `C+W_d`, or extending the two-generator chain-rule argument to expressions in three or more selected generators is unsupported and is outside this PASS.

## Independent reconstruction

Put `h=H`, `k=K`, `X=k+c`, `v=V`, where `c=2^(2d)`. In the original field,

`x=X/h^(2d)`, `y=v/h^(3d)`, `v^2=X^3+h^(6d+1)`, and `J(h,k)=-2v h^(-d)`.

The nonzero Jacobian makes h,k algebraically independent. The polynomial `X^3+h^(6d+1)` has odd degree three in k over C(h), so it is not a square in C(h)(k); hence 1 and v are linearly independent over C(h,k).

For `E_i=h^(a_i)F_i` and `O_j=v h^(b_j)G_j`, direct chain rule gives (6a)-(6c) of the candidate. In particular the mixed bracket has terms

`h^(a+b-d-1)(-2X^3 A-3aX^2FG)` and `h^(a+b+5d)((6d+1)F'G-2A)`,

and the odd-odd bracket has terms

`v h^(a+b-d-1)(-2X^3A-3(a-b)X^2FG)` and `v h^(a+b+5d)(-2A-(6d+1)(FG'-F'G))`,

where `A=aFG'-bF'G`. These follow from `v_h=(6d+1)h^(6d)/(2v)` and `v_k=3X^2/(2v)`, substituting the quadratic relation for v. Thus coefficient comparisons in h and in `{1,v}` are valid. Also `deg(T)=5d`, `deg(R)=2`, `deg(f)=2d+1`, `deg(g)=3d`, and

`tau=lc(T)=lc(R)=(-1)^(5d-1) binom(5d+1,2)c^(-5d-2) != 0`.

### The 12 odd bracket columns

The listed h-exponent and k-degree are the detecting term after removing v. Slash-paired entries are two distinct columns.

| Columns | h-exponent | k-degree(s) |
|---|---:|---:|
| E0,E1 | 1 | 5d-1 |
| E0,E2 / E0,E3 | -3d | 2d / 2d+2 |
| E1,E2 / E1,E3 | -2d | 7d / 7d+2 |
| E2,E3 | -5d-1 | 4d+3 |
| O0,O1 | -1 | 5d+2 |
| O0,O2 / O0,O3 | -4d-1 | 3d+2 / 3d+4 |
| O1,O2 / O1,O3 | -3d-1 | 8d+2 / 8d+4 |
| O2,O3 | -7d-1 | 6d+4 |

For the six E-E columns, the detecting coefficient polynomials are nonzero multiples of `T'`, `f'`, `(Rf)'`, `(d+1)Tf'+2dT'f`, its Rf analogue, and `R'f^2`, respectively. For the six O-O columns, the low-h coefficient polynomials are

`2dX^3T'+3dX^2T`, `-6dX^3g'-9dX^2g`, `-2X^3(Rg)'-3X^2Rg`,

`-2X^3(dTg'+3dT'g)-12dX^2Tg`, its Rg analogue, and `6dX^3R'g^2`.

Their leading coefficients are, respectively, `d(10d+3)tau`, `-9d(2d+1)`, `-(6d+7)rho`, `-12d(3d+1)tau`, `-4d(9d+4)tau*rho`, and `12d*rho`; all are nonzero. The only extra O-O h-exponents are `6d,2d,3d,-d`. The last meets a detecting exponent only at d=1; there the unique exponent `-7d-1` first forces the O2,O3 coefficient to vanish. This completes independence of all 12 odd columns.

### The 16 mixed bracket columns

The ten non-core columns have these low-h detecting terms. Slash-paired entries are two columns.

| Columns | h-exponent | k-degree(s) |
|---|---:|---:|
| E0,O0 | -d | 2 |
| E1,O1 | d | 10d+2 |
| E0,O2 / E0,O3 | -4d | 3d+2 / 3d+4 |
| E1,O2 / E1,O3 | -3d | 8d+2 / 8d+4 |
| E2,O0 / E3,O0 | -3d-1 | 2d+3 / 2d+5 |
| E2,O1 / E3,O1 | -2d-1 | 7d+3 / 7d+5 |

The leading coefficients are nonzero: `-3` for E0,O0; `-(13d+3)tau^2` for E1,O1; `-(6d+3)` and `-(6d+7)rho` for E0,O2/O3; negative sums of positive multiples of tau (or tau*rho) for E1,O2/O3; `6d` and `6d*rho` for E2/O0 and E3/O0; and `8d(3d+1)tau` and `8d(3d+1)tau*rho` for E2/O1 and E3/O1. For d>=2 these six detecting exponents are distinct. The additional high exponents are `2d+1,3d+1,3d,4d,7d+1`, disjoint from them and from the core exponents `0,6d+1,-6d-1`.

At d=1 the two coincident four-column blocks are settled by exact coefficient minors. In the stated row and column orders, the first raw matrix is `[[0,A],[B,C]]`, where

`A=rho*[[-13,6],[-10,35]]`, `B=[[-9,6],[-6,21]]`.

Its determinant is `(-395 rho^2)(-153)=60435 rho^2 != 0`. For the second block,

`A=tau*rho*[[-56,36],[-15,65]]`, `B=tau*[[-48,32],[-7,47]]`,

so the determinant is `(-3100 tau^2 rho^2)(-2032 tau^2)=6,299,200 tau^4 rho^2 != 0`. The lower-right blocks C do not affect these determinants because the upper-left 2x2 block is zero. This verifies both exceptional minors independently.

For the remaining six mixed columns write `B_ij=J(E_i,O_j)`, `Z=Xk^(5d)`, and

`S=k^(5d-1)[(12d^2+2d+1)k+(12d^2+2d)c]`.

Direct substitution in the mixed formula gives

`B22=S`,

`B32=-6dR'X^4k^(5d)h^(-6d-1)+RS+R'Z`,

`B23=4dR'X^4k^(5d)h^(-6d-1)+RS+4dR'Z`,

`B33=-2dRR'X^4k^(5d)h^(-6d-1)+R^2S+(4d+1)RR'Z`.

The `-6d-1` coefficient of a relation is proportional to `R'X^4k^(5d)(-6d c32+4d c23-2dR c33)`. Since R is nonconstant, it forces `c33=0` and `c32:c23=2:3`. The survivor is `B=2B32+3B23=5RS+(12d+2)R'Z`.

The two other core columns are

`B01=(-2X^3T'-3X^2T)-2T'h^(6d+1)`,

`B10=-3(d+1)X^2T+(6d+1)T'h^(6d+1)`.

Their high-h terms reduce their relation to `D=-(6d+1)B01-2B10`, with `D=(12d+2)X^4E'+(36d+11)X^3E` because `T=XE`. Applying `5+(12d+2)X d/dk` to `EX^3-Rk^(5d)=1` yields `D-B=5`. As `deg(D)=5d+2`, `deg(S)=5d`, and 1 has degree zero, D,B,S are independent. The core has no kernel. The odd and mixed sectors lie in the independent field summands `v C(h,k)` and `C(h,k)`, completing all 28 columns.

## Fiber, decomposability, and chain rule

The finite binomial identity is exact: multiplying the degree-(5d-1) truncation of `(1+k/c)^(-3)` by `(1+k/c)^3` leaves only degrees `5d,5d+1,5d+2`, precisely canceled by `R(k)k^(5d)`. Thus the candidate's

`xi=1/5[-(6d+1)E0 wedge O1-2E1 wedge O0-2E3 wedge O2-3E2 wedge O3]`

satisfies `b_d(xi)=1`. Injectivity makes the nonzero constant fiber the singleton `{kappa*xi}`. Its alternating determinant is `144(6d+1)^2/5^8`; the Pluecker expression `p01*p45-p04*p15+p05*p14=2(6d+1)/25` is nonzero. Hence xi is not decomposable, and no `P,Q in C+W_d` has nonzero constant bracket. The rank bound for a sum of decomposable tensors proves four is the minimum number of W_d-brackets summing to 1.

For fixed `f,g in C+W_d`, the polynomial chain rule gives

`J(A(f,g),B(f,g))=J(f,g) J_(U,V)(A,B)(f,g)`.

If the left side is a nonzero constant, both factors are units of C[x,y], hence nonzero constants, contradicting the restricted result for `J(f,g)`. If `J(f,g)=0`, the left side vanishes. This proves the full two-generator recombination claim without a degree bound.

## Scope and dependencies

The functions belong to I_d by the frozen pullbacks: h and k have Gauss order one; X,V,P0,Q0 have order zero; multiplying by T(k), R(k), or nonnegative powers of h preserves nonnegative order. The current basis is a nonzero rescaling/reordering of the prior packet's basis (`A1=(6d+1)O1`, `A2=-2E1`, `A3=-2E3`, `A4=3O3`). The proof uses only the explicit source embedding and elementary polynomial/derivative identities. No geometric BGV input or external theorem is used. I searched the local canonical literature index for this witness/bracket claim; no relevant imported result is needed, and no PDF review applies.

CONDITIONAL SUFFIX THAT SURVIVES: The full restricted fiber, rank-eight/Pluecker obstruction, four-bracket minimum, and two-generator corollary follow from the fixed W_d basis and source embedding; no further hypothesis is hidden in the coefficient comparison.

UNNECESSARY DEPENDENCIES: None from external literature, geometric realization, or the development checker. The exact algebra above is the proof; finite-rank samples/checker output are not used as all-d evidence.

NON-CLAIMS: No conclusion is proved for the whole intersection I_d or for polynomial expressions in three or more W_d generators. In fact `H wedge H^2` is nonzero in `exterior^2 I_d` but maps to zero, so injectivity cannot be transferred to that larger exterior square. This does not settle whether the whole affine fiber over a nonzero constant contains a decomposable tensor. No reduction of an arbitrary I_d pair to W_d or to a two-generator W_d subalgebra is supplied. R, B, W16, and JC2 remain open.

REOPENING CONDITION: A whole-intersection exclusion needs a separate pair-extraction theorem or direct control of decomposable elements in the full affine fiber; a three-or-more-generator claim needs its own chain-rule/decomposability argument. Neither follows from the present restricted injection.
