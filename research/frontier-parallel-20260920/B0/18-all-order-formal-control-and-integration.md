# B0 — All-order formal control and integration boundary

20 September 2026. **AUTHOR-PROOF / EXACT WRITTEN CONTROL; fresh Luna review required.** No new CAS, repository-gate, Lean, or independent-review execution is claimed. **The terminal B0 node remains OPEN.**

Pre-write main: `6a470cfedbc5993b1bd5a8876cee98236d6783d5`. Comparisons from `139136ab04783b6bff7a7d191b048d0f9367ff6f` through `e404c29bd5d41da69d238965a0504fdd6c8706be` changed coordination files and other lanes, not these B0 proofs. The rewritten AGENTS, PLAN B-F obligation, and workflow were read. This is a scoped mathematical/control handoff, not a replacement shared dashboard.

## 1. What this continuation actually proved

Three author-level packets add source-forcing implications rather than another equivalence with JC2.

- Packet 13 forces a genuine negative angular term in the SAME centered canonical potential. More importantly, every strictly dominant Hamiltonian face of that potential has a rational time, produced from a bounded space of ACTUAL target eigenfunctions. The primitive monomial is used when H is nonprimitive. The construction does not presume a one-seed algebra or global local nilpotence.
- Packet 14 gives a complete finite rational-time test for every forced negative face, including all integer-resonant poles, repeated roots and axes. Its necessary resonance budget excludes unbounded nonresonant families; its exact surviving controls show why the resonant cases are not excluded.
- Packet 17 supplies an invariant-affine-line source consumer, then an all-degree exclusion of every potential S=S_2+Phi(x^m y^n) with m,n>0 and a genuine nonlinear part. The proof keeps arbitrary quadratic coefficients, arbitrary Phi, and all collision strata. It uses two actual one-variable residue sums on the complete finite fixed-point source, not the refuted unsupported two-variable zero-sum assertion.

In particular an actual RNS potential must have nonconstant restrictions to BOTH axes and a degree-at-least-three monomial off the central monomial ray. The entire concurrent packet-15 family is excluded from RNS by its invariant axes, independently of its correctly reviewed finite-orbit classification.

These facts still do not make an arbitrary potential an actual polynomial Keller source. The following explicit control separates that remaining implication.

## 2. One exact polynomial potential passes the new elementary filters but has no polynomial eigenpair

Take r=2, s=3, C=5, M=xy^2, and

    S=M^3+xy^4-x^2/14-(27/7)xy-(39/7)y^2,
    X=(5x+S_y)partial_x-S_x partial_y.                    (1)

All coefficients are rational. This is a vector field/potential control, NOT a polynomial Keller counterexample. Its potential rectangle [0,3] x [0,6] is NOT a degree statement about an original RNS pair, and no applicability to a minimal-counterexample degree range is asserted.

### 2.1 The native potential and negative-face filters are compatible

The potential has its single northeast term M^3 and has no linear term. Its two original axis restrictions are

    S(x,0)=-x^2/14, S(0,y)=-(39/7)y^2.

They are nonconstant. Its degree-five term xy^4 is off the M-ray. The gcd of the nonzero exponent differences i-j is gcd(3,2)=1, so its elementary angular period is one.

For the angular weight n(i,j)=2i-j, its minimum face is

    h=y^2(M-39/7).

This is a nonresonant one-root face with the allowed T=0 resonance of packet 14: D=2, rho=1, lambda=1/2, L=1, N_nr=1. The exact face time is especially simple:

    R_h=-1/(3y^3), J(h,R_h)=1.                            (2)

Indeed h_x=y^4 and (R_h)_y=y^-4. Equivalently the rational ODE in packet 14 is solved by

    B(T)=2(T-39/7)/(3T).

Thus failure of the face test is NOT the obstruction in this control.

There is no invariant affine line for X. Horizontal lines would require S(x,b) constant in x, but its x^2 coefficient is always -1/14. Vertical lines would require S(a,y)+5ay constant in y, but its y^2 coefficient is always -39/7. For a line y=alpha x+beta with alpha!=0, the degree of S(x,alpha x+beta) is nine, with leading coefficient alpha^6. The invariant-graph identity (4) in packet 17 would give degree at most two, a contradiction. This checks ALL affine-line directions, not only the two axes.

### 2.2 There is an exact formal Keller eigenpair to every order

The linear part of X at the origin is

    L=[[8/7,-78/7],[1/7,27/7]],
    trace L=5, det L=6.

It has eigenvalues 2 and 3. The determinant-one linear functions

    u=x+6y, v=(x+13y)/7

satisfy Lu=2u and Lv=3v. In these linear coordinates write

    X=2u partial_u+3v partial_v+X_higher.

There are unique formal series

    P=u+sum_(k>=2)P_k(u,v),
    Q=v+sum_(k>=2)Q_k(u,v),

