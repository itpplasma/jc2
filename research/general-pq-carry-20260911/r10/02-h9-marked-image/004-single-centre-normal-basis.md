# Exact single-centre contact fibre and its full quadratic source system

Evidence: AUTHOR PROOF, independent review pending. Uniform within the stated single-centre chart family; not an all-chain H9 proof.

Decision: FOLLOW THROUGH on the full nonlinear source ideal. The newly read sibling R9-02 `003-marked-contact-source-control.md` (blob fa63cc5372934f5df80abea28b817a670cb25226) already realizes the support-marked nonlinear contact with source residual kappa*(x*y^4-1). Its support-only counterexample belongs to that sibling and is not claimed as new. The normal basis below instead exposes every allowed completion and every source equation.

## 1. Source basis, before any coefficient quotient

Fix integers d,H>=1 and R<dH, a coefficient algebra K, and any center c in K. Put

    X=x-c, v=X*y^d-1, a_step=dH-R>0.

The source ring has the presentation

    K[x,y] = K[X,y,v]/(X*y^d-v-1).

It has the K-basis

    B_(a,b,j)=X^a*y^b*v^j,
    a,b,j>=0, and (a=0 OR b<d).                         (1)

Proof without a generic Groebner pivot: replace every factor X*y^d by v+1. Equivalently, for an original monomial X^i*y^k, take r=min(i,floor(k/d)) and write

    X^i*y^k=X^(i-r)*y^(k-dr)*(v+1)^r.

This proves spanning. Expansion of B_(a,b,j) into X,y has unique highest diagonal term X^(a+j)*y^(b+dj), coefficient 1. The map from normal triples to these exponent pairs is bijective: j=min(i,floor(k/d)), a=i-j, b=k-dj. Lower terms decrease both exponents along (1,d). Triangular induction proves linear independence over K, including nilpotents and every value of c.

For the whole rectangle 0<=i<=I, 0<=k<=J, the exact basis is the finite subset

    a+j<=I, b+dj<=J                                    (2)

of (1). Translation x=X+c preserves that rectangular module. Additional original coefficient-zero, face, successor, or endpoint equations are imposed by the exact binomial expansion back into x,y, not discarded.

## 2. The contact valuation is diagonal on this basis

Use the actual complete chart

    x=c+t^(dH)+z*t^R, y=t^(-H).

Then

    X=t^(dH)*(1+z*t^(-a_step)),
    v=z*t^(-a_step)

EXACTLY, and

    B_(a,b,j) -> z^j*t^w*(1+z*t^(-a_step))^a,
    w=H*(d*a-b)-a_step*j.                              (3)

The highest radial coefficient of this basis element is z^j at degree w, with coefficient 1. Distinct normal triples have distinct pairs (w,j): at fixed j, d*a-b determines (a,b) uniquely under (1). Consequently no nontrivial linear combination of different basis elements can cancel its complete highest radial row.

Thus, for arbitrary source coefficients, deg_t F<=s is equivalent to setting to zero precisely those normal-basis coefficients with w>s. A prescribed row [t^s]F=h(z) fixes each coefficient with w=s individually; if a requested z^j has no such basis element, that row is outside the source image. All elements with w<s are independent completion variables before the other marks and source equations are imposed.

This is a full coefficientwise image statement, not an associated-graded strictness assumption. It follows from the exact binomial identity (3). No high source coefficient has been forgotten: (1)-(2) span the entire original rectangle.

For a coprime contact (m,n,E,D), take s_F=mD, s_G=nD and retain the complete prescribed polynomials h,k. Both endpoint equations are still equations on the same normal coefficients. The contact leading rows alone must not replace the full source ideal below.

## 3. Exact bracket structure constants

For two basis monomials B_(a,b,j), B_(c,e,k), direct differentiation using v=X*y^d-1 gives

    {B_(a,b,j),B_(c,e,k)}
      =(a*e-b*c)*X^(a+c-1)*y^(b+e-1)*v^(j+k)
       +[k*(d*a-b)-j*(d*c-e)]
          *X^(a+c)*y^(b+e+d-1)*v^(j+k-1).             (4)

The bracket convention is F_x G_y-F_y G_x. Terms whose displayed integer coefficient is zero are omitted before forming any negative exponent. Whenever a coefficient is nonzero its displayed exponents are nonnegative. The two terms where both derivatives hit v cancel identically; the four cross terms give the second coefficient in (4).

Reduce each monomial X^A*y^B*v^J in (4) back to (1) with

    r=min(A,floor(B/d)),
    X^A*y^B*v^J=X^(A-r)*y^(B-dr)*sum_(ell=0)^r
                         binom(r,ell)*v^(J+ell).       (5)

Equations (4)-(5) are exact integer structure constants. They do not use numeric roots, field fractions, or a generic pivot.

Write every allowed completion as F=sum f_i B_i, G=sum g_j B_j, including its fixed top coefficients from section 2. If C_ij^k are (4)-(5), the ENTIRE constant-Jacobian system is

    sum_ij C_ij^k f_i g_j - kappa*delta_(k,(0,0,0))=0
    for EVERY occurring output basis index k.          (6)

There are finitely many rows: the source bracket lies in rectangle (I_F+I_G-1,J_F+J_G-1). These rows are equivalent to the ordinary source coefficient rows by the unit-triangular basis change, including all positive and negative terminal source rows after pullback.

## 4. Actual finite incidence ring and honest boundary

For this fixed single-centre parameter family, let I_original be every additional actual H6/source marking equation, expressed through the exact source binomial expansions in section 1. Let I_top impose the specified terminal h,k and all w>s zero rows. The exact completed source-contact ring is

    K[f,g,kappa,retained_auxiliaries]/(I_original,I_top,(6)).

On kappa!=0 adjoin v_source with v_source*kappa-1. No separate endpoint constants are introduced. Auxiliary U1 quantities must be constrained by their exact defining coefficient equations if retained as variables; they are not free replacements for F or G.

This construction is uniform in d,H,R, rectangles, m,n and all coefficients within this single-centre family. It does not cover arbitrary sums of positive center powers or the general swapping chain without the separate 003 construction. It proves neither that (6) has no completion nor that a finite sample settles arbitrary parameters. The remaining substantive goal is a unit-ideal certificate or universal obstruction for these completed rings, followed by the all-chain extension.

## Predictions before checker execution

P1: source expansion and reconstruction using (1)-(2) are mutually inverse, including c=0 and nonzero c.
P2: every normal triple has the exact top row (3); distinct triples cannot collide in (w,j).
P3: (4)-(5) agree with independent direct x,y differentiation.
P4: R9-02's descended control retains its two nonconstant source rows; the full coefficient system must reject it on BOTH quadratic beta roots.
P5: no claim of the full saturation being a unit ideal is predicted from these tests alone.
