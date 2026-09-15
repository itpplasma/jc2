# R6-4: exceptional H10 families and two-endpoint compatibility

15 September 2026. **AUTHOR PROOF, unreviewed. TERMINAL CLAIM OPEN.** Hypotheses: characteristic zero; coprime `2<=m<n`; literal H5 support and both prescribed faces with `h=m,n`; `c*lambda*kappa!=0`; reviewed slope-three Newton conclusion only where named. No H9/B16/JC2 promotion.

## Working packet

TERMINAL CLAIM: exclude every fully supported pair on `n=4m-1` and `2n=5m-1` by compatibility of the same F,G at both marked ends.
ESTABLISHED: legal simultaneous face normalization; exact local polynomial models on both exceptional families; a sparse simple-root gluing obstruction; invertible finite/infinity coefficient transfer; complete finite controller systems retaining whole-G descent, both ends, all residual rows and `kappa!=0`.
FIRST GAP: unrestricted mixed-order coefficients of the SAME global F,G can contribute to the source. No proved normal form deletes them while preserving both ends.
FALSIFIER: a full supported nonzero-source solution, or a regular sparse lift contradicting Theorem 3.
FORBIDDEN: local solvability=>global descent; sparse obstruction=>all lifts; endpoint interpolation=>Keller compatibility; finite computation=>all-m theorem; F-only periods=>G.
CHECK: `check_r6_h10_two_endpoints.py`; exact symbolic identities and hostile controls, no Groebner basis.

Inputs read: AGENTS.md, packets/preamble.md, H10 main/v1/newton chain and three Opus reviews, U1 sections 2-6, H6 sections 2-3, H5 section 1, plus the newest H10 worker checkpoint. The checkpoint's exhaustive local classification is not assumed; the exceptional local models below are derived independently.

## 1. Both endpoints on one coefficient space

The support is `E_h={(a,b)>=0:2a-b<=6h,2b-3a<=6h}` and the faces are

    [x^3(xy^2-lambda)^15]^h,
    [y(x^2y^3-c)^2(x^2y^3-4c)]^(3h).

**Lemma 1.** Set

    x=(c^2/lambda^3)X, y=(lambda^2/c)Y,
    Pnew=(c lambda)^(-6m)P, Qnew=(c lambda)^(-6n)Q.

Both face variables scale respectively by lambda and c, and both complete faces by `(c lambda)^(6h)`. Thus `c=lambda=1` is legal without saturating any other coefficient; the new Jacobian is `(c/lambda)(c lambda)^(-6(m+n)) kappa !=0`.

In `x=u v^2,y=v^-1`, write `F=sum f_j(u)v^j`. Exactly

    -3h<=j<=6h, a_j=max(0,ceil(j/2)), d_j=6h+2j,
    u^a_j | f_j, deg f_j<=d_j.                              (1)

With `B=u(u-lambda)^5`, `L(z)=(z-c)^2(z-4c)/z`, the faces are

    f_(6h)=B^(3h), [u^d_j]f_j=[z^j]L(z)^(3h).              (2)

At the finite end, `delta=u-lambda,z=delta^3v`, `f=delta^(3m)F`, `g=delta^(3n)G`, and direct chain rule gives

    (3m f-delta f_delta)g_z-(3n g-delta g_delta)f_z
      =kappa delta^(3(m+n)-2).                              (3)

At infinity, `epsilon=1/u,v=epsilon^2z`, `F=epsilon^(-6m)fbar`, `G=epsilon^(-6n)gbar`, and

    epsilon J(fbar,gbar)+6m fbar gbar_z-6n fbar_z gbar
      =-kappa epsilon^(6(m+n)+1),                           (4)
    fbar(z,0)=L(z)^(3m), gbar(z,0)=L(z)^(3n).

These are two expansions of the SAME global coefficients.

## 2. Exact exceptional local models

For `tau=delta^p`, define

    D(f,g)=(3m f-p tau f_tau)g_z-(3n g-p tau g_tau)f_z.

