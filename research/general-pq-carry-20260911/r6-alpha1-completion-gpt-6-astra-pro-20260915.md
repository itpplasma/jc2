# R6-6: profile rigidity and the full-source transport obstruction

15 September 2026. AUTHOR PROOF for the numbered theorems below; unreviewed.
Assume exactly R4-6's (H0)-(H3), its reviewed r-collapse and coefficient-root
inputs, and a datum of its R_b: b>=3, 2<=m<n, gcd(m,n)=1, all zero strata
retained. This note concerns the polynomial alpha=1 submachine only.
Terminal full completion emptiness is OPEN; no assertion here closes all e=1.
Base main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8; checkpoint 3 reconciles
main 9bb6bfc696543c6b90a19ca5d91aee8d8e787953. Continue the existing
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

## 3. Full-source primitive and a uniform empty completion subclass

The subclass is explicit: after optional constant translations of F,G,
keep t=epsilon r v^b EXACTLY, and ask for a single algebraic Z over
C(t,v) such that

    Fhat=t^m A(Z), Ghat=t^n B(Z),                           (3)

where A,B are the fixed leading profile (1). Z is NOT required rational,
monomial, or independent of t. No integration constant is set to zero.
This is a subclass of completions at every label, not a whole label family.
Rigidity in Theorem 1 does NOT put arbitrary completions into (3).

**Theorem 2 (uniform transport exclusion).** At every label, for every
profile, every alpha in C and every nonzero epsilon, no rational Fhat,Ghat
of the form (3) satisfy (2). Thus this subclass of (8.1)-(8.2) is empty
for all b,Q and both e, with all middle-zero and endpoint strata retained.
In fact, the complete source forces Z to have algebraic degree N over
E(v), E=the algebraic closure of C(t), while either rational coordinate
in (3) would force its degree to be at most K or L, each less than N.

*Proof.* By direct differentiation, including Z_t (which cancels),

    J_(t,v)(t^m A(Z),t^n B(Z))
       =-gamma t^(m+n-1) Z^(N-1) Z_v.

Use eta=P gamma, PN=C and m+n=NQ+b-1. With
Y=t^Q v^P Z, S=Y^N and W=1+(epsilon/t)v^b(v+alpha), equation (2) becomes

    C S-v S_v=C W^(b-2).                                  (4)

Over E, all algebraic solutions of (4) have the form

    S=T+h v^C, h in E,
    T=sum_(k=0)^(b-2) sum_(ell=0)^k binom(b-2,k) binom(k,ell)
       (epsilon/t)^k alpha^(k-ell)
       C/(C-bk-ell) v^(bk+ell).                            (5)

Indeed the displayed T solves (4) coefficient by coefficient. Every
denominator is positive: bk+ell <= (b+1)(b-2)=C-1. The difference divided
by v^C has zero v derivative. Constants in an algebraic extension of E(v)
are E: differentiating the monic minimal polynomial of a constant shows
all its coefficients have zero derivative, since the differentiated
polynomial has smaller degree; algebraic closedness of E finishes this.
Thus (5) retains even integration constants algebraic in t, not just C(t).
T(0)=1 and its degree is C-1 with coefficient C(epsilon/t)^(b-2).
Consequently S is a nonconstant polynomial, of degree C-1 or C.

The polynomial W is squarefree over E. Its derivative is proportional to
v^(b-1)((b+1)v+b alpha). Neither candidate common root is a root of W:
W(0)=1, and substituting -b alpha/(b+1) gives 1+constant/t, nonzero
because t is transcendental. This also covers alpha=0.
Let xi be ANY root of S. It is nonzero because S(0)=1. If its multiplicity
is s, the left side of (4) has order s-1 at xi. Squarefreeness of W gives

    s=1 or s=b-1.                                        (6)

