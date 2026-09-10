# The noncoprime initial scheme is finite over an affine resonance algebra

10 September 2026. Author derivation, independent review pending. Separate extension; universal-pole-initial.md remains frozen. Let n,m and I_init be as in that note, with g=gcd(n,m)>1.

## Canonical parameters and the reduced scheme

Define D(t)=(A(t)^(g/n))_+=t^g+d_2t^(g−2)+...+d_g. Each d_j is a rational polynomial in u_2,...,u_j, homogeneous of weight j, with coefficient g/n on u_j. Therefore k,d_2,...,d_(g−1) are algebraically independent polynomial coordinates. Let S0=Q[k,d_2,...,d_(g−1)].

The initial-variety classification gives A=D^(n/g), B=D^(m/g), D(k)=0. The last equation eliminates

 d_g=−k^g−Σ_(j=2)^(g−1)d_j k^(g−j).

Consequently the reduced initial ring is exactly S0. This is a smooth affine space of dimension g−1, not a collection of unexplained proper-power components. The identification is defined over Q: substitute the displayed d_g and expand D^(n/g) to recover every u_j, and use the triangular root coefficients for the inverse parameter map.

## Finiteness before discarding nilpotents

The FULL ring R/I_init is finite over S0. Indeed kill k,d_2,...,d_(g−1). Its reduced variety is then only the origin: D(k)=0 forces d_g=0, and A=D^(n/g) forces every u_j=0. Thus the resulting positively graded quotient is finite-dimensional over Q. Lift finitely many homogeneous representatives. Graded induction expresses every element of R/I_init as an S0-linear combination of those representatives. This proves finiteness of the original nonreduced ring, not only its reduction. Its nilradical is nilpotent because the ring is Noetherian.

The same filtered induction applies to the full deformed compatibility algebra (4) of universal-pole-initial.md over any coefficient algebra E. Namely, take homogeneous expressions of leading terms using I_init and the above S0-module representatives, then replace each highest generator by the corresponding full equation, whose difference has smaller weight. It follows that the full compatibility algebra is finite over the image of

 E[k,d_2,...,d_(g−1)].

No freeness or injectivity over this parameter ring is asserted for arbitrary deformations. If E is normal and an actual rational solution has all g−1 displayed resonance parameters in E, then every other normalization coordinate is integral over E and therefore also belongs to E. The unresolved regularity is precisely concentrated in these free resonance parameters.

For a general noncoprime vertical-degree Keller pair, the leading coefficient root and normalization must still be justified: the coprime adapter cannot simply be reused with h^n,h^m assumed. The finite-algebra statement itself concerns the normalized equations once they have been supplied.

## Exact polynomial pole control

There is a genuine obstruction to forcing resonance regularity from only the high compatibility and polynomial constant rows. Set n=4,m=6,g=2, h=x², k=1/x and t=x²y+1/x. Let

 D(t)=t²−x^-2,
 U=D(x²y+1/x)=x⁴y²+2xy,
 P=U²,                  Q=U³.

P and Q are actual polynomials in x,y of y-degrees 4 and 6. Their ordinary top forms are (x²y)^4 and (x²y)^6, with an unbalanced primitive two-line root. Their constant rows vanish. Their monic normalized polynomials A=D² and B=D³ satisfy every high tail equation with all lower Magnus constants zero. Nevertheless k and the depressed coefficients have finite poles at x=0. Their bracket is zero, not a nonzero constant. Thus this is not a Keller counterexample; it proves that the nonzero Jacobian equation must do additional work to control the resonance parameters, even after all original polynomial coefficients are regular.

No general theorem controlling those parameters from the nonzero scalar Jacobian row has been produced here. The affine resonance algebra is a precise finite-dimensional parameterization of the remaining initial obstruction, not a proof that it disappears.