**Theorem 2A.** If `n=4m-1`, `p=3m-1`, `q=n/m`, then

    f=z^(4m)+tau z,
    g=sum_(k=0)^4 binom(q,k) tau^k z^(n(4-k)),
    D(f,g)=-binom(q,4) tau^5 !=0.                           (5)

Proof. The displayed g is the truncation through order four of the exact commuting formal power `f^q`, so rows 0..4 vanish. The only last-row term pairs `f_1=z` with constant `g_4`; since `3m-p=3n-4p=1`, it is `-binom(q,4)`. Also `5p=3(m+n)-2`. QED.

**Theorem 2B.** If `m>=3` is odd, `n=(5m-1)/2`, `p=(3m-1)/2`, `q=n/m`, put

    C_k(b)=[t^k](1+t+b t^2)^q,
    f=z^(5m)+tau z^(n+1)+b tau^2 z,
    g=sum_(k=0)^5 C_k(b) tau^k z^(n(5-k)).

Then

    D(f,g)=6m C_6(b) z^n tau^6-b C_5(b) tau^7.              (6)

After division by `binom(q,3)`,

    P=C_6/binom(q,3)=b^3+3(q-3)b^2/2+(q-3)(q-4)b/4
                       +(q-3)(q-4)(q-5)/120,
    R=C_5/binom(q,3)=3b^2+(q-3)b+(q-3)(q-4)/20.

The explicit 5x5 Sylvester determinant is

    Res_b(P,R)=-(q-4)(q-3)^2(2q-3)^2(2q-1)/6000 !=0        (7)

for `2<q<5/2`, and `P(0)!=0`. Hence every root of P has `b C_5(b)!=0`, producing an exact nonzero-source local model; `7p=3(m+n)-2`. At `(m,n)=(3,7)`,

    C_6=7(162b^3-162b^2+45b-4)/6561,
    C_5=7(54b^2-12b+1)/729.

Thus the checkpoint cubic is independently recovered. QED.

## 3. What a second simple root really excludes

**Theorem 3 (sparse-lift hypotheses).** Let H have a simple zero alpha and all coefficients be regular there, with `f_0=H^m,g_0=H^n`.

(A) On `n=4m-1`, no solution with `deg_tau f<=1,deg_tau g<=4` has source `kappa tau^5`, `kappa!=0`.
(B) On `2n=5m-1`, no solution with `deg_tau f<=2,deg_tau g<=5` has source `kappa tau^7`.

Proof. The first unsourced difference `tau^k v` from `f^(n/m)` obeys

    3H v'-(3n-pk)H'v=0, v=C H^(n-pk/3).

Since p is coprime to 3 in both families and H has a simple zero, only k divisible by 3 can be rational. The complete order-three mode is `C tau^3 f`; subtract it. In (B) retain also the order-six mode `D0 H^(-(m-1)/2)`.

For (A), write `f=H^m+tau A`. Then `g_4=binom(n/m,4)A^4/H`. If A=0 the source vanishes; otherwise regularity forces `a=ord_alpha A>=1`, while the last row

    A g_4'-A'g_4=binom(n/m,4) A^4(3HA'-AH')/H^2

has order at least `5a-2>=3`, not zero.

For (B), write `f=H^m+tau A+tau^2 B`. Let `V=f^(n/m)`. The missing sixth coefficient must satisfy

    V_6=D0 H^(-(m-1)/2).                                   (8)

Its four nonzero terms have valuations in arithmetic progression with difference `m+b-2a`, where `a=ord A,b=ord B`. If `2a<m+b`, equality in (8) forces `6a=3m+1`; if `2a>m+b`, it forces `3b=1`; both are impossible. Thus `2a=m+b`, hence `b>=1`, `a>=(m+1)/2`, and every term of V_5 has order `5a+n-5m>=2`. The final source row `B g_5'-B'g_5` therefore has order at least two. The A=0 and B=0 strata give the same impossible valuation equations; A=B=0 gives zero source. QED.

