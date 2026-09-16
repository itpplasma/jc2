# R9-09: three exact residue identities for the B8 central jets

Status: AUTHOR PROOF of necessary identities, unreviewed; completion emptiness remains OPEN. Continuation of note 09. These identities are derived here, rather than consumed from the fixed-Q certificate.

## 1. Exact setting and why the low-jet substitution is valid

At the B8 label of note 09 let Fbar=A(v)r^2+B(v)r+C(v) be the r-degree <=2 part of the actual F, and let Gbar be the r-degree <=5 part of G. The letters A,B,C in this note denote these coefficient series, not the chart depth, the integer C=55, or profile polynomials. Work over k[[v]], with A=x*v+O(v^2), x!=0, and C(0)=0 after a target translation. Put S(v)=tau+sigma*v and chi=-5xy, y!=0.

Note 09 gives

    J(Fbar,Gbar)=chi*(r+S)^6+v^8 E(r,v), deg_r E<=6.

Indeed the omitted F and G terms start at v^10 and v^9 or later, respectively, so their derivatives cannot affect the rows below v^8. The difference of the two displayed polynomials has r degree at most six, independently of the degrees of the omitted terms. All unknown coefficients of Fbar and Gbar remain present.

Set

    z=r+B/(2A), K=C-B^2/(4A), d=S-B/(2A).

The change r to z has Jacobian one. The quadratic becomes A*z^2+K. The part of Gbar even in z can be written uniquely as

    h2(v)*Fbar^2+h1(v)*Fbar+h0(v), h_i in k((v)).

Its Jacobian with Fbar is the odd part in z of the full Jacobian. Comparing odd powers z^5,z^3,z gives, up to errors with zero v-residue,

    h2' = chi*(3*d/A^3),
    h1' = chi*(10*d^3/A^2-6*d*K/A^3),
    h0' = chi*(3*d*K^2/A^3-10*d^3*K/A^2+3*d^5/A).

Every derivative of a Laurent series has zero coefficient at v^-1. Consequently the residues of all three right sides vanish for every actual completion.

To justify the error assertion, write the error as v^8 sum_(j=0)^6 e_j(v) r^j. Centering r changes coefficients by powers of B/(2A), whose pole order is at most one. In the even-G extraction above, a source monomial r^j contributes to h0' with pole order at most j, hence at most six; the bounds for h1',h2' are no worse. This can also be read directly by expanding each (z-B/(2A))^j and replacing z^2 by (Fbar-K)/A: val(A)=1 and val(K)>=-1. Multiplication by v^8 leaves valuation at least two. Thus no error term contributes a v^-1 coefficient. No convergence, actual quadraticity of the full F, or finite-prefix sufficiency is asserted.

## 2. Expanded formulas, retaining all coefficient functions

Divide the three necessary residues by the nonzero constant chi. The complete rational expressions are

    R2 = 3*S/A^3 - 3*B/(2*A^4),

    R1 = C*(-6*S/A^3+3*B/A^4)
       +10*S^3/A^2-15*B*S^2/A^3+9*B^2*S/A^4-2*B^3/A^5,

    R0 = C^2*(3*S/A^3-3*B/(2*A^4))
       +C*(-10*S^3/A^2+15*B*S^2/A^3-9*B^2*S/A^4+2*B^3/A^5)
       +3*S^5/A-15*B*S^4/(2*A^2)+10*B^2*S^3/A^3
       -15*B^3*S^2/(2*A^4)+3*B^4*S/A^5-B^5/(2*A^6).

The necessary equations are Res_v R2=Res_v R1=Res_v R0=0. These are exact rational identities, not numerically fitted constants. They hold at eta=B(0)=0 and at tau=0 without division by either quantity.

For example, if the full kernel/weight reconstruction supplies

    A=x*v+O(v^6), B=eta+b1*v+b2*v^2+b3*v^3+O(v^4),

then the first identity is exactly -3*b3/(2*x^4)=0, hence b3=0. That consequence uses the displayed absence of the intervening A coefficients; it is not asserted from support alone.

## 3. Scope and next elimination

These are necessary constraints on a finite collection of central jets for EVERY Q and actual profile of the B8 label. The nuisance coefficient functions B,C have not been fixed by an ansatz. The remaining task is to combine these identities with all justified kernel-weight constraints and original low rows, then test whether they force sigma=0. Three residue equations alone are not declared sufficient.

Prediction inherited from note 09: the original rows and these residues may eliminate the nuisance parameters and recover an all-shift analogue of the Q=1 certificate. Any consistent reduced system must be reported and repaired using its missing full weighted constraints.

PERSISTENCE DECISION: FOLLOW THROUGH. Next execute exact polynomial coefficient elimination, with a separate treatment of eta=0 and eta!=0 if a computational chart requires it. No rational Groebner-basis campaign is used.
