# The exact lower-row obstruction, with every mixed channel retained

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. Exact computations calibrate identities only. Terminal status OPEN.

## 1. Normalize only by legal scalar target operations

Let d=deg P, e=deg Q, g=gcd(d,e), r=d/g and s=e/g. In the no-positive-cancellation case r,s>1 and are coprime. Exchange to arrange s>r. At ordinary degree,

    P_d=alpha H^r, Q_e=beta H^s, deg H=g.

Divide P and Q by the nonzero constants alpha,beta. These are explicit affine target automorphisms and merely replace kappa by kappa/(alpha*beta). Rename the normalized pair and constant. Thus P_d=H^r, Q_e=H^s. No root of P has been extracted, and H is not asserted to be a coordinate.

Write

    p_i=P_(d-i), q_j=Q_(e-j), p_0=H^r, q_0=H^s,

where missing and out-of-range homogeneous components are zero. Every homogeneous Jacobian row of the SAME full pair is retained.

## 2. Exact full recurrence

For every k>=1 the row of ordinary degree d+e-k-2 is

    H^(r-1) J(H, r q_k-s H^(s-r) p_k)
      = kappa * 1_(k=d+e-2)
        - sum_(i,j>=1, i+j=k) J(p_i,q_j).               (1)

For degrees below zero both sides of the full row equation are automatically zero. The k=0 row is J(H^r,H^s)=0. Formula (1), for all k through d+e, is equivalent to J(P,Q)=kappa; it is not a truncated asymptotic system.

Proof. The two terms involving a top row are

    J(H^r,q_k)+J(p_k,H^s)
     =H^(r-1) J(H,r q_k-s H^(s-r)p_k).

Every remaining contribution is one of the displayed mixed brackets. Comparison with the homogeneous components of the constant polynomial gives (1).

In particular every right side must belong to the specific image

    H^(r-1) * J(H, C[x,y]_(e-k)),                      (2)

not merely be divisible by H^(r-1). The finite-dimensional images and their kernels vary with k; the unknown rows couple them quadratically. A complete universal proof must control this simultaneous polynomial image problem.

## 3. The first lower row does not supply divisibility

If k is the first index with a nonzero lower row and lies above the constant-Jacobian row, its mixed sum vanishes. Therefore

    J(H, r q_k-s H^(s-r)p_k)=0.                        (3)

Let H=R^t, absorbing its nonzero scalar, where R is a homogeneous polynomial that is not a proper polynomial power. Put h=deg R. A homogeneous polynomial K of degree n>=0 commuting with H is zero unless h divides n; when h divides n it is c R^(n/h). For n=0 this includes arbitrary constants.

Proof. J(H,K)=0 implies J(R,K)=0. Euler then gives a constant relation K^h/R^n in the rational function field. Factorization makes every irreducible multiplicity of K equal to n/h times the corresponding multiplicity of R. Those multiplicities of R have gcd one by the proper-power normalization, so h divides n. The scalar is arbitrary. This uses no coordinate property of R.

Consequently (3) says

    r q_k-s H^(s-r)p_k = c_k R^((e-k)/h)               (4)

when that exponent is a nonnegative integer, and equals zero otherwise. In particular p_k itself need not be divisible by H. The scalar c_k is a genuine centralizer channel; setting it to zero is an additional restriction and must not be done silently.

At the next orders the products J(p_i,q_j) may compensate each other or interact with these centralizer channels. The first equation (4) contains no deduction that r divides s or s divides r. Divisibility is exactly the conclusion still required, not a fact about algebraically dependent tops.

## 4. A full-prefix control

For H=x^2*y^3, take P=H^2+x and Q=H^3+(3/2)Hx. Here the first correction has

    2V-3HU=0,

so the complete linearized bracket is zero, not merely its top row. The remaining defect is the quadratic contribution

    J(x,(3/2)Hx)=(9/2)x^3*y^2.

The entire positive fan has the same nondivisible exponent pair (2,3). Thus first-row compatibility and even complete cancellation of the linearized defect do not prove the Keller condition. This is a non-Keller negative control, not a counterexample to the assignment's theorem.

## 5. U2 consumer: checked scope, no missing transfer hidden

U2 continuation at 041f533d5d13027f2395a35e04ce250125de9e8d was read completely, notes 00-06. Its Theorem BP (05-all-power-one-unsaturated-row.md) applies to the ORIGINAL polynomial shape

    S=yL(xy), L nonconstant, L(0)!=0,
    P=S^m+y^j M(xy)+sum_(i=1)^(m-1) S^i C_i(xy)+R(x,xy),
    m>j>=1.

All the other negative signed-weight rows have the literal required divisibility by L^i; only the designated j-th row is unrestricted. Under those hypotheses U2 excludes every polynomial mate, at its recorded AUTHOR-PROOF scope and with its explicit external nonproper-component dependency. Its repeated-block theorem has a different explicitly restricted original polynomial shape.

The p_i,q_j in (1) are ORDINARY homogeneous rows, not those signed x/xy rows. Neither the common positive-boundary root in note 01 nor equation (4) proves the L^i divisibilities or produces U2's source shape. Therefore U2 cannot yet consume an arbitrary survivor. This is the exact missing arrow, not a request to redo its one-row proof.

A surviving pair must avoid every U2 class whose literal hypotheses it satisfies. But it is not justified to say that our current equations force exactly one unsaturated U2 row. The multiple-channel simultaneous image problem in (1)-(2) remains.

## Evidence

check_u5.py independently differentiates four polynomial pairs and verifies all 58 recorded homogeneous rows, including the late and negative-degree indices, against (1). It checks the global defect identity independently for four further choices. These are finite regressions; the displayed bilinear derivation proves the identity for all indices. No finite row count proves universal nonexistence.