This theorem does NOT exclude arbitrary global completions: raw H5 coefficients contain mixed delta orders outside these short tau lattices. That is the first unsupported promotion to avoid.

## 4. Exact finite/infinity transfer

For `f_j(u)=sum_r a_(j,r)u^r`, let `b_(e,j)` be the finite delta coefficient and `c_(k,j)` the infinity coefficient. With `t=e-3h+3j`,

    c_(k,j)=a_(j,d_j-k),
    b_(e,j)=sum_k binom(d_j-k,t) lambda^(d_j-k-t)c_(k,j).   (9)

Inverse translation is

    a_(j,r)=sum_(t=r)^d_j binom(t,r)(-lambda)^(t-r)
                       b_(3h-3j+t,j).                       (10)

Hence the endpoint transfer is triangular with unit diagonal: no generic-rank hypothesis and no independent opposite germ. Summing (1) gives `|E_h|=72h^2+15h+1`; both faces fix `24h+1` coefficients. The Newton cuts `(u-lambda)^max(0,3j-3h)|f_j` leave

    K_h=(69h^2-3h)/2                                      (11)

linear F coordinates before fixing the angular polynomial. This is not a solution-dimension claim.

Endpoint data alone cannot kill the families: at `c=lambda=1`, one can build a supported K with both faces and finite angular `H=z(z-1)^5`; then `F=K^m,G=K^n` retain the scaled supports/faces at both ends and have Jacobian zero. Thus nonzero source must enter essentially.

## 5. Complete controller systems

For the COMPLETE G use U1's high/low projection with the same F:

    T_k=[F^(k/(3m))]_(v>=0), N_k=[F^(k/(3m))]_(v<0),
    G=sum_(k=0)^(3n) A_k T_k + sum_(k=1)^(3n) C_k N_k,
    A_(3n)=C_(3n)=1.                                      (12)

All `6n-1` remaining endpoint constants and their zero strata stay. Impose whole-G polynomial membership and every bound (1), both G faces, the same angular H^n, and every residual row

    sum_(i+j=t+1)(j f_i' g_j-i f_i g_j')+kappa*[t=0]=0,
    -3m-1<=t<=6m-2.                                      (13)

There are exactly `9m` residual v rows; equations outside were eliminated by (12), not dropped. Impose (9)-(10) and infinity equation (4) on the same coefficients. Keep `kappa!=0` by `s*kappa*beta-1=0`.

Face A: `H=z(z-beta)^5`, beta nonzero. Face B:

    H=z(z-beta)^4(z-alpha beta),
    2 alpha^2-5 alpha+5=0, beta!=0.                         (14)

Both alpha roots are retained; the quartic source primitive calculation gives this quadratic and nonzero source on both roots.

Calibration systems:

| case | F coordinates after angular face | G endpoint constants | residual rows | finite source | infinity source |
|---|---:|---:|---|---|---|
| (2,7), face B | 125 | 41 | -7..10 (18) | delta^25 | epsilon^55 |
| (3,7), face A | 291 | 41 | -10..16 (27) | delta^28 | epsilon^61 |

A literal finite primitive-tower replay must continue through r=83 and r=92 respectively, with reconstruction and termination; stopping at the first source is invalid.

## First gap

No proof excludes arbitrary mixed-order fully supported completions of (12)-(14) on either exceptional family. In particular, no theorem replaces them by Theorem 3's sparse forms while preserving both faces, all endpoint constants, all residual rows and nonzero source. Terminal claim remains OPEN.

## Controls

Theorems 2A/2B are nonzero-source controls against local impossibility. Both face-B roots are kept algebraically. The common-power global K control has kappa=0 and refutes endpoint-only arguments, not the target. The Abhyankar nonconstant-bracket control is not subjected to a perfect-power inference. A triangular automorphism remains allowed. Non-descending invariant Laurent monomials are rejected by source descent. Formal regularity/finite jets are not identified with polynomial termination.

Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD