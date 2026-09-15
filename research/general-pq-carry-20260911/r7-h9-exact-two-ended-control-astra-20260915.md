# R7-4 C: exact same-pair endpoint control and the indispensable image mark

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This section supplies a hostile control for the source-contact exit, NOT
an exclusion of all marked exits and NOT a plane Keller counterexample.

The full marked H10 two-endpoint statement is not refuted: its image marks
are essential. What is refuted is replacing them by the two endpoint
windows, even when those windows are satisfied by the SAME finite F,G,
all negative kernels are retained, and the ENTIRE source equation holds.

## C1. The exact pair

Put Z=1+u*t^3 and

    F=Z^4/t^2+Z,
    G=Z^6/t^3+(3/2)*Z^3/t+(3/8)*t.                   (C1)

Then F,G belong to C[u,t,t^-1] and

    J_(u,t)(F,G)=(3/8)*t^3.                          (C2)

Their exact upper and lower data are

    deg_t F=10, [t^10]F=u^4, ord_t F=-2, [t^-2]F=1;
    deg_t G=15, [t^15]G=u^6, ord_t G=-3, [t^-3]G=1.  (C3)

Thus the coprime upper labels are (m,n)=(2,3), W=5, M=u^2, while p=3.
U1's high root denominator is gcd(10,4)=2, and its opposite-endpoint
root denominator is D_-=2, with delta_-=1. The source lies strictly
between the two homogeneous endpoint blocks: p=3<=10-2 and p>-2-1.
Every high row and every homogeneous low row therefore vanishes.
All remaining rows also satisfy the source, by (C2).

### Proof of the full source, independently of endpoint projection

Temporarily regard Z,t as independent variables. Direct differentiation
of (C1) gives J_(Z,t)(F,G)=3/8: the Z^9/t^6 and Z^6/t^4 terms cancel,
as do the remaining Z^3/t^2 terms. Since dZ/du=t^3, the chain rule gives
(C2). Expansion of Z=1+ut^3 gives exactly the extrema in (C3). QED.

The same construction originates from the genuine polynomial contact
pair

    H=delta*t*(1+delta^3*t),
    K=(3/8)*t*(1+4*delta^3*t+(8/3)*delta^6*t^2),
    J_(delta,t)(H,K)=(3/8)*t.

Substitute delta=u*t^2+t^-1. Its determinant is t^2, yielding (C1)--(C2).
The original contact normal (-1,3) becomes (-7,3), with

    D=3*5-7*2=1, T=(3+1)*3-7=5=(m+n)D.

This is a SOURCE-CONTACT equality, not a strict-gap counterexample.
Its slope b/a=3/7 is outside the b>a theorem in R7 section A. This scope
boundary is recorded rather than silently extending that theorem.

## C2. Both complete endpoint projections reconstruct this same G

Choose the branches of F^(3/2) with leading coefficients u^6 at infinity
and 1 at zero. In BOTH completions the exact binomial expression is

    F^(3/2)=Z^6/t^3 * (1+t^2/Z^3)^(3/2).             (C4)

The first three binomial terms are precisely G. At infinity, the next
term has order t^3/Z^3=O(t^-6), since Z~u*t^3; all subsequent terms are
lower. Hence

    [F^(3/2)]_(t>=0,infinity)=G_+.                    (C5)

At zero, Z=1+O(t^3), so the next term is O(t^3), and all subsequent
terms have still higher order. Consequently

    [F^(3/2)]_(t<0,zero)=t^-3+(3/2)t^-1=G_-.          (C6)

Combining (C5)--(C6) proves

    G=[F^(3/2)]_(>=0,infinity)+[F^(3/2)]_(<0,zero).    (C7)

This is ONE F and ONE G, not two independently chosen endpoint witnesses.
It is the actual U1 high/low root construction with c_3=d_3=1 and all
other available constants zero. The other constants remain available in
the theorem; this particular control simply lies on their zero stratum.
The negative endpoint data are actual: ell=-2, A_-=1, allowed bottom -3.
No negative tail was assigned the original G support after subtraction.

An independent checker reconstructs (C5) and (C6) by the coefficient
recurrence U*(U^q)'=q*U'*U^q from the expanded F, rather than reusing the
Z-binomial formula. Its reconstructed positive and negative parts add to
the exact G in (C1).

## C3. The explicit failed atlas mark

Take the numerical source chart rho=5,h=1, so p=rho-h-1=3:

    x=u*t^5, y=t^-1.

A source monomial x^A y^B, with A,B>=0, maps to u^A t^(5A-B).
In particular a polynomial in the image must have NO u^0 t^j term with
j>0. However (C1) gives

    G(0,t)=t^-3+(3/2)t^-1+(3/8)t.                    (C8)

The last term corresponds to y^-1 and violates the image condition.
Thus this pair does NOT descend to C[x,y]. It is not a marked H6 pair;
no valid starting-face classification or other missing mark is asserted.
Even h=1, where the deck condition is vacuous, does not repair (C8).

This explicitly identifies the missing information rather than saying
only that a local control might fail some unspecified global condition.
The pair satisfies the whole Laurent source system and both endpoint
projections, but not the complete marked system.

## C4. Relation to the four U2 obstructions

O1, negative endpoint modes: the control retains them and has an exact
negative endpoint and its complete root projection. Omitting them would
not be a valid test of the proposed argument.

O2, nonpositive digit valuations: no digit positivity is used. All equations
are computed on the finite actual Laurent pair.

O3, effective indices: the two endpoint denominators are computed from
their full divisors, not equated with W or with the deck degree.

O4, literal versus adapted degree: the failed image exponent is explicit.
No shear or monomial change is declared an adapted-collapse operation;
its determinant and transported contact normal are both recorded above.

## Remaining proof obligation and controller handoff

The marked source-contact exit cannot be excluded solely by the same-pair
identity (C7), even supplemented by every Laurent Jacobian row. The next
argument must use the actual image constraints at u=0 and the other
marked boundary components, or a genuinely equivalent global condition.
This is consistent with, not a criticism of, the full H10 marked target.

A useful regression for the existing H10 endpoint checker is (C1): it must
accept all endpoint and Jacobian rows and reject (C8) at the image stage.
For the general b>a contact rays in R7 section A, the new exact input is

    nD X f'g-mD X fg'+c0 fg=C,

with the degree conditions and BOTH orientations given there. Any proposed
uniform endpoint functional should be checked against this complete face
equation and against (C1), not just against separate endpoint witnesses.
No new heavy-CAS run, fixed-degree extrapolation, or universal certificate
is claimed. The controller's T1--T3 barriers remain unchanged.
