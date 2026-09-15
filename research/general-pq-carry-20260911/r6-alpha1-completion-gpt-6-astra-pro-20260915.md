# R6-6: profile rigidity and the full-source transport obstruction

15 September 2026. AUTHOR PROOF for the numbered theorems below; unreviewed.
Assume exactly R4-6's (H0)-(H3), its reviewed r-collapse and coefficient-root
inputs, and a datum of its R_b: b>=3, 2<=m<n, gcd(m,n)=1, all zero strata
retained. This note concerns the polynomial alpha=1 submachine only.
Terminal full completion emptiness is OPEN; no assertion here closes all e=1.
Base main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. Continue the existing
worker/r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914 branch.

## Working packet

TERMINAL CLAIM: decide R4-6 (8.1)-(8.2) at every label, or prove a precisely
specified uniform subclass empty, without discarding any profile root.
ESTABLISHED: R4-6 sections 3-8 and its controller-uniform/reviews/
r4-alpha1-residual-emptiness-astra-opus.md review; H3 Lemma 1, Theorems A-D.
The b=3 identification uses docs/b16-proof/b16-proof.md section 1.1 and
its reviewed dictionary, NOT an identification of arbitrary chart and
literal-descent coefficients.
FIRST GAP on entry: positive-weight completion, not the leading labels.
FALSIFIER: an extra tangent direction to a nondegenerate normalized profile;
a polynomial full-source completion in a subclass explicitly excluded below.
FORBIDDEN: rigidity of the leading profile implies rigidity of the full pair;
a necessary leading equation is sufficient; drop alpha=0, an endpoint or
middle zero coefficient, or a mu3 stratum; replace both b=3 roots by one.
CHECK: check_r6_alpha1_completion.py; exact predictions in its header;
no Groebner bases. Proofs, not the finite regressions, carry the quantifiers.

## 1. Notation

Use C=b(b-1)-1, lambda=P/Q, R=bQ+P, N=K+L=C/P, and

    m=KQ+a, n=LQ+c, a+c=b-1,
    PK=ba-e, PL=bc-1+e, e in {0,1}.

The reviewed profiles are A=1+sum_(h=1)^K x_h u^h and
B=sum_(h=0)^L beta_h u^h, beta_h=[u^h]A^(n/m), with

    beta_(L+1)=...=beta_(N-1)=0,
    x_K beta_L beta_N != 0,
    n A' B-m A B'=gamma u^(N-1), gamma=m N beta_N != 0.       (1)

Write t=epsilon r v^b, v=w-alpha. The COMPLETE source, not its face, is

    J_(t,v)(Fhat,Ghat)=eta v^(-b(b-1))
                        (t+epsilon v^b(v+alpha))^(b-2),    (2)
    eta=P gamma, epsilon != 0.

## 2. Uniform leading-profile rigidity

**Theorem 1.** At every datum (1), A and B are squarefree and coprime.
The Zariski tangent space to the K-1 profile equations in the K variables
x_1,...,x_K is exactly the line delta A=zeta u A'. In particular its
Jacobian has rank K-1, including every middle-zero stratum. After fixing
x_K to any nonzero value, all solutions are isolated and reduced, and
there are finitely many of them. This is uniform in b,Q and both e.
It is a LEADING-PROFILE pivot, not the positive-weight (Piv_j) theorem.

*Proof.* A root of either polynomial is nonzero because A(0)=B(0)=1.
A repeated root of A or B, or a common root, would annihilate the left
side of (1) there, contradicting its right side. Thus both are squarefree
and their gcd is one.

Let (delta A,delta B) be a tangent vector, with delta B obtained by
linearizing the truncated binomial definition. The profile and its tangent
condition say A^(n/m)-B=O(u^N) and
(n/m) A^(n/m-1)delta A-delta B=O(u^N). Consequently

    D=n (delta A) B-m A(delta B)=O(u^N).

But D has degree at most K+L=N. Hence D=d u^N. Subtract the scaling
tangent (d/gamma)(u A',u B'); (1) shows the new D is zero. Coprimality
then gives A | delta A and B | delta B. Their degree bounds make the
quotients constants, and delta A(0)=delta B(0)=0 makes both constants
zero. Conversely scaling u preserves all the equations and gives the
nonzero vector (h x_h)_(h=1)^K. This proves the tangent statement.
The x_K component is K x_K != 0, so fixing x_K kills the tangent line.
The localized normalized affine scheme is finite type with zero tangent
space at every point: each local ring is a field (Nakayama applied to
its maximal ideal), so it is reduced and zero dimensional, hence finite.
This is not a claim that any such finite scheme is empty. QED.

## First gap

Theorem 1 has a complete author proof. The full-source completion is not
proved rigid by it. The next checkpoint tests fixed-t, fixed-profile
transport with ALL its integration constants, rather than only the face.

## Controls

Both b=3 roots at j=1,2,3,4,5,11 pass an independent direct coefficient
Jacobian test; no symbolic rank assertion is inferred from those tests.
The direct faces at j=2, x=1/5 and 2/5 satisfy J=eta r and fail
J=eta(r+v). The checker recomputes Abhyankar's J(C,D)=C, the zero-Jacobian
composition, and the constant-Jacobian automorphism. None satisfies (2).
The completion f+alpha*w is outside literal polynomial descent; the
finite-row, extreme-row and (32,48) controls fail respectively the
required complete top bound, row 2, and J_11. These last stored controls
are hypothesis audits, not replays of their archived coefficient lists.

Checkpoint 1 validation: 57 exact checks, 0.922 seconds. No mathematical
prediction failed. An initial checker expanded a large unreduced rational
expression and was killed at the 60-second cap; a diagnostic was killed
at 15 seconds. Reducing the independent variation oracle to powers 2,3
and cancelling before expansion repaired this implementation cost.
No repository-wide gate or independent referee pass is claimed.
