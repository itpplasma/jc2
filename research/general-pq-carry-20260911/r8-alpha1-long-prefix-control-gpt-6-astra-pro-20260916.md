# R8-8 lemma 3: arbitrarily long exact source prefixes with all ties retained

AUTHOR PROOF, awaiting independent review. Assume an actual nonzero-source R4 profile in the label subfamily a=1,e=1, b>=4. No hypothesis is imposed on any middle profile coefficient; all profile roots and zero strata are retained. There are no extra literal-descent marks in this statement. The central equations force P=1, K=b-1, c=b-2, L=bc. Let Q>=1 be admissible, R=bQ+1, m=(b-1)Q+1, n=cR. This note proves a boundary lemma and a countercontrol to bounded-prefix exclusion, NOT a full completion theorem.

## 1. Bottom-row rigidity, uniform in Q

Write the profile pair as

    z=r^Q*v^R,
    F0=r*v*U(z),       G0=r^c*V(z),
    U(0)=u,           V(0)=w,
    J(F0,G0)=chi*r^c, chi=-c*u*w!=0.                    (1)

These forms follow directly by reversing the R4 profiles using PK=ba-e and PL=bc-1+e. Alternatively direct differentiation verifies them against the tied exponents. In particular u,w are nonzero; no middle coefficient is divided out.

For ANY actual full-source completion F,G in envelope (8.1), the lower support bound gives

    F(r,0)=constant,       [v]F=linear polynomial in r,
    G(r,0)=degree-c polynomial with leading coefficient w.

Indeed floor(m/R)=0 and floor((m+Q)/R)=1, whereas n=cR. Subtract the F constant. The v^0 Jacobian row is then

    -([v]F)*d_r G(r,0)=chi*(r+1)^c.                     (2)

The first factor has degree one and leading coefficient u. Unique factorization in the characteristic-zero polynomial ring forces

    [v]F=u*(r+1),       G(r,0)=w*(r+1)^c+B              (3)

for a constant B. Thus the bottom row forces a translated critical root; it is not a free profile choice.

For b=4 (c=2), the next row gives one further necessary identity:

    ([v^2]F)(-1)=u.                                    (4)

To prove it, write x=r+1, [v^2]F=A*x+B2 and [v]G=G1(x). Comparing the v^1 coefficient gives

    u*(1-x*d_x)G1 = 4*w*x*(A*x+B2)-4*u*w*x.

The coefficient of x on the left is zero, so B2=u. This uses every source term on that row. It makes no assertion about higher coefficients.

## 2. A full-support control, not merely truncated polynomials

Starting with ANY full profile pair (1), form the explicit polynomials

    Fstar=F0+u*v*(v+1),
    Gstar=G0+w*((r+v+1)^c-r^c).                         (5)

All tied coefficients, including zero ties, and both highest transverse rows are unchanged. For F the added terms have r-degree zero and v-degree at most two. For G the r^c term cancels, leaving r-degree at most c-1, v-degree at most c, and rho-weight at most R(c-1)<n. Thus both corrections lie strictly inside the exact envelope. No support enlargement is used.

Let ell be the least positive index of a nonzero coefficient of U or V. Both polynomials are nonconstant with degrees K,L, so ell exists. Direct differentiation of (1) yields the profile identity

    -c*U*V+z*(m*U*V'-n*U'*V)=chi.                     (6)

Its z^ell coefficient is

    (ell*m-c)*u*V_ell=(ell*n+c)*w*U_ell.                (7)

Since m>c, both multipliers are nonzero. Thus U_ell and V_ell are BOTH nonzero. This explicitly preserves all possible zeros at earlier indices.

## 3. Exact first failed row of the control

Define the full residual

    Dstar=J(Fstar,Gstar)-chi*(r+v+1)^c.

Then the exact v-adic order is

    ord_v Dstar=ell*R.                                 (8)

In particular ALL rows [v^h]Dstar=0 for 0<=h<ell*R, including every power of r on each such row. Nevertheless Dstar is not zero.

Proof. Put Flow=u*r*v, Glow=w*r^c, DeltaF=u*v*(v+1), DeltaG=w*((r+v+1)^c-r^c). Direct differentiation gives

    J(Flow+DeltaF,Glow+DeltaG)=chi*(r+v+1)^c.

Subtract this from the expansion of J(Fstar,Gstar), and use J(F0,G0)=J(Flow,Glow). The result is the exact identity

    Dstar=J(F0-Flow,DeltaG)+J(DeltaF,G0-Glow).           (9)

The first high term of F0-Flow has v-exponent 1+ell*R; that of G0-Glow has exponent ell*R. Therefore (9) has no row below ell*R. Its first candidate row is

 [v^(ell*R)]Dstar =
   -u*(c+ell*Q)*V_ell*r^(c+ell*Q-1)
   -c*w*(1+ell*R)*U_ell*r^(1+ell*Q)
                  *((r+1)^(c-1)-r^(c-1)).             (10)

Using (7), the coefficient at the highest displayed r power, r^(c+ell*Q-1), equals

    -w*U_ell * (
      (c+ell*Q)*(ell*n+c)/(ell*m-c)
      +c*(c-1)*(1+ell*R)).                             (11)

The rational number in parentheses is strictly positive: c>=2, Q>=1, ell>=1 and m>c. This is a statement about positive integer label parameters, not a reality assumption on profile coefficients. Since w*U_ell!=0, (11) is nonzero over every characteristic-zero field. Thus (8) is proved for every profile, including c=2 where the two summands of (10) have the same r power.

## 4. Consequences and the next equation

This proves that the specific bottom-row repair (5) NEVER completes the source. More importantly, the first R rows of the Jacobian together with ALL ties and highest transverse rows cannot exclude the a=1,e=1 label family: the polynomials (5) satisfy them. Since R=bQ+1 grows without bound in admissible Q, no Q-independent bound on such a v-row prefix can prove emptiness in this family (whenever actual profiles exist at those labels). This conditional qualifier matters: the theorem constructs controls from profiles; it does not assert profile existence for every Q.

For K=3 this applies to the b=4 type, m=3Q+1,n=8Q+2 with Q even. It does NOT apply to the b=8 type a=2. The second type, including its middle-zero strata, remains present.

An arbitrary completion can add many other interior coefficients to (5), potentially canceling (10). Nothing above prohibits those compensators. A valid uniform theorem must use the higher equations and prove that every such compensation fails, or exhibit an exact reduction to another proved residual system. Neither implication has been proved here. The companion gauge note removes only target automorphism directions and does not remove these genuine compensators.

## Verification

The companion SymPy checker differentiates the defining polynomials in (5), computes the full residual, verifies the identity (9) with the profile residual retained, and checks the first failed row (10) on several label/zero-prefix choices. The paper proofs above are uniform; the examples are implementation checks, not extrapolations. No rational Groebner basis or finite-row sufficiency assumption is used.
