# Two-axis residue certificates with every lower coefficient retained

10 September 2026. Author derivation, independent review pending. This is an explicit producer of consequences of the ORIGINAL Jacobian ideal on a fixed monic two-line chart. It does not prove that those consequences generate the inverse obstruction. No novelty claim for the classical Laurent-residue mechanism. No repository files edited.

## 1. Fixed chart and finite coefficient formula

Let H=x^a y^b with positive coprime unequal integers a,b, g=a+b, q>=2, and

 Q=H^q+Δ,                    deg Δ<=qg−1.

Retain every coefficient of Δ. In the ring of descending total-degree formal Laurent series define

 T=Q^(1/q)=H(1+Δ/H^q)^(1/q).

Each homogeneous coefficient is a Laurent polynomial, with poles allowed at both axes. For a series L write Res L=[x^-1 y^-1]L. This residue is defined degreewise and all expressions below require finitely many terms.

For s>=1 and β=(β1,β2) nonnegative define M_s(β)=Res x^β T^s. The exact finite formula is

 M_s(β)=Σ_(j=0)^(sg+|β|+2) binom(s/q,j)
   [x^(a(qj−s)−β1−1)y^(b(qj−s)−β2−1)] Δ^j.                 (1)

A coefficient with a negative exponent is zero. Proof: expand T^s=Σ binom(s/q,j)H^(s−qj)Δ^j and extract the indicated monomial. Its j-th summand has largest total degree at most sg−j, so after multiplication by x^β it cannot contribute to degree −2 when j>sg+|β|+2. Formula (1) is a polynomial in original Q coefficients with rational constants; only fixed rational denominators occur. No coefficient parameter is inverted.

The first scalar residue μ_1=M_1(0) is the coefficient of total-degree loss g+2 from the root T. Its explicit expression is (1) with s=1, β=0, hence j<=g+2. It depends on the mixed lower layers, not merely the leading powered rows.

## 2. Scalar and mixed original-generator certificates

Let P be any polynomial of degree at most D, retaining every coefficient. Fix a nonzero scalar c and write

 J=[P,Q]−c=Σ_β J_β x^β.

For any two degree-descending Laurent series for which the indicated products are defined, Res[A,B]=0. Indeed a monomial pair contributing to x^-1 y^-1 in the bracket must have opposite exponent vectors; their determinant is zero. Thus formal differentiation and the chain rule give

 0=Res[P,Q^(1+s/q)/(1+s/q)]=Res T^s[P,Q].

Consequently the scalar residue has the explicit certificate

 c μ_s = −Σ_β J_β M_s(β),                  μ_s=Res T^s.       (2)

All β have |β|<=D+qg−2. For the normalized Jacobian ideal c=1, formula (2) is directly an original-generator ideal-membership identity, with no power or radical passage. For a general fixed c≠0 one may divide by that fixed scalar.

More strongly, for every k>=0,

 0=Res[P^(k+1)/(k+1),Q^(1+s/q)/(1+s/q)]
  =Res P^kT^s[P,Q].

Define μ_(k,s)=Res P^kT^s and M_(k,s)(β)=Res x^βP^kT^s. Then

 c μ_(k,s)=−Σ_β J_β M_(k,s)(β).                              (3)

This is genuinely coupled: both P and Q occur in the residue. An exact finite compiler is

 M_(k,s)(β)=Σ_γ [x^γ]P^k · M_s(β+γ),                        (4)

using formula (1) on each summand. Since |γ|<=kD, a uniform binomial cutoff is sg+kD+|β|+2. This gives finite rational polynomial cofactors for every k,s. These are algebraic identities before quotienting and remain valid after specialization to arbitrary Q-algebras, including nonreduced ones, on the fixed monic leading-form chart.

## 3. Nontrivial first obstruction and generating identities

For H=x²y, q=2, Q=x⁴y²+x, the root begins

 T=x²y+(1/2)x^-1y^-1+lower total-degree terms.

Thus μ_1=1/2, and (2) excludes every polynomial Keller mate. This Q is smooth: Q_y=2x⁴y and Q_x=4x³y²+1 have no common zero. Hence the residue obstruction detects more than a critical-point obstruction.

All residue classes in s are retained. The class q|s is identically zero, since T^s is a polynomial. For the other classes the exact generating identity is

 Σ_(s>=0) μ_s z^s
   =Res 1/(1−zT)
   =Σ_(r=0)^(q−1) z^r Res [T^r/(1−z^qQ)].                  (5)

The corresponding moment recurrence is

 M_(s+q)(β)=Σ_γ [x^γ]Q · M_s(β+γ).                          (6)

Multiplying the integrands by P^k gives the mixed versions. Equations (5)–(6) are exact, but (6) is an infinite shifted-moment hierarchy, not a proved finite scalar recurrence or a finite test for vanishing of every moment. No such finite closure is inferred here.

## 4. Exact all-moment limitation, including a smooth Q

Take H=xy² and

 P=H³=x³y⁶,                Q=H²+x=x²y⁴+x.

The degrees 9 and 6 do not divide one another. Their top forms have the required common primitive two-line root. Q is smooth: Q_y=4x²y³=0 implies x=0 or y=0, and then Q_x=1. Nonetheless this pair is NOT Keller:

 [P,Q]=−6x³y⁵.

Every scalar AND mixed residue μ_(k,s) vanishes for all k>=0,s>=1. Indeed

 P^kT^s = x^(3k+s)y^(6k+2s)
          Σ_(j>=0)binom(s/2,j)x^-j y^-4j,

and each y exponent is even, so none equals −1. This is an exact all-parameter-index negative control: even the entire mixed residue family, together with the leading geometry and smoothness of Q, does not replace the full lower Jacobian equations. It is not a Keller counterexample and does not refute the possibility of using the residue certificates together with all those equations.

In fact this Q has no polynomial Keller mate, as can be seen without any external injective-line theorem. Fix t≠0 and on the fiber Q=t put

 w=Q_x=1+2xy⁴;              w²=1+4t y⁴,
 x=(w−1)/(2y⁴).

The smooth compactification of this quartic double cover carries the nonzero holomorphic differential dy/w. At a branch point w=0, differentiating w²=1+4t y⁴ gives dy/w=dw/(8ty³), which is regular. At infinity put u=1/y and v=w/y²; then v²=u⁴+4t and dy/w=−du/v, again regular since t≠0. At all other finite points regularity is immediate.

If [A,Q]=c≠0 for a polynomial A, its restriction to the fiber obeys

 dA=−c dy/w.

The restriction is a meromorphic function on the compact curve. A pole of a meromorphic function produces a pole of its differential in characteristic zero, so the displayed holomorphic differential implies A has no poles. A holomorphic function on the compact curve is constant, contradicting the differential being nonzero. This independently proves that the vanishing residue family misses an actual obstruction even for a smooth two-line Q. It does not supply the missing general period/compatibility theorem.

## 5. Present frontier

Equations (1)–(4) are explicit finite original-Jacobian certificates retaining all lower coefficients, in both scalar and coupled forms. They are useful inputs to full coefficient elimination. The first obstruction to treating them as a completion is exact: the all-moment control in Section 4 satisfies every residue equation but fails the lower Jacobian equations, and its smooth Q has a nonzero holomorphic period obstruction invisible to these residues. No proof that the residue-generated consequences, combined with the remaining original equations, force r_D nilpotence has been produced. The full translated/conjugated inverse-residual requirement is unchanged.
