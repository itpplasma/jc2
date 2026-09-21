# Bridge B: the actual peripheral image and the distinguished cable lift

22 September 2026. Astra author packet. **AUTHOR-PROOF; fresh independent
reconstruction required.** This is a reduction of Bridge B, not an exclusion
or a counterexample to it. Initial input revision
`afd6f2146d985ba9c6fb4920e09d6a4e1cd5cb1b`; the selected dependencies were
unchanged at `30808f8615ca57143d7bc2371072a64bf546c833`.

## 0. Contract and new implication

Keep the original rings and maps

    R=C[P,Q] inside S=C[x,y], A=integral closure of R in Frac(S),
    X=Spec S -> Y=Spec A -> Spec R, degree mu>1.

Assume the **literal** smooth one-prime, residue-one marked-cap contract
consumed by `C_20260922_SI_CHART_TRACE_IDENTITY`: `Y` is smooth,
`Y\X=M=A1`, the normal index is `e`, and the common compactification,
normal disk bundle, source sphere and trace are the actual ones. Thus the
finite boundary map and the two different fillings are

    Z=S3_n(K_cap) -> S3_target, branched over J,
    N=Z minus int(tube of the missing end)=E(K_cap),
    N(lambda)=S3_source, N(m_M)=Z,
    m_M=ell_K+n lambda.                                      (0.1)

Here `lambda` is the positive meridian of `K_cap`, `ell_K` is its preferred
longitude, and `m_M` is the positive complex normal meridian of the omitted
prime. They are different curves. All retained end tubes are restored in
`N`; they will be drilled again when taking the full covering exterior.
The missing peripheral orbit has `e` sheets. The other `d=mu-e` sheets
are fixed by the target meridian, but need not be separate longitude orbits.

The target divisor is complete and irreducible, with birational polynomial
normalization of degrees `n1=mr<n2=ms`, `gcd(r,s)=1`, `m>=2`. In Sections
2--6 assume its last characteristic exponent `beta<n2` gives exactly two
pairs: `gcd(m,beta)=1`. Write

    a=ms(r-1)+beta, J=C_(m,a)(T(r,s)), a>0,
    c_inf=m(r-1)(s-1)+(m-1)(a-1),
    B=ma-c_inf=a-mrs+m(r+s)-1.                            (0.2)

The cabling convention is longitudinal winding `m`, meridional winding
`a` in the companion's zero framing. Target cable recognition is the
stated two-pair input from `SI-stein-trace/02-result.md` Section 1; this
packet does not promote that section's general Puiseux/cabling import.
Section 1 below does not require cable recognition or positive `a`.

**New conclusion.** The cap image and the distinguished cable lift satisfy

    pi_*(lambda)=-ell_1-c_inf m_1,
    N_*=e/gcd(e,B), A_*=B/gcd(e,B),
    h_*=A_* m_M-N_* lambda.                               (0.3)

`(m_1,ell_1)` is the positive meridian/preferred-longitude pair of `J`.
`N_*` is the degree of a lifted regular cable fibre, not the projection
puncture count. `A_*` is signed. If `B=0`, the cap is a **fibre filling**,
and (0.3) means `N_*=1, h_*=-lambda`. This case must be treated separately.

Further conclusions retain the complementary pieces: the distinguished
cable lift contains at most `(m-1)e` retained sheets, and the actual source
sphere forces the complete two-piece covering decomposition to have the
star structure in Section 4. The framing itself is still coupled to the
actual retained cores by

    c_inf n+e = sum_i lk(K_cap,R_i).                     (0.4)

These statements supply new restrictions on the actual action. They do
not determine `n+e` or contradict its reviewed transverse upper bound.

## 1. Push the actual cap meridian to the target torus

Use the marked infinity corner, with `u` reciprocal to the normalization
parameter on `M`, `w` normal to `M`, and `Mbar^2=-b`:

    Q=u^(-n2), P=u^(-n1)(A0(u)+u^k w^e),
    k=eb+n1+n2-1,
    h0=(positive w-circle)=m_M, d0=(positive u-circle),
    lambda=d0-b h0.                                      (1.1)

