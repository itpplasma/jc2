# Independent Luna review: G25 case-75 source bridge

**Disposition:** INDEPENDENT-PASS-WITH-SCOPE for Proposition G and Proposition L. The first source bridge from an original standard F2/F3 pair to the asserted polynomial pair/support package remains OPEN. This review does not certify a (50,75) exclusion or the H5 numerical floor.

## Frozen inputs

- Base commit: `b454c04101e9c9720838376d6b28ececc89c9d8f`
- Patch SHA-256: `3a5d597fd5af4128b206c10d23841913e111faa82ca806dd3aa4af34ac5e0d7b`
- Proof SHA-256: `5dac4d3d0c8fe47494dfcdc31740beb660dd26569c2826e850568aaae97537fc`
- Primary-source PDFs were read from the frozen paths and their SHA-256 values match `freeze.json`: GGHV17 `1708.07936v1` (`e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb`); GGV17 `1401.1784v3` (`8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`); GGHV14 `1406.0886v3` (`503bfa2366c4459849360b826239dcda2c1275a33449f62a18b979f7d0cd9335`).

## Proposition G: passed at the imported table-row scope

For a standard pair whose complete chain has the cited F2 or F3 initial data, the corner difference is `(4,20)`, so its primitive normal is `(rho,sigma)=(5,-1)`. Theorem 2.20(7) says an original-frame type-II.a step has `A1=A0'`; because the displayed F2/F3 `A1` is not `(1,0)`, the first step is type II.b. Theorem 2.20(8) then gives `l1=lcm(5,1)=5`; since the `l_i` are nondecreasing, the greatest index with `l_t=1` is `t=0`. Theorem 2.20(13) identifies this as the unique type-II.b corner on the original pair and identifies `A0'` as its last lower corner. Thus the starting-triple identification used in the proof is valid. The table is an explicit premise here; I did not re-prove the table’s completeness.

At this corner Theorem 2.20(8) gives

`A1 = (1,0) + (m_lambda/m)(1/5,1)`.

The F2 and F3 table values `(7/5,2)` and `(8/5,3)` therefore force `gamma=m_lambda/m` to be respectively 2 and 3. This is a particular root supplied by the theorem, not a claim about all roots. Proposition 5.16’s lower bound is `(m/l)(a rho + b l sigma)/(rho+sigma)`; after dividing by `m`, the value is `(25-20)/4=5/4`. Hence this root meets that bound. It is nonzero by Theorem 2.20(8). Since the initial `(1,0)` endpoint is `(m,0)` in the unnormalized support, the face polynomial can be written `x^m p(z)`, `z=x^(1/5)y`; integrality of the original support forces the exponents of `p` to be multiples of five. Therefore a nonzero root has five distinct fifth-root-of-unity translates, so `# factors(p)>1`. These are precisely the remaining hypotheses of GGV17 Proposition 5.18. That proposition permits any such root satisfying (5.9); no maximal-multiplicity selection is needed.

The output-exchange statement is valid for the standard `(m,n)`-pair scope: the two face forms are powers of a common face root `R`; a root of multiplicity `gamma` in `R` has multiplicity `m gamma` and `n gamma` in the two faces. After exchange, the ratio component in the new primary face is `n`, so its normalized multiplicity is still `gamma`. In particular, reordering F3 to degree order `(50,75)` does not change `gamma=3`.

## Proposition L: passed as an exact forward-map calculation

For `T_(a,b): x -> x y^a, y -> y^{-b}` on `B=C[x,y,y^{-1}]`, exponent pairs `(i,j)`, with `i>=0` and `j` integral, map to `(i, ai-bj)`. The map is injective, and its image is exactly the finite Laurent sums whose monomials satisfy `k congruent ai mod b`. For `b>1`, `y` is not in the image; on fraction fields the extension has degree `b`, since `y^b` is in the image and `y` is not. The Jacobian determinant is `-b y^(a-b-1)`, so the bracket chain rule gives

`[T(P1),T(Q1)] = -b y^(a-b-1) T([P1,Q1])`.

For `[P1,Q1]=x^2`, this is `-b x^2 y^(3a-b-1)`: `(a,b)=(3,2)` gives `-2x^2y^6`, and `(2,3)` gives `-3x^2y^2`, matching GGHV14 (a2)/(b2). The following shear `x -> x-G(y)` is an automorphism of `B` and sends this to the stated `(x-G)^2` expression while preserving the bracket factor. Thus the article’s word “automorphism” for the two `T` maps is false, but this defect alone does not invalidate a contradiction argument that proceeds only forward from a valid producer to the transformed pair and then derives a contradiction. Conversely, polynomial descent through `T` would require nonnegative recovered `j=(ai-k)/b` term by term; no such inverse/descent is established here.

## First unresolved bridge and scope boundary

GGHV14 `1406.0886v3`, §5 (printed pp. 21–22), explicitly says the first part of its procedure is not proved, then asserts that a hypothetical `(50,75)` counterexample with `A0=(5,20)` has `gamma=2` or `3` and says “Proceeding as in [4, Section 8]” yields polynomial `P1,Q1` of degrees `(10,15)` with `[P1,Q1]=x^2`. The gamma assertion is repaired for the stated F2/F3 table rows by Proposition G. The ensuing producer and support claims are not supplied by Proposition G or by the forward substitutions.

The cited GGV17 §8 starts under its separate `B=16` setup and explicit opposite-face hypotheses (equations (8.1)–(8.3)), including `R0=y(x^4y-lambda0)^3` and `R1=x(x^2y-lambda1)`. Those inputs are not the F2/F3 `(5,20),(1,0)` data. Its operations therefore do not establish the missing implication for this carrier without an additional adapter.

The first bad/unproved bridge is exactly:

`original standard F2/F3 Keller pair plus the compatible root -> polynomial P1,Q1 of degrees (10,15), bracket x^2, with enough support/face data to imply all (a1)-(a6) or all (b1)-(b6).`

This is an OPEN producer, not a refutation of the conditional algebraic suffix. No original-source Laurent-control construction satisfying all of those conditions was found in this packet. Consequently the later coefficient elimination has not been promoted to a full (50,75) exclusion, and the H5 floor remains conditional/open at the project’s stated scope.
