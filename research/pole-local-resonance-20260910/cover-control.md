# Exact nonzero-Jacobian pole control: descent cannot be dropped

10 September 2026. AUTHOR DERIVATION, independent review pending. This is NOT a polynomial Keller counterexample. It is an exact all-orders control against replacing original polynomial descent by polynomiality on an auxiliary ramified cover.

## 1. A full family, not a truncation

Choose integers r>=s>=1, put e=r+3s, and work in C[z,y]. Define

 D=z^(2r)y^2+2z^(r-s)y,
 P=D^2+z^(r+s)y+1,
 Q=D^3+(3/2)(z^(r+s)y+1)D+(3/8)z^(2s).

Every coefficient is polynomial in z and y, and deg_y P=4, deg_y Q=6. Direct differentiation gives the FULL identity

 [P,Q]_(z,y)=-(3s/4)z^(e-1).                                (1)

Let X=z^e and use the genuine extended derivation d/dX=(e z^(e-1))^-1 d/dz. Rescale Qstar=-4e Q/(3s). Then

 [P,Qstar]_(X,y)=1.                                         (2)

This identity holds exactly in C(z)[y], not just to a bounded jet order.

## 2. The normalization has poles

Set h=z^r, k=z^-s, t=h y+k, v=z^s, and W=t^2-v^-2. The monic normalized pair is

 A=W^2+v t,
 B=W^3+(3/2)v t W+(3/8)v^2.

Substitution t=z^r y+z^-s gives exactly P,Q above. In particular the depressed quartic coefficients are

 u_2=-2z^-2s, u_3=z^s, u_4=z^-4s,

and k has a genuine pole. Nevertheless A(k)=1 and B(k)=(3/8)z^(2s) are polynomial on the cover. Thus this control retains polynomial cover coefficients, both polynomial constant rows, the high Magnus equations, and a nonzero full scalar Jacobian row. It improves on a bracket-zero control only in this explicitly enlarged coefficient category.

For a paper verification of the whole family, treat v as an independent variable. With W=t^2-v^-2, direct rational differentiation gives

 [W^2+v t, W^3+(3/2)v t W+(3/8)v^2]_(v,t)=-(3/4)v^2.

Multiplying by v'=s z^(s-1) and then h=z^r proves (1), and the chain rule proves (2). No uncomputed remainder or generated mode is omitted.

## 3. Exactly why it is not an original JC2 input

The pair does NOT lie in C[X,y]=C[z^e,y]. Its constant row is already enough to see the failure:

 Q(z,0)=(3/8)z^(2s),             0<2s<e.

That monomial is not invariant under z -> zeta z for all e-th roots of unity. The nonzero scalar equation has not supplied the missing deck symmetry.

The particularly relevant specialization r=3,s=1,e=6 even has descending leading coefficients:

 [y^4]P=z^12=X^2,              [y^6]Q=z^18=X^3.

Thus its top monomials have the intended (X y^2)^2,(X y^2)^3 form. Its lower coefficients, including Q(z,0)=(3/8)X^(1/3), still do not descend. A correct argument must inspect all lower coefficients, not just leading powers, constant bracket, or the existence of a smooth ramified chart.

## 4. Consequence for the proposed pole-local attack

The implication "nonzero scalar Jacobian plus polynomiality on the cover forces every normalization pole to disappear" is false. Equations (1)-(2) and the pole k=z^-s give an exact countercontrol.

This does NOT refute the desired implication with the full original C[x,y] descent conditions imposed. In boundary-and-ramification.md those conditions are the fixed mu_beta characters and the original polynomial support. They remain essential. For the actual covered two-line inputs, the first forced tail coefficient has nonzero divisor p*(beta-alpha), so simply declaring the first scalar forcing incompatible with resonance is also not a valid proof.

The surviving task is to prove regularity or admissible polynomial degree reduction using BOTH the complete coupled equations AND those descent constraints, uniformly in all degree parameters. This note does not solve that task, and its control is not evidence for a genuine JC2 counterexample.

No external code or proof text was used. The construction is an independently derived rational identity; no novelty, independent review, or formal verification is claimed.