Since N | C and gcd(C,b-1)=1, gcd(s,N)=1 in either case. In the local
parameter q=v-xi, write S=q^s U with U a unit. A formal N-th root of U
exists over E. Hence a root Y of Y^N=S has valuation s/N in an algebraic
extension of E((q)). The powers 1,Y,...,Y^(N-1) are linearly independent
over E((q)): their valuations modulo Z are all different, so no nonzero
linear combination can cancel its uniquely smallest valuation. Therefore
[E(v,Y):E(v)]=N (the upper bound is Y^N-S). Z differs from Y by the
nonzero rational factor t^(-Q)v^(-P), so it has the same degree.
But A(Z)=Fhat/t^m would give a nonzero polynomial of degree K<N for Z
over E(v), a contradiction; B gives the independent bound L<N. QED.

This is stronger than ruling out zero lower modes or setting h=0: it
allows arbitrary algebraic profile transport and every h, but fixes the
common monomial coordinate t. It supplies NO argument that a general
pair keeps that coordinate. Positive-weight deformations of t and
independent lower modes are precisely outside the asserted subclass.
The local equation Y^N=T+h v^C DOES have algebraic/formal solutions;
Theorem 2 excludes their rationality, not their existence.

## 4. The missing deformations: the entire e=1 polynomial tangent kernel

**Theorem 3.** For every e=1 face pair, put s=b-2=a+c-1 and
J(F0,G0)=chi r^s, chi!=0. Necessarily c>=a. Its polynomial infinitesimal
Jacobian-zero deformations are EXACTLY

    delta F={F0,H}/(chi r^s), delta G={G0,H}/(chi r^s),
    H in C[F0]+r^c C[r,v],                                (7)

with H unique modulo constants. For completion tangents intersect these
pairs with the explicit coefficient bounds (8.1); no boundedness of H
or omission of kernel constants is assumed in (7).

*Proof.* The face formulas give F0=r^a v U(r^Q v^R),
G0=r^c V(r^Q v^R), with U(0)V(0)!=0. Polynomiality of the two quotients
in (7) holds for H=p(F0), and for H divisible by r^c: their minimum
r orders are a+c-1 and 2c-1>=a+c-1 respectively.
Conversely suppose {F0,H} is divisible by r^s. If the smallest r index
u<c of H has coefficient h(v), the coefficient of r^(a+u-1) in this
bracket is U(0)(a v h'-u h). It must vanish. Thus u=a j for an integer
j>=0 and h(v)=d v^j. Subtract d U(0)^(-j) F0^j; this raises the smallest
r index without spoiling divisibility. Finitely many repetitions remove
all indices less than c. Hence H is in the displayed sum, which also
ensures divisibility of {G0,H}. No middle face coefficient was used.

Finally a polynomial pair with delta J=0 makes the polynomial one-form
omega=delta F dG0-delta G dF0 closed. It has a polynomial primitive H:
integrate omega_r(r,0) in r and then omega_v(r,v) in v; closedness checks
both derivatives. Solving the two derivative equations for delta F and
delta G gives (7). Conversely d omega=0 proves delta J=0. QED.

The concrete H=r^c gives delta F=-(c/chi)r^(-a)F0_v and the analogous
delta G. Both are polynomial, have r degrees <=m-a,n-a and v degrees
<=bm-1,bn-1. Their coefficient deficit is Pm>0, so they respect all the
lower bounds in (8.1) as well as its fixed top rows. This deformation is
not fixed-t profile transport: at fixed t, H_v=-bc r^c/v!=0, whereas
for a pure Z variation in (3), omega_v=delta F G0_v-delta G F0_v=0.
It is an explicit bounded tangent outside Theorem 2's subclass at EVERY
e=1 label. Theorem 1 therefore cannot be used as a false bridge to full
completion emptiness. A tangent is not asserted to integrate to a full
polynomial solution; the checker also tests this distinction.

## First gap

Theorems 1-3 have complete author proofs. Full completion emptiness
is still OPEN: an arbitrary solution need not be a fixed-t, fixed-profile
transport. No e=1 label family has been excluded in its entirety here.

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
Checkpoint 2: 384 exact checks, 1.580 seconds; all source-primitive and
root-multiplicity predictions pass.
Checkpoint 3: 397 exact checks, 1.938 seconds; the full e=1 tangent kernel,
its off-subclass bounded direction and its nonzero second-order defect pass.
No repository-wide gate or independent referee pass is claimed.
