# The R4 four-double passport: disjoint missing curves and infinity

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Exact base and patch digest: freeze.json. This proof changes no authority file.

## Claim and carrier

The exact original-plane R4 `mu=11,f=2,r=4` carrier cannot have the
four-double passport `(a,b,s,n)=(4,0,0,4)`. This statement does not
address larger r, larger mu, other R4 carriers, or unrestricted JC2.

Retain the SAME polynomial mate (u,v), full normalizer Y and smooth
proper surface `rho:Z->A1_u x P1_v`, with the three exhaustive polar
sections of positive pole orders m_i summing to 11. The complete disjoint
missing primes are E~=A1_w and E'~=A1_z. Their actual residue maps are

    u|E=w^4, v|E=w^6;       u|E'=U(z), deg U=4.

The reviewed node allocation gives one E node over 0, with mate branch
orders (2,6) and E-intersection orders (1,3), and three E' nodes at the
three simple critical points of U, with mate branch orders (1,1).
Here all four nodes lie on different fibres, so all three critical
values of U are distinct and nonzero. Its fibre over zero is reduced.

Use the same three-marked stabilization

    tau:Z -> T=A1_u x P1_t.

The relative line bundle omega_(Z/A1)(sum polar sections) has degree
zero on the one-mark terminal of each double and degree one on its
two-mark component. The same fibre cohomology construction as in the
reviewed two-chain proof gives tau, an isomorphism on the complete
generic fibre, contracting precisely these four terminals. The four
terminals are disjoint (-1)-curves and their images are four distinct
points, since their u-values differ. For each marked label i,

    tau^*(label i) = P_i + sum of terminals carrying i,       (1)

all terminal coefficients one. This follows by intersection with a
terminal C: C^2=-1, P_i.C=1, and pullback divisors have degree zero on C.
No new source, arbitrary cover, or replacement rational mate is used.

## 1. Exhaustive scalar census from the same mate

On a terminal carrying pole m let k=E.C and n=E'.C. The mate on its
P1 normalization is a polynomial of degree m. Its node-adjusted
Riemann--Hurwitz equation is

    m=2k+n.                                                 (2)

At an E' node, n includes one intersection with E', whose mate branch
is unramified; the remaining n-1 intersections contribute ramification
one, and each E intersection contributes two. Thus n is 1,2 or 3,
and k=(m-n)/2 is a nonnegative integer. At the E node, k is 1 or 3,
and n=m-2k lies in [0,4]. The other, two-pole component must have mate
degree at least 6 if k=1, or at least 2 if k=3. Impose this extra bound
`11-m >= 6` or `11-m >= 2` respectively.

Let K_i,N_i sum k,n over terminals carrying i. Formula (1) makes them
the finite labelled fibre degrees of h=t|E and q=t|E'. Both maps are
nonconstant: tau on the complete generic fibre preserves each actual
degree-four residue field. Each map extends to a rational map on P1.
Among its three finite label counts, the positive maximum is attained
at least twice: all complete fibres have its degree, and the unique
domain infinity point can decrease at most one count. The maximums
are respectively d=deg h and e=deg q. A deficit d-K_i>0 specifies
h(infinity)=label i with that local order; if there is no deficit its
infinity value is unmarked. The same holds for q and N.

Enumerate every positive m_1<=m_2<=m_3 with sum 11; every cusp-terminal
label and k in {1,3}; and every choice of the three ordinary terminals
with n in {1,2,3}, satisfying (2) and both maximum-count conditions.
The finite bounds are geometric, not a degree-search cutoff. There
are fourteen rows modulo permutation of the three ordinary double
fibres, or the following eight rows modulo equal-pole label swaps.
Write a terminal as `label:(k,n)`; a,b distinguish equal pole orders.