where P_k,Q_k are homogeneous of degree k, satisfying XP=2P, XQ=3Q. To construct them, at degree k solve the linear equations with diagonal operators

    (2u partial_u+3v partial_v-2)P_k=known degree-k term,
    (2u partial_u+3v partial_v-3)Q_k=known degree-k term.

For i+j=k>=2 their diagonal coefficients 2i+3j-2 and 2i+3j-3 are strictly positive integers, so there is no resonance or omitted denominator. Induction gives exact coefficients at every order, in fact rational coefficients for this control. This is a written all-order construction, not a claimed finite script replay.

The divergence is exactly five. The Jacobian identity for a derivation gives

    X J(P,Q)=J(XP,Q)+J(P,XQ)-(div X)J(P,Q)=0.

The formal map (P,Q) has invertible linear part. In its formal coordinates X is 2P partial_P+3Q partial_Q, whose only weight-zero formal series are constants. Since J(P,Q)(0)=1, it follows that

    J(P,Q)=1                                              (3)

as an EXACT formal identity. Equation (2) of packet 17 then identifies (1)'s potential with

    dS=2P dQ-3Q dP-5x dy                                  (4)

in the formal ring, with the constant fixed by S(0)=0.

Consequently this one GLOBAL POLYNOMIAL potential has an all-order formal Keller eigenpair and the correct canonical one-form, not merely a few compatible jets. The unsupported step would be to declare those formal components polynomial.

### 2.3 A second actual finite point proves that the formal pair cannot be polynomial

Direct substitution gives

    X(1,1)=0,
    DX(1,1)=(1/7)*[[162,216],[-41,-127]],
    det DX(1,1)=-11718/49=-1674/7.                         (5)

For any genuine polynomial Keller eigenpair XP=2P, XQ=3Q, differentiation at this ACTUAL finite zero would conjugate DX(1,1) to diag(2,3), requiring determinant six. Equation (5) contradicts that requirement.

Thus the formal P,Q in section 2.2 cannot both be polynomials. This proof does not evaluate formal power series at (1,1): it supposes polynomiality, under which that evaluation would be legal, and obtains a contradiction.

### 2.4 The potential's Euler orbit is explicitly infinite

One exact first subtraction gives

    R=(X-15)S=-10xy^4+(5/14)x^2+(270/7)xy+(585/7)y^2.

The leading derivation of X is delta=-J(x^3y^6,-), raising total degree by seven. Its leading orbit is

    in_deg(X^k R)
       =-10*(-3)^k*(k+1)! x^(1+2k)y^(4+5k), k>=0.         (6)

For proof, the coefficient of delta on x^i y^j is 6i-3j; starting from xy^4 this is -6 and decreases by three at each exponent shift (2,5). Every coefficient in (6) is nonzero. All other terms of R or X have smaller degree, so cannot cancel this leading chain.

The degrees 5+7k are strictly increasing, hence R has no nonzero constant-coefficient polynomial annihilator. The same is true of S: an annihilator chi(X)S=0 would imply chi(X)R=(X-15)chi(X)S=0.

This control therefore has the exact WRONG-OPERATOR versus X distinction, all-order formal Keller compatibility, no invariant affine line, two nonconstant axes, a rational-time-compatible negative face, an aperiodic support, and a genuinely off-central nonlinear term, yet its canonical-potential X-orbit is infinite.

It does NOT refute the actual B0 goal, which requires a COMPLETE POLYNOMIAL P,Q with the literal RNS supports. It refutes every proposed shortcut that uses only the weaker potential/formal/filter data just listed. It also shows that the finite fixed-point requirement is strictly stronger than checking the origin and those face filters.

## 3. Exact remaining mathematical implication

For the SAME centered original RNS pair, retain

    XP=rP, XQ=sQ, J(P,Q)=1,
    dS=rP dQ-sQ dP-(r+s)x dy,
    D=max(deg P,deg Q), e=deg S,
    O=product_(j=0)^(sDe)(X-j)S.

The reviewed endpoint still gives O=0 iff S in C[P,Q] iff an explicit four-identity inverse. This continuation has not proved O=0 universally.

The new first gap is the full polynomial continuation with all of the following retained simultaneously:

    a forced negative face h with the exact rational-time certificate;
    nonconstant axis restrictions and no invariant coordinate curve;
    genuinely independent nonlinear directions in S;
    all higher eigenpair rows for the original finite P,Q rectangles;
    the required eigenvalues at EVERY actual finite zero of X.

Packet 17 solves the global fixed-point contradiction when all nonlinear terms lie on one monomial ray. Its scalar theta and two-direction quadratic D(t) do not exist as written for an arbitrary multirayon potential. Replacing that source reduction by a universal one is an open mathematical task, not implied by counting generators or numerical-semigroup stabilization.

Neither another finite face passport nor a formal eigenpair eliminates this gap; section 2 gives an exact control demonstrating that. No terminal red parent is removed.

## 4. Frozen mathematical files and actual remote commits

Paths here are relative to `research/frontier-parallel-20260920/B0/`.

