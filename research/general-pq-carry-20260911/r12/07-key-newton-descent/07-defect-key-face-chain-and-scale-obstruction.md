# R12-07: exact defect/key face chain and why the smaller H6 integer is not yet a state

16 September 2026. AUTHOR PROOF; independent review pending.
This note converts the R12-12 approximate-root defect chain into exact rows of
the global key numerator. It also records a decisive scope correction: the
strict integer `g<d_T` of note 06 is auxiliary source arithmetic, not by itself
a legal H6 state transition.

## 1. Why `g<d_T` cannot be declared the next H6 scale

The reviewed R9 boundary theorem states explicitly that the source extractor
polynomial is an auxiliary solution of the source-face equation. The SAME
complete marked pair is transported through valuation transitions, and the
opposite endpoint is never reassigned to an auxiliary source solution.
Therefore note 06, equation `deg S=alpha*g`, does not make S a new Keller pair.

There is also an elementary lattice obstruction. Every unramified toric/marked
valuation transition acts on an endpoint exponent vector by a matrix in
`GL_2(Z)`. Hence for any `(U,V)`

    gcd(U,V)=gcd((U,V) M)                                (1)

for `M in GL_2(Z)`: each new coordinate is an integral combination of U,V,
and the inverse matrix gives the reverse divisibility. Thus no sequence of
ordinary unimodular Newton charts can change `d_T=gcd(U,V)` at all.

A ramified source-root cover can rescale exponent vectors, but quotienting its
deck group is not an innocuous chart change: the H6/U1 contract retains the
unquotiented deck data and the original opposite endpoint. A proof that a
cover quotient is a new complete marked Keller state would therefore be an
additional theorem, not a consequence of note 06.

Conclusion: `(d_T,deg_x K)` is NOT yet a proved descent invariant. The strict
integer `g<d_T` remains useful arithmetic, but the first component cannot be
claimed to drop under the currently legal state transitions.

## 2. Exact defect/key identity

Work in the high-centre fixed radial chart after the legal rechart of note 04:

    x=A_<(t)+L z t^R,        y=C_y t^(-H),
    c=R-H>0.                                           (2)

Suppose its primitive common-power leading pair is

    F=t^(G*m) A0 rho(z)^m+lower,
    Gfun=t^(G*n) B0 rho(z)^n+lower,                    (3)

where `G>0`, `gcd(m,n)=1`, `1<m<n`, and `rho!=0`. (The name `Gfun` is used to
avoid confusing the second Keller component with the integer G.) Put

    Def=Gfun^m-Lambda F^n,
    Lambda=B0^m/A0^n.                                 (4)

The complete top row cancels. Let a nonzero defect row at total drop r be

    Def=t^(G*m*n-r) delta(z)+lower.                    (5)

Define the angular key numerator

    N_z=m F (Gfun)_z-n Gfun F_z.                       (6)

Then the following identity is exact before taking rows:

    Gfun^(m-1) N_z = F (Def)_z - n Def F_z.            (7)

Indeed differentiating (4) and expanding the right side leaves precisely the
left side. No source equation is used in (7).

### Theorem 2.1 (row transfer)

If (5) is the highest still-unaccounted defect row, its contribution to N_z is
at spectral degree

    G(m+n)-r                                             (8)

and has angular coefficient, up to a nonzero scalar,

    rho^((m-1)(1-n)) *
       [ rho^m delta' - n*m*rho^(m-1)rho' delta ]

    = rho^((m-1)(1-n)+m-1)
       [rho delta'-mn rho' delta].                     (9)

Equivalently, after cancelling the displayed common powers using the actual
polynomial delta, (9) is a polynomial because the left side of (7) is.

The original-x key numerator is

    N_x=mP Q_x-nQ P_x=N_z/(L t^R).                     (10)

Hence the corresponding row of N_x has spectral exponent

    G(m+n)-r-R.                                         (11)

This is a row of the same ORIGINAL polynomial numerator, merely seen in the
high-centre weight.

## 3. Source-free defect rows give strictly descending key-face degrees