| Row | Poles | E-node terminal | Three E'-node terminals |
|---|---|---|---|
| A | 1,5a,5b | 5a:(1,3) | 1:(0,1), 1:(0,1), 5b:(1,3) |
| B | 1,5a,5b | 5a:(1,3) | 5a:(2,1), 5b:(2,1), 5b:(1,3) |
| C | 1,5a,5b | 5a:(1,3) | 5a:(1,3), 5b:(1,3), 5b:(1,3) |
| D | 2,3,6 | 2:(1,0) | 3:(1,1), 3:(1,1), 6:(2,2) |
| E | 2,3,6 | 3:(1,1) | 2:(0,2), 3:(1,1), 6:(2,2) |
| F | 3a,3b,5 | 3a:(1,1) | 3a:(1,1), 3b:(1,1), 3b:(1,1) |
| G | 3a,3b,5 | 3a:(1,1) | 3a:(0,3), 3b:(1,1), 3b:(0,3) |
| H | 3,4a,4b | 4a:(1,2) | 4a:(1,2), 4b:(1,2), 4b:(1,2) |

check.py enumerates every labelled choice and verifies this table. All
survivors have k=1 at the E node; that is a result, not an assumption.

## 2. A global intersection identity for the two actual curves

Let H,H' be the images of E,E' in T and close them in P1_u x P1_t.
These are distinct irreducible curves. Tau's generic-fibre isomorphism
preserves their residue fields, so each parametrization is birational,
not a quotient map. Consequently their bidegrees are (d,4),(e,4),
where the first entry is degree in u of a defining equation: projection
to u has degree four, and projection to t has degrees d,e. Their total
intersection number in this smooth projective product is 4(d+e).

On T every intersection lies at one of the four contraction centres:
off them tau is an isomorphism, and the original E,E' are disjoint.
At a centre with exceptional terminal C, the intersection is EXACTLY

    (H.H')_centre = (E.C)(E'.C)=kn.                         (3)

