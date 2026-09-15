# R8-7 handoff: self-contained corner input and translated-atlas assembly

**Hypotheses/status.** Characteristic zero; actual polynomial Keller standard pairs with coprime 1<m<n for the small-corner theorem. Fractional L_l pairs occur only at explicitly tracked intermediate root cuts. All new R8 results are **AUTHOR PROOF, independent review pending**. Intended recipients: controller, R2/assembly, H9/H10, and Lean. Nothing has been promoted by this delivery.

## Mathematical delivery

The local delivery `r8-assembly-r2-self-contained-astra-20260916.md` gives a self-contained replacement for the corner inputs actually consumed from GGV 2.6, 5.16, 5.20, 6.1, 6.4 and 7.11 at the written scopes. In particular:

1. The auxiliary [E,p]=p is constructed by a finite-dimensional leading-form argument for the locally nilpotent derivation [.,P] on C[P,Q]. It is first E=gp/[g,p]; weighted Euler gives

       a E_x-c E p_x/p=sigma*y,
       a E_y-c E p_y/p=-rho*x.

   A pole of order t>0 along a factor of p of multiplicity M would have coefficient -(a*t+c*M), impossible for positive weights. This includes the axes in the polynomial version.

2. The complete face equation and the strict root multiplicity inequality are derived from that auxiliary, retaining all roots. A rational-primitive argument proves that a multi-root face has no homogeneous commutant of the auxiliary weight.

3. The fractional first-corner obstruction l-a/b>1 or gcd(a,b)>1 is proved, including finite termination of the single-root translations. The finite continuation bound is k<=d*l*(l*b0-a0)+1/b0. The factor d matters: the two small-case bounds are 9 and 13/2.

4. The small polynomial corner theorem uses an independently enumerated eleven-row lattice list and five multiplicity strata. The mixed d4 partition (2,1) is excluded through (6/4,2)->(7/8,1); (6,12) is excluded through (10/3,4)->(8/3,3). The two remaining rho=2,h=1 cases transfer by x=X^2Y,y=X^-1, determinant one, to already excluded smaller rows. That transfer uses the ORIGINAL POLYNOMIAL hypothesis; it is not asserted for arbitrary Laurent source x exponents. The only survivor at u+v<=20 is the triple (4,12) corner.

The coverage note is `r8-assembly-atlas-coverage-astra-20260916.md`; the requested full dependency document is `docs/jc2-assembly.md`. Both are present in the complete local plain-text delivery produced by this worker.

## Reused work, not duplicated

The now-reviewed `r7-jc2-universal-bridge-author-proofs` supplies the constant polar endpoint after x->x+1, the inverse binomial marks and the two projections. Its scope was checked in the current main graph, which supersedes the older AUTHOR PROOF header in `docs/jc2-universal-bridge.md`. No new proof of that bridge is claimed here.

The main H6 chart algebra and U1 all-strata normal form are reused at their reviewed scopes. The R1-based assembly does not identify degree-sum minimality with GGV's B-minimality. It does not use the stronger historical C_N pruning rules unless they are separately imported: Cwide_N is an explicitly larger necessary envelope based only on R2. H9/H10 must cover that envelope or explicitly the actual R1/R2 image, not merely a smaller finite table.

## Requests to consuming lanes

H9 must produce any AS(c;E_-) or contact/exit certificate it uses. The bridge supplies E_- but not AS. H9 must also specify an adapted coordinate/filtration: the literal deg_z equality is not r-collapse. H10 must consume the same actual marked pair, both endpoint blocks and all residual rows. The assembly's two open theorem contracts do not silently widen an existing fixed-H5 result.

For Lean, after independent review the algebraic lemmas and the finite table can replace the corner portion of `Corner/GGVCorner.lean`'s imported interfaces. The Section-8 family interfaces and the B16 active-gcd bridge are NOT replaced. No Lean file was written or compiled, and the immutable challenge was untouched.

## Validation and delivery

`check_r8_assembly_r2_coverage.py`: 573 exact assertions, final delivered run 4.981 seconds. Includes the complete d4 and Type-II (alpha,beta)=(3,5) identities, both component ratios (2,3) and (3,5), every coefficient of an inverse binomial transform with zero entries, source-ring/congruence controls, the named completion, the descended finite-row family, the canonical (32,48) fixture with J_11=486r^4 and J_2(0)=-1683/8, compositions, automorphisms and Abhyankar.

No rational Groebner basis was run. The first harness invocation encountered only a structural-equality mismatch between expanded and factored Abhyankar coefficients; it was replaced by computing their difference. The mathematical identity and all predeclared predictions were unchanged. The complete repository gate and independent review were not run.

Connector delivery branch: `worker/r8-assembly-r2-coverage-gpt-5-6-sol-20260916`. The branch was created from main `4a7add6104d021c2f2f3b0e903f66d15096b56c9`. This handoff is the first connector-pushed checkpoint; remaining complete files are to follow on the same branch.