| File | Actual commit | Remotely verified blob |
|---|---|---|
| 13-forced-negative-potential-and-dominant-face-slice.md | 1c44267c2ee3cd278fc17aad46082e20726d70df | a4c716e755fb7e7d776f6be39de002eefed0d385 |
| 14-negative-face-resonance-budget-and-exact-time-test.md | 57aae66600bbdfc89caf97e3cde46a30c2202fd8 | 5a1a8de2fb4737bf42a561d3a60be8428f66ba8a |
| 17-invariant-line-and-nonlinear-ray-exclusion.md, initial | 583dad5e8fcb21267a2886e8d95ecd48eb44ea46 | 3243ec95b89edbbcb1e2424ad520b6eaf50aba07 |
| 17-invariant-line-and-nonlinear-ray-exclusion.md, corrected inverse transport | 139136ab04783b6bff7a7d191b048d0f9367ff6f | d6c8b6053cb53ec7351e36fe5ccf83ce5051b344 |

The correction fixes only the coordinate-curve inverse composition: if H is inverse to F composed with Theta, the original inverse is Theta composed with H. It also makes explicit that the one-line argument is unchanged for a nonzero constant Jacobian after source conjugation. Neither fixed-point residue proof nor its hypotheses changed.

These are actual contents-API commits to remote main, not claimed local-shell git pushes. Each was followed by a remote file read. No shared AGENTS, PLAN, graph, route ledger, or literature file was written by this author.

Concurrent packet 15 and its review 16 are separate contributions. The review at `34f558c8cebfa23686dc34422cb7aed25b4bd343`, blob `63c3d44d7680af0cb0af602c4ae05a4f051c3e91`, passes that packet's restricted finite-angular-module algebra and rejects its arbitrary-RNS application. It is NOT a review of our packets 13,14,17 or this new control.

## 5. Finite independent-review obligations

The full exact statements and proofs are in the mathematical packets. A fresh Luna should prioritize these four checks, in order:

1. **Actual-source face producer (13):** the minimum-angular escape formula, noncharacteristic-line kernel bound, finite weight-filtration dimension count, leading nilpotence from the genuine target annihilator, and localization of the resulting rational time. Mutate a source input to a raw unproven seed to confirm that the target-space argument cannot be used there.
2. **Complete face equation (14):** independently derive J(h,T), the character projection and the rational ODE; inspect all pole/resonance/collision strata, construct its denominator bound and linear polynomial certificate, and test both a nonresonant exclusion and the primitive two-root resonant control. Do not substitute the necessary budget for the complete equation.
3. **Whole-source fixed points (17):** verify the primary one-line applicability; reconstruct the full scalar polynomial theta, both kernel directions, the rank-one determinant identity, all repeated-root branches, and the opposite signs of the two exact residue sums. Mutation controls must include a constant Phi and a one-axis nonlinear monomial, where valid automorphisms survive.
4. **All-order boundary control (18):** verify (1)–(6) directly in the original coordinates, including determinant-one eigenlinear forms, the coefficient recursion, formal Jacobian invariance, the second finite fixed point, and the factorial leading orbit. Do not infer polynomiality from the all-order formal construction.

No executable checker or numerical output is being supplied as certified evidence. These are exact specifications for independent implementation/reconstruction, with no invented CAS, gate, Lean, review, or execution receipt.

## 6. Integration and literature scope

The current PLAN at `e404c29bd5d41da69d238965a0504fdd6c8706be`, blob `41fc1ee1019a76d7b89d8910f4180104618f37a6`, already names B-F and packets 13–17 at their actual author/review scopes. No extra competing task dashboard is needed.

Suggested mathematical graph units after review are: the source-forced dominant-face rational-time theorem; its complete resonant ODE consumer; and the whole-source invariant-line/two-stage fixed-point exclusion. Record section 2 as a NEGATIVE CONTROL of weakened potential/formal implications, never as a polynomial Keller counterexample or a survivor satisfying the complete RNS equations.

The exact primary import is Gwozdziewicz, arXiv:alg-geom/9305008v1, Theorem 1.1, with full read depth and a proposed canonical bibliography entry in packet 17. Packets 13–14 and the two-stage residue computation were derived without importing a black-box rational-integration or polynomial-vector-field theorem. The formal recursive construction here is classical in mechanism; no novelty is claimed for nonresonant formal linearization. Novelty of the precise source adapters and controls remains unresolved.

Latest changed instructions read during synchronization: AGENTS blob `319b61e35048a4049f991fa6aebd1ca5d977a24a`, PLAN blob just recorded, and workflow blob `6fe510b8742591f8f8cf6ecc339ec60a8e7998a9`. These reads changed execution guidance, not the mathematical hypotheses above.

The unrestricted proof remains incomplete at the explicitly stated native forcing step. This record supplies proved-at-author-level source restrictions, complete family exclusions and a discriminating all-order control, not a promise of later background completion.