For a source-free defect drop `r<epsilon`, R12-12 Theorem 1 gives

    d_def*phi'*delta-p*phi*delta'=0,
    d_def=Gmn-r,  p=Gm,  phi=A0 rho^m.                 (12)

Taking degrees in (12) gives

    deg delta=(mn-r/G) E,       E=deg rho,             (13)

where the right side is automatically an integer whenever such a polynomial
row exists. Substitution in (9), or direct degree comparison in (7), gives

    deg_z N_r=(m+n-r/G)E-1.                            (14)

Thus increasing the positive defect drop r strictly decreases the angular
degree of the corresponding key-numerator face. Formula (14) remains valid
when `r/G` is not itself integral; polynomial existence guarantees the total
right side is integral. If the multiplicity gcd of rho is one, the local
root law forces `G|r`, and (14) becomes the literal integer sequence

    (m+n-s)E-1,       s=r/G.                            (15)

This is a genuine finite face descent inside the defect expansion. It is not
a target automorphism: the defect `Def` in (4) is not a target coordinate when
m,n>1.

## 4. The first sourced defect row lands exactly on the y-level

The source excess is

    epsilon=G(m+n)-c.                                  (16)

At the first source layer `r=epsilon`, R12-12 gives

    delta=rho^(mn-m-n) Y,                              (17)

where

    c rho'Y-G rho Y'=C1 rho,       C1!=0.              (18)

Equations (8), (11), and (16) now give

    deg_t N_z=c,
    deg_t N_x=-H.                                      (19)

So the approximate-root defect reaches the global key numerator at exactly
the original coordinate-y radial level. The source-free defect rows `r<epsilon`
are precisely the rows that appear ABOVE the y-level after changing to the
high-centre weight.

The angular coefficient at the sourced row simplifies completely. Using
(17) in (9), all powers of rho cancel except one denominator, and

    [N_z]_(t^c) = unit *
       (rho Y'-(m+n)rho'Y)/rho.                         (20)

Equation (18) makes the same polynomial

    unit * [ -(epsilon/G)(rho'/rho)Y - C1/G ].          (21)

Its degree is

    deg Y-1.                                            (22)

There is no leading cancellation in (21), because `epsilon>0` and
`rho'/rho * Y` has leading degree `deg Y-1`.

## 5. Specialization to the actual inherited H6 face

For the first high-centre face inherited from H6, note 05 identifies

    E=deg rho=U,
    G=B W,
    c=B(rho0-h0),                                      (23)

and identifies Y, up to a nonzero scalar, with the unique H6 source extractor
S. Note 06 proves

    deg Y=deg S=alpha*g0,
    0<g0<d_T,                                          (24)

where `g0=(rho0-h0)/(W/d_T)` and `U=alpha*d_T`.

Therefore the first sourced key face has the exact angular degree

    alpha*g0-1 < U-1.                                  (25)

This is a real strict degree drop in the **key face chain**, not a fictitious
new source scale. In contrast, every preceding source-free defect row has the
explicit degree (14), decreasing as its defect drop increases.

## 6. What this does and does not finish

The high-centre sector now carries a canonical finite complexity sequence:

    defect drop r increases,
    key-face angular degree decreases by (14),
    and at the first sourced row it reaches alpha*g0-1 by (25).             (26)

This sequence is forced by the complete constant source and the literal H6
extractor. It cannot cycle inside one fixed high-centre weight.

However, the transition from one defect polynomial to the next is an
approximate-root cancellation, not in general an invertible target
transformation. When the reduced target exponents are both greater than one,
`Def=Q^m-Lambda P^n` is not a coordinate and its Jacobians carry the explicit
multipliers recorded in R12-12. Therefore (26) is not yet the requested
universal A-DESC state map.

The remaining exact obligation is now:

> show that every source-free defect face in (26) is either removable by an
> actual marked Keller automorphism, or cannot satisfy the transported
> opposite-end/polynomial-descent equations; and at the sourced face show that
> (20)-(25) enters an already excluded/base state without quotienting the deck
> cover.

This is strictly narrower than the original A-DESC question. No H9/H10/JC2
promotion is claimed here.
