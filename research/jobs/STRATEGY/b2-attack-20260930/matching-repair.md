# Matching at infinity: negative resonance and polynomial repair

1 October 2026. AUTHOR counterexample and repair, pending independent review.
Input: `result.md` at `a5adb2f0a4734b463e9224e7070f88ebe5ed6ab9`.
This replaces Lemma M(c), not the open q-rigidity obligation. B2 and JC2
remain open. Theorems P, L and Q1 need their own audit.

## Exact failure

Take d=3, q1=y^3, all mu=0, and lambda=1/12. The matching coefficient is

    C(j)=3/(8 lambda)+lambda(4j-6)=(j+12)/3.

It vanishes at j=-12, below the claimed termination window -1 through -6.
For every t in C the algebraic equation

    (A-y^6/12)(A+y^6/4)^3=(t/27)y^6

has a formal Laurent branch at infinity

    A=y^6/12+t*y^-12-9*t^2*y^-30+135*t^3*y^-48+... .

Indeed put Z=A/y^6 and h(Z)=(Z-1/12)(Z+1/4)^3. Then
h(Z)=(t/27)y^-18 and h'(1/12)=1/27. The formal implicit function theorem
gives the branch in C[[y^-18]]. Since h'(Z)=4Z(Z+1/4)^2, differentiation
gives 4yZZ'=-18(Z-1/12)(Z+1/4). Substituting A=y^6 Z yields exactly

    4yAA'=(3/8)(y^6-4A)^2.

For t nonzero all six stated tail coefficients vanish but a_-12=t is
nonzero. Thus neither formal uniqueness nor the claimed termination test
holds. This is a counterexample to an intermediate Laurent assertion,
not a polynomial counterexample to B2 or JC2.

More generally the resonance equation combined with the leading equation
gives (j+2d)^2=12d. Integer resonances occur for d=3r^2, r a positive
integer, at j=-2d+6r for the negative leading root and j=-2d-6r for the
positive root. Only (d,lambda,j)=(3,-1/4,0) has j nonnegative.

## Replacement using the polynomial residual

Fix monic q1 of degree d>=2, mu, and a leading root lambda. Seek a polynomial
A=lambda*y^(2d)+sum(a_j*y^j, j=0..2d-1). Write F=A*M-V as in `result.md`.
For j descending from 2d-1 to 0, row 2d+j has the form

    C(j)*a_j + K_j = 0,

where K_j depends only on fixed data and already determined higher
coefficients. Products involving a_j twice have degree at most 2j<2d+j;
every other unknown coefficient entering that row has index greater than j.
Hence, when C(j) is nonzero, set a_j=-K_j/C(j).

In the sole nonnegative resonance d=3, lambda=-1/4, the last row j=0 is
the compatibility condition K_0=0. Leave a_0 free until imposing the
initial condition a_0=-mu3^2/4. Test the compatibility condition as well.

After these steps F has degree at most 2d-1. The constructed polynomial
is a solution if and only if each of its remaining rows 0..2d-1 vanishes
and all initial conditions hold. This equivalence uses the polynomial
identity F=0, not uniqueness of a formal Laurent extension. In the
nonresonant case there is at most one polynomial A for the fixed data.
In the resonant case the prescribed initial constant again gives at most
one polynomial candidate. Existence still requires every residual row.

The construction is a finite, exact presentation for each arbitrary d.
It does not prove that the residual rows imply q-rigidity, mu2=0, or B2.
The weighted-polynomial matching assertion in M(d) can be used for the
nonnegative, nonresonant coefficients; it cannot assert uniqueness of
negative resonant coefficients.

## Origin resonance qualification

The coefficient (4k-12)A(0) in M(e) has a unique resonant index k=3 only
when mu3 is nonzero, because A(0)=-mu3^2/4. When mu3=0 that coefficient
vanishes for every k and the origin recurrence must be rebuilt. The exact
row y^3 identity 2(a2*mu2-3*mu0)=0 still holds with all initial conditions.

## Next mathematical discriminator

The homogeneous theorem P can survive this repair independently: it uses
root multiplicity parity, not Laurent uniqueness. Audit it and Q1 directly.
For the nonhomogeneous problem, any tail or double-cover mechanism must
prove the full residual polynomial identity uniformly; a finite number of
vanishing Laurent coefficients cannot substitute for it.
