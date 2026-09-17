# After slope-one exclusion: the exact unequal-slope boundary

17 September 2026. Written only after the slope-one theorem was committed at `86db4e0295c25f6779b97e078db8c8600a31b9f9`. AUTHOR-PROOF for the coordinate identities; OPEN for all-slope RNS exclusion. No new unrestricted theorem is claimed.

## 1. Unimodular chart, with the canonical density retained

For a primitive normal (A,-B), A,B>0, choose integers m,n satisfying

    A*n+B*m=1.

Use the rational bookkeeping chart

    x=t^A z^m, y=t^(-B)z^n,
    t=x^n y^(-m), z=x^B y^A.

This is an isomorphism of Laurent function fields, not generally a polynomial source automorphism. Direct differentiation gives

    dx wedge dy=t^(A-B-1) z^(m+n-1) dt wedge dz.      (1)

Let delta=Bv-Au>0 be the common face weight, a=r*delta, b=s*delta and K=a+b. With P=t^(-a)p, Q=t^(-b)q and the same algebraic E=(a p-t p_t)q_z-p_z(b q-t q_t), the EXACT Keller forcing is

    E=-kappa t^(K+A-B) z^(m+n-1).                    (2)

It is not -kappa t^K except in the slope-one chart. The generic z coefficients may be Laurent polynomials; at a nonzero face root this causes no local pole, but original polynomial support still must be checked separately.

For a p coefficient t^i z^j, its original exponents are

    h=n(i-a)+B*j,
    k=-m(i-a)+A*j.                                  (3)

Thus the literal original rectangle is

    0<=n(i-a)+B*j<=ru,
    0<=-m(i-a)+A*j<=rv.                              (4)

For q replace a,r by b,s. Equation (4), not the old slope-one wedge, is the correct membership test. Setting A=B=1,m=1,n=0 recovers h=j,k=a+j-i.

## 2. The endpoint changes as well

Where the common initial form is p_0=C^r,q_0=C^s in this Laurent chart, put N_tor=K+A-B and W=C^r T_(N_tor). The same corrected/native triangular algebra, with delta replacing d, gives at the complete forcing row

    delta*C*W'+(A-B)C'*W
       =-(kappa/r) C z^(m+n-1).                     (5)

The cofactor term (A-B)C'W is absent only at slope one. One may not copy the affine W conclusion to a different primitive normal. The verifier separately checks the canonical density, full transformed Jacobian, support inverse and this cofactor algebra. No new all-root classification or all-slope no-pair theorem is inferred from (5).

## 3. Why the residue certificate is genuinely slope sensitive

After any additional ramification, write an original fibre branch with y normalized as

    x=tau^(eA) X(tau), y=tau^(-eB), X(0)!=0.

Then

    Res(x dy)=-eB [tau^(e(B-A))]X(tau).              (6)

For A>B this is identically zero for EVERY power series X; for A<B it is a later coefficient whose nonvanishing is not forced by the first-face root. At A=B=1 it is exactly -e X(0), the nonzero obstruction in note 02. This is the precise missing arrow in an attempted all-slope continuation, not an assertion that corrected poles force original poles.

Nor does a legal source automorphism arbitrarily change these residues. If sigma=(sigma_1,sigma_2) has constant Jacobian lambda, the polynomial one-form sigma_1 d sigma_2-lambda x dy is closed and hence polynomially exact (by the same coefficientwise integration as note 02). Therefore its residue is zero at each original place. A toric change of presentation cannot be treated as a legal polynomial normalization producing a nonzero slope-one residue from zero.

The remaining terminal producer must address the complete native system in the actual oblique support region (4), or produce another legitimate all-slope mechanism. It cannot simply replace A,B by 1,1, discard the density, or use a fixed finite local Taylor functional.

## 4. Scoped proof-graph handoff

No controller document, main, max, base branch or sibling branch was modified. The following are proposed scoped nodes for the controller to review and integrate; inherited INDEPENDENT-PASS statuses are unchanged:

```yaml
nodes:
  - id: R17_SW_CLASSICAL_SLOPE_ONE_EXCLUSION
    status: QUOTED-CHECKED
    statement: A polynomial Keller component has no nontrivial slope-one Newton face of the stated original-plane type.
    source: Makar-Limanov MPIM 13-53, Edge with slope one, printed pages 8-10.
  - id: R17_SW_NATIVE_ENDPOINT_WEDGE_EXCLUSION
    status: AUTHOR-PROOF
    statement: For every finite wedge-supported p with a nonzero face root there is an explicit finite branch-dependent native functional annihilating every allowed polynomial q column and nonzero on the Keller endpoint.
    consequence: The complete native equations through N=(r+s)d already exclude both wedges for every genuine mixed slope-one face, with arbitrary root multiplicities.
    files: [01-native-endpoint-to-wedge-equations.md, 02-wedge-terminal-theorem-or-control.md]
    independent_review: false
  - id: R17_SW_UNEQUAL_SLOPE_EXCLUSION
    status: OPEN
    missing: Exclude full RNS in the oblique support region with forcing (2); the slope-one residue has zero or unforced value in (6).
  - id: RNS_RECTANGULAR_RESIDUAL
    status: OPEN
    boundary: Only its genuine slope-one first-face sector is excluded by this packet.
  - id: JC2_TERMINAL
    status: OPEN
    boundary: No unrestricted inverse or characteristic-zero polynomial counterexample was constructed.
```

The ordinary-edge a^r|p1^2 theorem is neither weakened nor silently extended to all rows. The U5/C0 reduction is still the conditional terminal consumer of ALL-RNS exclusion. No RNS-0 theorem has been substituted for the sector theorem.

## 5. Reproducibility and actual commits

The first three commits were exactly:

    e3ce00cd0c90d10998b37ff1c3af56a2d20a41ba  current state
    7017726ff018c80fcbf571a1f6606c8aa83fb2f2  native coefficient window
    86db4e0295c25f6779b97e078db8c8600a31b9f9  wedge exclusion theorem

The executable was committed at 515f3004564db59470a9362301ad9d1d50864af4. Its fetched remote Git blob, 560c32b4fa57a0f00a4f836198962dc5b6a4c783, matches the locally executed file byte for byte by Git blob hashing. The execution record was committed at 6f427b6b51c24786fe263b2b39af78d0bd4dcb57.

Run from the repository root:

    python research/r17/slope-one-support-wedge/verify_wedge.py

Executed result: 2143 exact checks, comprising native 184, dual 1678, controls 96 and toric 185. Python 3.13.5, SymPy 1.14.0. Script SHA256:

    968a32395952ec0440b08b22db299930e4dce266233261abf4af2e6adf88c787

The complete finite mate-column windows in the test cases are checked, not only individual handpicked q. Both monomial-convolution and direct-differentiation brackets are used. Repeated/multiple/zero-root controls, a ramified actual branch jet, individual versus summed residues, all-r binomial controls, the collision arithmetic guard and all four identities for an automorphism control are included. These are regression checks for the written universal proof, not a universal proof by sampling.

No full repository fast gate, Lean proof, independent hostile review or 1005-case corpus replay was run. The failure of shell network access and the exact read boundary are recorded in note 00. The new mathematical result remains a reviewable AUTHOR-PROOF native adapter to a QUOTED-CHECKED classical sector theorem.

OPEN