Indeed tau^*H=E+kC and tau^*H'=E'+nC locally, with coefficients obtained
by intersecting with C^2=-1. The local blowdown intersection formula
(or projection formula applied to E') gives E.E'+kn. The strict
transforms E,E' are disjoint, so the first term is zero, including at
every point of C. There is one exceptional curve per centre and no
unaccounted infinitely near intersection. Thus (3) includes tangent
and multiple-branch image contacts; it is not an assumption that their
tangent cones are transverse.

Each normalization P1 has exactly ONE point over u=infinity because
u=w^4 and U is a polynomial of degree four. Hence the entire remaining
intersection is between those two branches, and

    I_infinity = 4(d+e) - sum_terminals kn.                 (4)

There are no other points or branches over u=infinity to add.

If their limiting t-values differ, I_infinity=0. If they agree at a
marked value, let delta,epsilon be the positive orders of t-label
(or 1/t) on the two branches. Both branches have order four in 1/u.
When delta!=epsilon, their local intersection is

    I_infinity=4 min(delta,epsilon).                       (5)

For clarity, a Weierstrass equation of the first branch has four Puiseux
roots in the t-direction, each of valuation delta/4 in x=1/u. Along
the other branch x has order four and the t-coordinate order epsilon.
Each difference has order min(delta,epsilon), with no cancellation
because the orders differ. Their product gives (5). This works even
when either branch is singular or its initial exponents have a gcd.

The exact counts from section 1 give:

| Row | d,e | sum kn | Required I_infinity | Infinity orders | Consequence |
|---|---|---|---|---|---|
| A | 1,3 | 6 | 10 | 1,1, same label | section 3 |
| B | 3,4 | 10 | 18 | 3,4, same label | actual 12 |
| C | 2,6 | 12 | 20 | 2,6, same label | actual 8 |
| D | 2,2 | 6 | 10 | 1,2, same label | actual 4 |
| E | 2,2 | 6 | 10 | first marked, second unmarked | actual 0 |
| F | 2,2 | 4 | 12 | 2,2, same label | section 4 |
| G | 1,4 | 2 | 18 | 1,4, same label | actual 4 |
| H | 2,4 | 8 | 16 | 2,4, same label | actual 8 |

Rows B,C,D,E,G,H are therefore impossible.

## 3. Row A: the two leading coefficients at infinity disagree

Take labels 5a,5b,1 as t=0,1,infinity. H has h linear, h(0)=0,
and its t=1 point lies above the critical value c3 of the last ordinary
double. Thus H has equation u=c3 t^4.

For H', let z1,z2,z3 be U's critical parameters in the three ordinary
doubles. The poles of q are z1,z2 and domain infinity, all simple.
Its zeros are three of the four ordinary U=0 points; denote the omitted
one by a. Its ones are the three distinct points over c3, including
z3 once. Make U monic by a common nonzero scaling of u and translate
a to zero. For one constant kappa,

    q = kappa [U/z]/[(z-z1)(z-z2)],
    q-1 = kappa [(U-c3)/(z-z3)]/[(z-z1)(z-z2)].

The leading constants agree because q has a simple pole at infinity.
Subtract and use U'=4(z-z1)(z-z2)(z-z3). This gives

    kappa[-z3 U+c3 z] = z U'/4.

Leading coefficients force -kappa z3=1. Hence zU'-4U is linear, so
U=z^4+Bz. At its critical parameter z3, B=-4z3^3 and c3=-3z3^4.
Rescale z by z3 and u by z3^4. The same two curves now have

    H: u=-3t^4,
    H': U=z^4-4z, q=(4-z^3)/(z^2+z+1).

At infinity q~-z and U~z^4. Thus U/q^4 tends to 1, whereas H requires
u/t^4=-3. In local coordinates x=1/u,y=1/t, the smooth branch H is
x=-y^4/3. Substitution of H' gives a nonzero leading term of order four,
so I_infinity=4. Equation (4) requires 10. Row A is impossible.

## 4. Row F: degree-four finite intersection forces incompatible jets

Take labels 3a,3b,5 as t=0,1,infinity. Both h,q are polynomials of
degree two. Normalize the two critical parameters of U with q=1 to
1,-1, and call the other critical parameter lambda. The other q=0
point a satisfies U(a)=0. Equality of the sums of the two quadratic
fibres gives a=-lambda. Thus, after making U monic,

    q=(z^2-lambda^2)/(1-lambda^2),
    U=z^4-(4lambda/3)z^3-2z^2+4lambda z
                         +6lambda^2-(7/3)lambda^4.

Here lambda!=0,+1,-1; in particular a cannot coincide with the critical
parameter lambda because the critical value is nonzero. Write

    h=A w(w-r), A!=0, r!=0,
    r^4=U(lambda)=(8/3)lambda^2(3-lambda^2).

The reduced equation of H is, putting T=t/A,

    R(u,t)=u^2-u(r^4+4r^2 T+2T^2)+T^4=0.                  (6)

This follows by eliminating w from u=w^4, T=w^2-rw. Its t-degree is
four, so the preserved degree-four residue field makes it the actual
irreducible defining equation, not a multiple or unrelated component.

The polynomial R(U(z),q(z)) is nonzero because H,H' are distinct.
Its finite zero multiplicities sum to the finite intersection number
4 from (3). Both parametrizations have no finite t-pole here, so no
intersection is lost. Hence this polynomial has degree exactly four.
In particular its coefficients of z^8,z^6,z^5 must vanish.

Put eta=1/[A(1-lambda^2)]. The z^8 coefficient is (1-eta^2)^2, so
eta=epsilon in {1,-1}. Set b=epsilon r^2. Then the same polynomial is

    [U-(z^2-lambda^2)^2]^2-U[b^2+4b(z^2-lambda^2)].

Its z^6 coefficient is 16lambda^2/9-4b, giving b=4lambda^2/9.
The relation b^2=r^4=U(lambda), with lambda!=0, now gives
lambda^2=81/29. After this substitution for b, the z^5 coefficient is
`16lambda(9-5lambda^2)/27`; its vanishing requires lambda^2=9/5.
These conditions are incompatible. Row F is impossible as well.

## Evidence and scope

check.py gives the complete finite census with all positive pole triples
and all labels, the infinity-count table, direct rational-map controls,
and independent symbolic checks of the exact equations and coefficients.
No experimental cutoff or generic-family-only condition closes a case.
The decisive extra datum is disjointness of the two ACTUAL missing
curves on the same Z after retaining every contraction centre and every
infinity branch. The rational generic-mate control lacks this contract.
This proves precisely the four-double exclusion; broader R4 and JC2
remain open pending further work. Fresh independent review is required.