Only the local corner, adjunction and marked disk bundle are used here.
No coprime end fibration is used. For clarity the adjunction identity is
rank-free: the coefficient of the infinity neighbor in
`div(dP wedge dQ)` is `k-n1-n2-1`, its coefficient on `Mbar` is `e-1`,
and pairing with `Mbar` gives

    -(e-1)b+k-n1-n2-1=-2+b.

Define the target tube by

    (u,eta) -> (u^(-n1)(A0(u)+eta),u^(-n2)).

At a sufficiently small fixed `|u|`, all normalization branches are
distinct. Choose the `eta` radius below their actual minimum separation.
This makes an embedded tube even when the leading coprime separation
argument is unavailable. The radius may depend on `|u|`; we do not
replace `A0` by its leading term or assert an isotopy doing so.

Let `h_eta` be one **negative** `u` turn with `eta` fixed and let `m_1`
be the positive `eta` circle. The literal map `eta=u^k w^e` gives

    pi_*(h0)=e m_1, pi_*(d0)=-h_eta+k m_1,
    pi_*(lambda)=-h_eta+(n1+n2-1)m_1.                   (1.2)

To compare `h_eta` with the preferred longitude, put `t=1/u` and view the
target end as the `n2`-strand braid

    Q=t^n2, P=X(t)=t^n1 A0(1/t).

Let `w_Q` be its exponent sum. Its constant-`eta` parallel is
`X(t)+eta t^n1`. The diagonal strand differences contribute `n1` to
linking; the off-diagonal differences contribute `w_Q`. The latter claim
is literal at the chosen radius: homotope `eta` to zero only for those
off-diagonal differences, within their separation bound. No limit with
a fixed nonzero `eta` and radius tending to infinity is taken. Hence

    h_eta=ell_1+(w_Q+n1)m_1.

Combining with (1.2) proves the general marked identity

    pi_*(lambda)=-ell_1-c_inf m_1,
    c_inf=w_Q-n2+1=sl(beta_target)+1.                  (1.3)

This `beta_target` is not the source normal-disk braid `beta_M`.
The signs agree with the reviewed coprime convention: when the target is
`T(r,s)`, `h_eta=ell_1+rs m_1` and `c_inf=(r-1)(s-1)`.

## 2. Evaluate the two-pair coefficient and retain the splice matrix

Use `P=z^n1` and expand `Q` in `z`. Before the first exponent not divisible
by `m`, every nonzero exponent is divisible by `m`; that first exponent is
`beta`. For the `n1` roots of `P`, exactly `n1-m` nontrivial root ratios
separate at exponent `n2`, and the remaining `m-1` separate at `beta`.
The writhe is therefore

    w_P=(n1-m)n2+(m-1)beta.

Changing to `t=Q^(1/n2)`, formal inversion gives first non-`m` exponent
`beta'=beta+n1-n2` in `P(t)`, with nonzero coefficient `-n1/n2` times the
old coefficient. Terms above it are divisible by `m`: solve the expansion
modulo that first non-`m` term in the subring of Laurent series with
exponents divisible by `m`. The inverse correction then has exactly the
displayed first order. Since `gcd(m,beta')=1`, all remaining root ratios
separate at that exponent. Thus

    w_Q=(n2-m)n1+(m-1)(beta+n1-n2),
    w_Q-n2+1=w_P-n1+1=c_inf                         (2.1)

with `c_inf` as in (0.2). This is a braid computation; genus is unnecessary
for its use. The usual genus formula for the positive cable gives the
consistent identity `c_inf=2g(J)`.

Write `C` for the target cable space and `E0=E(T(r,s))` for the companion
exterior, glued along their **actual** common torus `T0`. On it use the
positive meridian and preferred longitude `(m_0,ell_0)`. The peripheral
data, including both fibres, are

    in H1(C): m_0=m m_1, ell_1=m ell_0;
    h_C|T1=ma m_1+ell_1,
    h_C|T0=a m_0+m ell_0,
    h_0|T0=rs m_0+ell_0.                              (2.2)

One obtains the first relation from a meridional disk of the companion
solid torus punctured by its `m` intersections with the cable. The second
follows from a zero-framed parallel longitude, or from the two-component
pattern link with axis linking number `m`. The regular fibre on `T0` is
the parallel of the `(m,a)` cable; the first two relations give its slope
on `T1`. The companion fibre is the usual torus-knot parallel. In
particular the two fibres at the splice are not identified:

    det[[rs,a],[1,m]]=mrs-a=ms-beta>0.                (2.3)

