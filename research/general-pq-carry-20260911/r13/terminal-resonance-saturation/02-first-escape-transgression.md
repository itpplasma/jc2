# First-escape transgression: literal common-power controls

Status: AUTHOR-PROOF / NEGATIVE CONTROL; independent review pending.
These results do not assert an actual Keller counterexample or H9/H10 closure.
The same-contact stable-lattice fallback is carried out in note 06; the new
strict-scale extractor is tested in note 07.

## 1. A field-only common-power step cannot be extended to nilpotent bases

R12-03/08, at 877c3d5cc8822cd13e72557437bfe57d7cf0b4d7, correctly states its polynomial common-root theorem over a field. The following is a control against strengthening it to all coefficient rings.

THEOREM NC1. Let N>=2, let m,n be positive coprime integers, and let E,a>=1 satisfy

    (N-1)(E+a) <= min(m,n)E.

In A=Q[epsilon]/(epsilon^N), put

    R=z^E+epsilon*z^(-a),
    H=sum_{j=0}^{N-1} binom(m,j) epsilon^j z^(mE-j(E+a)),
    K=sum_{j=0}^{N-1} binom(n,j) epsilon^j z^(nE-j(E+a)).

Then H,K are monic POLYNOMIALS of degrees mE,nE, with

    H=R^m, K=R^n,
    H^n=K^m,
    n H'K-m HK'=0

in the literal Laurent ring. There is no polynomial common primitive T congruent to z^E modulo epsilon. The negative coefficient of R generates an ideal of exact nilpotence order N.

PROOF. The degree inequality makes every displayed exponent nonnegative. The finite binomial theorem in A gives the two power identities, and differentiation gives the Wronskian identity. A putative polynomial T=z^E+epsilon T1 modulo epsilon^2 satisfying T^m=H would satisfy

    m z^((m-1)E) T1 = m z^((m-1)E-a),

so T1=z^(-a), impossible in Q[z]. Finally epsilon^(N-1)!=0 and epsilon^N=0 in A. This proves the stated exact order without reducing the scheme. QED.

For every N take E=N-1, a=1, m=N, n=N+1. Thus the phenomenon occurs at arbitrarily high nilpotence orders while BOTH power caps are retained. This does not disprove a record-dependent power bound; it disproves extracting a polynomial primitive from the two caps by the field argument.

The smallest example is

    H=z^2+2epsilon, K=z^3+3epsilon*z, epsilon^2=0.

Its exact unquotiented residuals are

    3H'K-2HK'=-12epsilon^2,
    K^2-H^3=-3epsilon^2 z^2-8epsilon^3.

Both vanish in A, but the unique normalized formal primitive is z+epsilon/z.

## 2. The affine source smooths the doubled-point relation

THEOREM NC2. Over S=Q[a,kappa]/(kappa-3a^2), define

    h=z^2+a, k=z^3+(3/2)a*z.

Then

    3h'k-2hk'=-3a^2=-kappa.

For the terminal contact labels m=2,n=3,D=E=1, c=4, h0=k0=1,

    [xi^4](1+a*xi^2)^(3/2)=3a^2/8=kappa/8,
    [xi^4](1+(3/2)a*xi^2)^(2/3)=-a^2/4=-kappa/12.

At kappa=0 the coefficient scheme is the doubled point Q[a]/(a^2). After kappa is inverted it is nonzero: a=1,kappa=3 is a point, and the ring is Q[a,a^-1]. Consequently no power of kappa belongs to the relaxed contact ideal (kappa-3a^2).

PROOF. Expand the Wronskian and the two binomial coefficients. The quotient identifications and the nonzero specialization are explicit. Equivalently the polynomial remainder of kappa^j modulo kappa-3a^2 is 3^j a^(2j), for every j>=1. QED.

There is even a bounded multiplicative module filtration illustrating the danger. Over B=Q[kappa], the algebra S is free with basis 1,a. Set F0=B, F1=S, and Fi=S for i>=1. Its associated graded is B[abar]/(abar^2), but a^2=kappa/3 in S and a is a unit after kappa inversion. Thus a bounded filtration with a nilpotent positive symbol does NOT by itself give nilpotence of the lifted element. A separated decreasing ideal filtration with the required termination property, or explicit ideal-power witnesses, is essential. Descending to the affine source grade can produce kappa rather than zero.

This is not a counterexample to the COMPLETE marked assertion: original inverse-image, endpoint and routing equations are not imposed in this contact control. It proves precisely that common-power nilpotence and the unit-times-kappa contact coordinate alone do not supply the missing marked annihilation.

## 3. Correct the printed pre-source jet equality without discarding the source formula

R12-15/02 at 4823b672328a45217266dad3b6ee08f77d852df3 prints an equality between the coefficients of Hbar^(n/m) and Kbar^(m/n) before its precise common-primitive formulation. That equality is false as written: with a=1 above, their xi^2 coefficients are 3/2 and 1.

The proof and the useful identities instead give

    Hbar^(n/m)=Kbar mod xi^c,
    Kbar^(m/n)=Hbar mod xi^c,

or Hbar=R^m, Kbar=R^n modulo xi^c. The two fractional series need not equal one another. The terminal coefficients (30)-(32) remain valid at the stated contact scope. This is a scoped wording repair, not a rejection of the terminal source-coordinate calculation.

## 4. Execution and subsequent pivots

The initial checkpoint had 67 PASS. The current main checker has 119 PASS,
0 FAIL under SymPy 1.14.0; the separate Darboux checker has another 41 PASS.
Binomial multiplication and a Vandermonde coefficient formula are separate
oracles for NC1. NC2 is checked by direct differentiation, finite series
coefficients and polynomial ideal remainders. The universal assertions are
proved above; the finite checks are controls, not terminal evidence.

Note 06 proves positive finite different for the SAME homogeneous contact,
despite every Laurent source row and the zero-flux mark, and identifies the
native polynomial-image failure. Note 07 tests the newly returned strict-scale
extractor. No actual complete-source saturation certificate has been obtained.

The earlier bounded-filtration display omitted the rational unit 1/3; the
identity a^2=kappa/3 is corrected in this version, consistently with the exact
ring and all checker formulas. Note 06's historical erratum refers to that
corrected display.
