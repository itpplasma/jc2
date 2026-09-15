# R6-4: exact two-endpoint transfer on the exceptional H10 polygon

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; not independently refereed.**
Hypotheses: characteristic zero; the full H5 marked polygon and both prescribed faces below; the reviewed slope-three common-power conclusion with a monic degree-six polynomial H, H(0)=0; m,n positive and coprime, 2<=m<n. A sought Keller pair additionally has kappa!=0. The statements here are conditional on this literal marked embedding; no H9 or H6 coverage theorem is asserted. The excluded zero source is retained only in explicitly labelled hostile controls.

**Terminal status: OPEN.** This note does not yet exclude either n=4m-1 or 2n=5m-1. It proves exact global transfer statements, rather than treating two independently chosen formal germs as a polynomial pair.

## 0. Provenance and frozen scope

Base: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. Worker branch: worker/r6-h10-two-endpoints-gpt-6-astra-pro-20260915.

Inputs read: AGENTS.md; packets/preamble.md; PLAN.md and docs/target.md; the H10 note r3-h10-universal-endgame-gpt-6-astra-pro-20260914.md and its -v1.md and -newton.md continuations; all three controller-uniform/reviews/r3-h10-universal-endgame-astra-opus*.md reports; u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md and its review; the H6 atlas referee report controller-uniform/reviews/h6-astra.md. H6's general atlas is not identified with this H5 polygon. U1's other two-projection polygon has different slopes and is not substituted here.

The unreviewed H10 branch was read at 8f7ae15e017ff5d604bdf7f44812f17d6dacf795, including its -r4-local-continuation.md checkpoint. That checkpoint states the exceptional families and the existence of local lifts, but does not provide their detailed formulas or proofs. This note treats the two families as requested target subfamilies, not as a newly verified exhaustive local classification. The controller file t9-h10-exceptional-systems-20260915.md was not present when queried.

Use x=u*t^2, y=t^-1. For h=m,n put

    P_h = {(i,j) in Z_{>=0}^2: 2i-j<=6h, 2j-3i<=6h},
    R(u)=u^3(u-1)^15,
    K_c(z)=((z-c)^2(z-4c)/z)^3, c!=0.

The source polynomial of size h has a Laurent expression

    Q_h(u,t)=sum_{ell=-3h}^{6h} P_{h,ell}(u)t^ell,
    u^max(0,ceil(ell/2)) divides P_{h,ell},
    deg P_{h,ell}<=6h+2ell.

The first marked face is P_{h,6h}=R^h. The second is

    [u^(6h+2ell)]P_{h,ell}=[z^ell]K_c(z)^h

at EVERY ell, not merely its largest coefficient. The finite Newton condition is

    ord_{u=1}P_{h,ell}>=max(0,3ell-3h),
    delta^(3h)Q_h(1+delta,delta^-3 z)|_{delta=0}=H(z)^h.

Thus the finite initial forms of the SAME F=Q_m and G=Q_n are H^m,H^n. All lower Laurent powers remain.

The normalization of the marked nonzero root is tracked: for an original lambda!=0, the source scaling x=lambda^-5 X, y=lambda^3 Y sends u=lambda U and t=lambda^-3 T, preserves the normalized first face, and replaces c by lambda*c and kappa by lambda^-2*kappa. This proves that setting lambda=1 loses no nonzero-root stratum of this marked problem. No assumption c=1 is made in the theorem.

## 1. A row-by-row transfer theorem with no rank strata

**Theorem 1 (AUTHOR PROOF).** Fix h>=1 and -3h<=ell<=6h and define

    q=max(0,ceil(ell/2)), v=max(0,3ell-3h),
    D=6h+2ell-q-v, b=3h-3ell+v.

Then D,b>=0. A coefficient polynomial has exactly the source support and finite Newton divisibility above if and only if it has the UNIQUE form

    P_{h,ell}(u)=u^q(u-1)^v A_{h,ell}(u-1),
    A_{h,ell}(delta)=sum_{r=0}^D a_{h,ell,r}delta^r.       (1)

Its contributions at the two ends, with their respective spectral variables both named z, are exactly

    f_{h,ell}(delta)=delta^b(1+delta)^q A_{h,ell}(delta),
    B_{h,ell}(epsilon)=(1-epsilon)^v
        sum_{r=0}^D a_{h,ell,r}epsilon^(D-r)(1-epsilon)^r. (2)

Here f_h=delta^(3h)Q_h(1+delta,delta^-3 z), while
B_h=epsilon^(6h)Q_h(1/epsilon,epsilon^2 z). In particular

    deg_delta f_h<=12h, deg_epsilon B_h<=15h.             (3)

The transfer from the first D+1 coefficients of delta^-b f_{h,ell} to the first D+1 coefficients of B_{h,ell} is invertible for EVERY row, with determinant (-1)^(D(D+1)/2). Thus it has no omitted determinant-zero stratum. All later coefficients at either end are fixed by these same D+1 parameters; arbitrary independent formal continuations are not allowed.

*Proof.* A source monomial x^i y^j becomes u^i t^ell with ell=2i-j. The inequalities i,j>=0 give i>=max(0,ceil(ell/2)); the other face gives i<=6h+2ell. Existence of such an i is equivalent to the stated ell interval. Since u and u-1 are coprime, the two required divisibilities multiply, proving (1) and uniqueness. If ell<=h then D=6h+2ell-q>=0; if ell>=h then D=9h-ell-ceil(ell/2)>=0. Also b=max(0,3h-3ell).

Substitution u=1+delta proves the first formula in (2). Substitution u=1/epsilon gives u^q(u-1)^v=epsilon^(-q-v)(1-epsilon)^v and (u-1)^r=epsilon^-r(1-epsilon)^r, proving the second. For each row,

    deg_delta f_{h,ell}<=b+q+D=9h-ell<=12h,
    deg_epsilon B_{h,ell}<=v+D=6h+2ell-q<=15h.

For the finite jet, multiplication by (1+delta)^q has a lower triangular coefficient matrix with diagonal 1. At infinity column r starts with epsilon^(D-r) with coefficient 1. Reversing the D+1 columns therefore gives a lower triangular matrix with diagonal 1; its determinant is the reversal sign (-1)^(D(D+1)/2). The extra factor (1-epsilon)^v also has constant coefficient 1 and changes no determinant. This proves the universal assertion without dividing by any variable coefficient. QED.

**Marked rows, including zeros.** The infinity condition is simply

    a_{h,ell,D}=[z^ell]K_c^h.                             (4)

For ell>=h the finite initial condition is

    a_{h,ell,0}=[z^ell]H^h.                              (5)

For ell<h there is no additional finite-face equation because b>0. The only D=0 rows are ell=-3h and ell=6h. The former has only (4), and in the latter both (4) and (5) are the same monic value 1. In particular every other zero value on either face is retained as an equation, not excluded by a pivot.

## Check and current boundary

Run check_r6_h10_two_endpoints_gpt_6_astra_pro.py directly. Initial run: 60 exact checks, 0.162 s, characteristic zero; no Groebner basis. The symbolic all-h proof is above, not an extrapolation from the finite support and determinant tests. A hostile omitted-jet control changes the infinity face while preserving an insufficient finite jet.

CONTROLLER-COPY PROGRESS NOTE: R6-4 / AUTHOR PROOF. Exact all-h endpoint transfer (1)-(5), with source descent, negative modes, both full faces and zero rows retained; sharp polynomial termination caps 12h and 15h. This is not an exceptional-family exclusion. Whole-pair sourced compatibility, not the invertible linear transfer itself, remains to be proved inconsistent.