The existence of the annulus/one-cone Seifert structure is checked against
[Klaff--Shalen, *The diameter of the set of boundary slopes of a knot*](https://msp.org/agt/2006/6-3/agt-v6-n3-p04-s.pdf),
AGT 6 (2006), Sections 2.1--2.2, printed p.1105. The signs and preferred
longitude conversion in (2.2) are derived above, rather than imported
from a paper using a different cabling convention.

## 3. The missing orbit fixes a cable fibre degree and a signed cap order

Let `rho` be the **same** sheet action throughout. Let `O_*` be the orbit
of `rho(pi1(C))` containing the actual missing meridian `e`-cycle `S_M`.
It determines the connected lifted cable space `C_*`. Write `sigma` for
the restriction of `rho(m_1)` to `S_M`.

Residue degree one makes the entire missing peripheral orbit `S_M` have
size `e`. Its boundary covering lattice is generated by the two actual
images `e m_1` and `-ell_1-c_inf m_1`: their determinant has absolute
value `e`, so no additional lattice generator has been omitted. Therefore

    rho(ell_1)|S_M=sigma^(-c_inf),
    rho(h_C)|S_M=sigma^B.                              (3.1)

The fibre is central in `pi1(C)`, not in the full knot group. A central
permutation on a transitive orbit has all its cycles of the same length:
a power fixing one point fixes its whole orbit. Applying this only to
`O_*`, its cycle length is

    g_*=gcd(e,B)>0, N_*=e/g_*, A_*=B/g_*.              (3.2)

For `B=0` the convention is `gcd(e,0)=e`. A primitive lifted regular
fibre `h_*` maps to `N_* h_C`. In the literal basis `(m_M,lambda)`,

    N_* h_C=(N_* B/e)(e m_1)-N_*pi_*(lambda),
    h_*=A_* m_M-N_*lambda.                            (3.3)

Both coefficients are integral and coprime. Thus the missing cap has
distance `|A_*|` from the lifted fibre. If `|A_*|=1` it is a regular
Seifert filling; if `|A_*|>=2` it introduces a cone of that order; if
`B=0`, it kills the fibre and the non-fibre filling argument stops here.
The signed expression (3.3) is retained even when `B<0`.

Any retained boundary component in `C_*` has normal index one. On its
peripheral orbit `h_C` acts as `ell_1`, and the longitude acts transitively.
Its residue degree is therefore exactly `N_*`. Write `k_*` for the
number of those retained boundary tori and `d_*=k_*N_*` for their sheets.
Then the cable-cover degree and base-orbifold degree are

    D_*=e+d_*=N_*(g_*+k_*), D_base=g_*+k_*.

After restoring the `k_*` retained tubes, their meridians meet the
lifted fibre once, so they are regular fillings. Suppose the remaining
base has genus `g_b`, one missing boundary, `t>=1` outer boundaries, and
genuine cone orders `alpha_1,...,alpha_v`. Covering Euler characteristic
for the annulus with one cone of order `m`, followed by those regular
fillings, gives

    1-2g_b-t-sum_j(1-1/alpha_j)
      =(g_*+k_*)/m-g_*.

Consequently

    d_*=(m-1)e+mN_*[1-2g_b-t-sum_j(1-1/alpha_j)]
       <=(m-1)e.                                     (3.4)

This is a bound on the distinguished cable orbit, **not** on all retained
sheets or on `mu`. No centrality assertion outside that orbit was used.

## 4. The actual sphere forces a star, with the companion pieces retained

Take the full inverse image of `T0` in the actual boundary cover and keep
every component and both boundary covering maps. Fill the retained tubes
and the missing cap by their actual slopes, obtaining `S3_source`. The
inverse images of `T0` are still disjoint embedded tori in that sphere.
Cut along them. The connected pieces are the filled cable lifts and the
companion-exterior lifts; they have a bipartite incidence graph.

A cable lift other than `C_*` contains only retained sheets. Its finite
cover extends unbranched over the cable tube: every meridian cycle there
has length one. It is thus a connected finite cover of the companion
solid torus, hence a solid torus with exactly one outer boundary. In the
incidence graph every such cable vertex is a leaf. Its filling meridian
maps to `m_0`, with normal degree one; its longitudinal degree is the
degree of that connected solid-torus cover. It is not a guessed slope.

The whole incidence graph is a tree. For example, kill all vertex groups
in the graph-of-spaces van Kampen presentation. This gives a surjection
from `pi1(S3)` onto the graph's free fundamental group, forcing its first
Betti number to vanish. This works even when one of these tori is
compressible. The pieces and the graph are connected because their union
is the actual source sphere.

There is only one cable vertex that is not already a leaf solid torus,
namely the one containing the missing cap. Every companion vertex must
have exactly one edge to that vertex: two edges make a cycle, and none
leaves it connected only to leaves, disjoint from the rest of the graph.
It follows that there are exactly `t` companion-cover components. For
each one, restore its adjoining purely retained solid-torus leaves and
call the result `Q_j`. Then

    S3_source=C_*(retained fillings,lambda)
                 union_(T_1,...,T_t) (Q_1 disjoint ... disjoint Q_t).
                                                               (4.1)

Every `Q_j` has one boundary torus and retains its actual cover of the
companion exterior before these restorations. Its adjoining leaves are
meridional fillings, regular for that lifted Seifert structure. Thus
`Q_j` is still Seifert. Its fibre degree, cone residues and the full map
on `T_j` must be retained. Equation (4.1) neither collapses those maps to
their degrees nor identifies the two adjacent fibre slopes.

This is an actual-source reduction. It does not assert that an arbitrary
graph-manifold cover with the same cycle counts admits the filling (4.1).
In particular a global claim `mu<=me` would still require eliminating
the retained solid-torus leaves not counted in `d_*`.

## 5. What the fibre-filling case really implies

Suppose `B=0`. By (3.2)--(3.3), `N_*=1`, `g_*=e`, and `lambda=-h_*`.
After its retained fillings the distinguished piece has an orientable
Seifert base of genus `g_b`, `t+1` boundaries, and cones `alpha_j`.
Choose a section after removing the cone disks; the boundary variables
are `d_M,d_1,...,d_t` and the fibre is `h_*`.

Filling by `lambda` sets `h_*=1`. The base product relation eliminates
`d_M`. Each cone relation becomes `q_j^alpha_j=1`, while the `2g_b`
handle generators and the `t` outer boundary generators are free. Gluing
the `Q_j` in (4.1) kills the image of `h_*` on each of their boundaries
and identifies its other boundary generator with `d_j`. Consequently
van Kampen gives

    pi1(S3_source)
      = F_(2g_b) * (*_j Z/alpha_j)
                   * (*_(i=1)^t pi1(Q_i(fibre from C_*))).       (5.1)

Here the last filling uses the primitive curve `h_*` on that actual edge
torus. Its image downstairs is `h_C=a m_0+m ell_0`, with degree one;
it is not the companion's regular fibre. Twists of the chosen section
change the other boundary generator but disappear after `h_*` is killed.
Thus the formula is independent of that auxiliary choice.

The trivial source group forces

    g_b=0, no genuine cones in C_*,
    pi1(Q_i(fibre from C_*))=1 for every i,
    D_*=m(e-t+1), d_*=(m-1)e-m(t-1).                  (5.2)

The last line follows from (3.4), and requires `d_*>=0`. In particular
`1<=t<=1+floor((m-1)e/m)`. This is a finite-shape restriction at fixed `e`,
not a source-degree bound. The companion fillings in (5.2) remain coupled
through the original sheet action and their actual boundary maps. No
whole-Seifert retained-deck argument is applicable to an individual `Q_i`
without an additional source premise.

## 6. Where the integer framing still enters

In `S3_source`, let `R_i` be the cores of all restored retained end tori,
oriented by their maps to the positive target end. Their number is the
number of retained longitude orbits, not `d`. Drill them out again. The
result is exactly the full covering exterior

    E(K_cap union R_1 union ... union R_b) -> E(J).

Positive retained meridians `r_i` map to `m_1`, because their normal
indices are one. In its first homology the preferred source longitude is

    [ell_K]=sum_i lk(K_cap,R_i)[r_i].

Apply the map to `m_M=ell_K+n lambda` and use (1.3). Since `m_M` maps to
`e m_1`, whereas the target preferred longitude is zero in `H1(E(J))`,
one obtains the exact equation

    e=-c_inf n+sum_i lk(K_cap,R_i).                    (6.1)

This verifies (0.4) in the same frame as the cap and covering. It is not
a count of how many meridian-fixed sheets were selected. In particular,
if `c_inf!=0` then

    n+e = (sum_i lk(K_cap,R_i)+(c_inf-1)e)/c_inf.       (6.2)

Equivalently (3.3) gives the cable-fibre slope on the source knot torus:

    h_*=A_*ell_K+(A_*n-N_*)lambda.                    (6.3)

Thus the meridional coefficient of this **particular** fibre, determined
by gluing the companion pieces, is another way to compute `n` when
`A_*!=0`. At `A_*=0`, equation (6.3) loses all dependence on `n`; this is
why (5.1), not a division by `B`, is the appropriate next calculation.

Finite retained curves meeting `M` inside the normal disk bundle are not
additional end tori of this covering. On a full source round sphere their
other ends can lie inside the cap solid torus. Replacing the link in
(6.1) by the entire infinity link of the retained polynomial zero set
without adding those components would change the linking sum. This is a
specific wrong-carrier shortcut to avoid.

## 7. Controls and precise coverage

For the three target ends already named in the SI packet the values are:

| target end | `(m,r,s,beta,a)` | `c_inf` | `B` |
|---|---|---:|---:|
| deepest `(4,6)` example | `(2,2,3,-3,3)` | 6 | 0 |
| degree-ten real member | `(2,2,5,-1,9)` | 16 | 2 |
| generic `(4,6)` end | `(2,2,3,5,11)` | 14 | 8 |

The first row is the actual polynomial target curve
`p=t^4+t, q=t^6+(3/2)t^3`. Its two characteristic exponents are `[6,-3]`,
and its target link is `C_(2,3)(T(2,3))`. Hence `B=0` is not an invented
Puiseux list. **This row does not provide any Keller source, missing
prime, marked cap, or covering action.** It shows only that target cable
geometry does not guarantee a non-fibre cap slope under the hypothetical
source contract. It does not refute Bridge B or imply that this target
survives the repository's separate exclusions.

In the coprime limit, using the whole torus-knot fibre instead of a cable
fibre, `B=rs-(r-1)(s-1)=r+s-1`. The reviewed retained-deck conclusion
`N_*=1` then makes (3.3) exactly the earlier slope relation
`lambda=((r+s-1)/e)m_M-h_*`. This is a sign/normalization control only;
the global centrality premise has not been exported to the cable case.

Section 1 applies to any one-ended target under the literal corner/cap
contract. Sections 2--5 cover the stated two-pair cable case. The
peripheral part of Section 3 also works for the terminal cable of an
iterated cable once its actual `c_inf` and terminal cabling pair are
supplied. The two-piece star description does not thereby become a
description of every deeper graph manifold.

## 8. First missing implication and handoff

The new relation determines the target peripheral lattice and the
distinguished cable block. The missing input is now concrete:

    the original companion-cover restrictions and labelled edge maps
       -> the coefficient A_*n-N_* in (6.3),
    or the equivalent actual retained-core linking sum in (6.1).

For `B=0`, use the simultaneous companion fillings in (5.2) instead.
Each filling must use the degree-one lift of `a m_0+m ell_0` carried by
the same cable block. Computing their separate unmarked Seifert types
would omit the required compatibility.

After that computation, the reviewed consumer is
`n+e=sl(beta_M)<=2 tau(K_cap)-1`. No inequality on the right-hand side
of (6.2) has been established here. Merely assigning linking integers,
finding a numerical Seifert passport, or choosing independent peripheral
bases would not supply the missing implication.

The companion check script tests exact root-character/writhe arithmetic,
cycle orders and the boundary-lattice identities, including the fibre
case and sign mutations. It is not a verifier for the source-to-cap
entrance, cable recognition, actual covering action, (4.1), or the
topological proof. Fresh Luna reconstruction is required. No Lean run,
full repository gate, independent review, novelty result, coverage
promotion or unrestricted JC2 conclusion is claimed.
