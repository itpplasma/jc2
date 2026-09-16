# R16-X3: an unbounded bottom-(2,3) exclusion

Date: 2026-09-16. Evidence label: AUTHOR-PROOF (independent review pending).

## Exact scope

Let B = C[q,w,r]/(q^2 r - T), T=w(w-1), with {q,w}=q^2,
{q,r}=2w-1 and {w,r}=2qr. Give q,w,r weights 1,0,-2.
There are no F,G in B with nonzero constant bracket and actual minimum
weights -2 and -3, respectively. The assertion also holds after exchanging
F and G. There is NO bound on their maximum weights or on any coefficient's
degree in w.

This is not the exclusion of every pair with MAXIMUM weights (2,3), not a
universal coprime-weight theorem, and not a proof of JC2. It eliminates a
particular lowest-weight stratum without a finite upper-support cap.

## Inputs and provenance

The exact weight decomposition and bracket formula were read in R15-X1,
`research/general-pq-carry-20260911/r15/x1-poisson-counterexample/05-unbounded-theorem-or-counterexample.md`
at 777467962092a1060b9a8e94de28f9f89c12368c. The one-shot top-(2,3)
prefix and nodal-pencil statements were read at
7574fda5ad0636b89e988bd2ee53bc2959aa42d2. They are not needed as hypotheses
of this bottom-row theorem. No prior author-proof is silently promoted.

The faithful localization sends a weight i term to q^i f_i(w). For i<0,
regularity is equivalent to T^ceil(-i/2) dividing f_i. Direct differentiation
in the localization gives

    {q^i f, q^j g} = q^(i+j+1) (i f g' - j f' g).        (1)

Every equation below is an equation of an actual pair F,G. Decomposability
is built in; solving a linear bracket equation on arbitrary bivectors is
not being substituted for the pair condition.

## The two decisive rows

Write

    F = q^-2 f + q^-1 a + f_0 + sum_(i>=1) q^i f_i,
    G = q^-3 g + q^-2 v + q^-1 b + g_0 + sum_(j>=1) q^j g_j,

where both sums are finite, f and g are nonzero, and all coefficients lie
in C[w]. The weight -4 equation is

    -2 f g' + 3 f' g = 0.                               (2)

Thus g^2/f^3 is a nonzero constant in C(w). Valuation at each irreducible
factor gives 2 ord(g)=3 ord(f), so f=alpha H^2, g=beta H^3 for a nonzero
polynomial H and nonzero complex constants alpha,beta. Rescale F and G
individually to make f=H^2 and g=H^3. The new bracket is still a nonzero
constant. Since T divides f and T is square-free, T divides H. Regularity
also gives T|a and T|b.

The next row, weight -3, is exactly

    -2 H^2 v' + 4 H H' v - 3 a H^2 H' + 3 a' H^3 = 0.

There are no omitted contributions: the only index pairs with i+j=-4
are (-2,-2) and (-1,-3). The displayed expression equals

    H^4 (-2v/H^2 + 3a/H)'.                             (3)

The constants of d/dw in C(w) are C. Consequently

    v = (3/2) H a + c H^2,  c in C.                     (4)

In particular T^2 divides v, a stronger condition than its original T
regularity requirement. Equation (3) is an exact elimination identity,
not a numerical solver's report of no solution.

## Global regularity now contradicts the nonzero bracket

Write H=T h, a=T A and b=T B. Substitution of T=q^2 r transforms the
negative-weight pieces into actual polynomial representatives:

    q^-2 H^2 = q^2 r^2 h(w)^2,
    q^-1 a   = q r A(w),
    q^-3 H^3 = q^3 r^3 h(w)^3,
    q^-2 v   = q^2 r^2 ((3/2)h(w)A(w)+c h(w)^2),
    q^-1 b   = q r B(w).

They all vanish on each affine line

    M_sigma = {q=0, w=sigma},  sigma=0,1,

with r arbitrary. Every positive-weight term also vanishes there, hence

    F|M_sigma = f_0(sigma),  G|M_sigma = g_0(sigma).      (5)

Near M_sigma, the surface equation has nonzero derivative -(2sigma-1)
with respect to w, so q,r are local coordinates. Its Poisson tensor is
nondegenerate there: {q,r}=2sigma-1. Since both restricted functions in
(5) are constant in r, their differentials annihilate the same nonzero
tangent vector to M_sigma. Their bracket is therefore zero on M_sigma.
Equivalently, the exact ambient bracket formula is

    q^2(F_q G_w-F_w G_q)
    +(2w-1)(F_q G_r-F_r G_q)
    +2qr(F_w G_r-F_r G_w),

and the polynomial representatives above have F_r=G_r=0 on both lines.
This contradicts a nonzero constant bracket. QED.

## Boundary of the conclusion

The theorem uses original B_2 regularity on its q=0 lines. It is false as
a purported inference about Laurent polynomials without that regularity.
It does not assume R from the top-(2,3) normal form is constant. It also
does not assert that a positive-extremum normalization makes the negative
extrema (-2,-3), or that a bottom triangular change preserves top degrees.

A putative positive-top-(2,3) pair must therefore use another negative
extremum stratum. No exact bracket-one pair has been constructed here.

## Check and execution limits

`python check_bottom23.py` gives 57 exact assertions and the committed
`bottom23-results.json`. The symbolic checks derive both decisive rows;
an independent ambient Poisson formula checks restrictions of polynomial
representatives. Finite samples calibrate the formulas, not the unbounded
quantifiers of the written proof. Checks run locally; no repository-wide
gate, Lean proof or independent review is claimed. No historical-priority
claim is made.
