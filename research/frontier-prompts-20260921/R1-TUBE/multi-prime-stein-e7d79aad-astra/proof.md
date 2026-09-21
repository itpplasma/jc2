# An adjunction obstruction for two actual missing disks

21 September 2026. Astra author packet. **AUTHOR-PROOF, requiring fresh
independent reconstruction.** Base `e7d79aaddf7507e4dc7a875f01980348182a70d0`.
The one-prime source theorem is an inspected predecessor, not an automatic
multi-prime premise. The simultaneous adapter is proved below.

## 0. Quantified source claim

Use the ORIGINAL polynomial Keller pair and its actual finite normalization:

    R=C[P,Q] inside S=C[x,y],  K=Frac(R), L=Frac(S),
    mu=[L:K]>1,  A=integral closure of R in L,
    X=Spec(S) --open immersion--> Y=Spec(A) --finite pi--> Spec(R).

Assume:

1. The COMPLETE reduced nonproper divisor C is irreducible and has a finite
   birational polynomial normalization of coprime degrees `2<=r<s`.
2. The actual Y is smooth. Its omitted reduced divisor is exactly two
   smooth primes `M_1,M_2`, each of normalized residue degree one over C.

C/201--202 supplies the actual open immersion, no isolated omissions, and
the same-source full-boundary interface. C/126 supplies that distinct missing
primes are disjoint at finite points, each normalization is A1, and each
closure has one infinity attachment in a full SNC completion. Thus the
assumed smooth `M_i` are disjoint A1s. No finite-point rank assumption is
made. Write `e_i>=1` for their normal indices and `d=mu-e_1-e_2` for the
generic retained degree. A missing `e_i=1` cycle is NOT counted in d.

**Theorem T2 (author candidate).** These hypotheses are incompatible.

The new producer/consumer chain is

    literal X subset Y
      -> one projective completion and two disjoint normal disk bundles
      -> the actual oriented two-component trace on B4
      -> its full intersection lattice and original complex Chern class
      -> Stein adjunction on specified embedded surfaces.

Every topology statement concerns that same source. Neither arbitrary
Seifert fillings nor numerical cap passports are substituted for Y.

## 1. Trivial regular-fibre action with every missing label retained

The coprime normalization end has the positively marked `(r,s)` torus-knot
exterior E. Its inclusion into `A2-C` is surjective on fundamental groups,
by the actual outer-exterior argument in the reviewed cap packet. This
depends only on the complete curve and its coprime polynomial end, not on
the number of missing primes. Briefly, a generic projection with a monic
curve equation gives van Kampen generators on a fibre of arbitrarily large
base modulus. That fibre lies in the outer region, which retracts to the
link exterior by the radial field tangent to the polynomial end.

Let `z=rho(h_t)` be the action of its positive regular fibre. The fibre is
central in `pi_1(E)`, hence z is central in the actual transitive image.
Let o be its order. Centrality and transitivity imply that every z-orbit
has length o, so `o|mu`.

The actual peripheral tube preserves the retained subset `R_0`, including
its retained/missing distinction among fixed meridian sheets. In particular
z preserves `R_0`, so `o|d`. For every actual branch connector g, its
transported retained subset is `rho(g)R_0`. Since z is central, z preserves
this subset too. It also preserves the fixed set of each local group.
C/31's actual local fibre formula therefore shows that z preserves the
set counted by `n_p=#F^{-1}(p)`, so `o|n_p` for each finite singular point.
This does NOT replace `R_0` by `Fix(rho(m))`: that replacement can fail
when an omitted prime is unramified.

The original-source Euler identity is

    1 = mu*chi(A2-C) + d*chi(C-Sing(C)) + sum_p n_p.

All its right-hand terms are divisible by o, hence o=1. The exterior cover
is connected, and each lifted fibre makes exactly one positive turn.
There are `d+2` actual boundary tori: d retained cycles of length one and
the TWO missing cycles of lengths `e_1,e_2`, even when either length is one.

## 2. One completion, two corners, and a simultaneous literal cap

Normalize `P2_target` in L and resolve its boundary, without modifying its
smooth affine open Y. Further embedded resolutions, still outside Y,
separate the ends of every retained pullback curve and both `M_i` and make
the complete boundary SNC. Denote the resulting smooth projective surface
by V, and put `B_infty=V-Y` and `Mbar_i=closure(M_i)`.

The map `pi_bar:V->P2_target` is a morphism with
`pi_bar^{-1}(A2_target)=Y`. The full divisor

    E_full=B_infty union Mbar_1 union Mbar_2=V-X

is the boundary of the ORIGINAL plane. The reviewed tree argument makes
`B_infty` connected and gives exactly one transverse attachment of each
`Mbar_i=P1`. The two closures are disjoint, and their attachment points
are distinct smooth points of `B_infty`: finite intersections are excluded
by C/126, and all infinity incidences have been separated by the stated
boundary-only resolution. An edge between the two closures after SNC
resolution would also form a cycle with the connected infinity subtree.

Set `Mbar_i^2=-b_i`; no sign is assumed for b_i. Near each of the two
disjoint corners choose coordinates `(u_i,w_i)` such that

    B_infty={u_i=0},  Mbar_i={w_i=0},  Q=u_i^(-s).

Residue degree one lets `u_i` be the SAME normalized end parameter on C.
Thus both restrictions of P use the same function A0:

    P(u_i,0)=u_i^(-r) A0(u_i),     A0(0)!=0.

On Y the pulled-back target volume has divisor

    div(pi^*(dP_target wedge dQ_target))
                         = (e_1-1)M_1+(e_2-1)M_2.       (2.1)

Indeed it is nowhere zero on X by the Keller identity, and a nonzero
holomorphic section on a smooth surface has a pure divisorial zero set.
At corner i its rational expression is

    u_i^(A_i^vol) w_i^(e_i-1) U_i du_i wedge dw_i,

where U_i is a unit. Adjunction on `Mbar_i`, which meets no other Mbar,
gives

    -(e_i-1)b_i+A_i^vol=b_i-2,
    A_i^vol=e_i b_i-2.

Integrating in w_i and absorbing an `e_i`-th root of a unit in that
coordinate gives the exact corner equations

    P=u_i^(-r)(A0(u_i)+u_i^(k_i) w_i^(e_i)),
    k_i=e_i b_i+r+s-1.                                  (2.2)

These unit changes have logarithms on the corner polydisks and introduce
no winding. Projective regularity forces `k_i+s-r>=0`. Therefore both
full product corners, not just their zero sections, lie in a cone where
the chosen homogeneous target exhaustion equals `|Q|^2`.

Here is the simultaneous marked construction. On one target sphere use

    T_t(u,eta)=(u^(-r)(A_t(u)+eta),u^(-s)),
    A_t(u)=(1-t)A0(u)+t A0(0).

For fixed Q the s possible root disks are disjoint by coprimality. The
compactly supported velocity

    dP/dt=beta(|eta|) u^(-r)(A0(0)-A0(u)),   dQ/dt=0

defines ONE target isotopy with the exact identity
`Phi_t(T_0(u,eta))=T_t(u,eta)` on the inner tube. It fixes both Q and the
labelled eta. It is the same isotopy for both inverse-image corners;
there are no independent branchwise target twists.

For the source collar let `H=log(f composed with pi_bar)`. In every SNC
chart of `B_infty`, H has positive logarithmic pole coefficients with a
smooth remainder. Choose one plumbing exhaustion H0 with the same
coefficients and with

    H0=H=-2s log|u_i|

on BOTH full disjoint corners. The prescribed product norms can be chosen
on these disjoint patches and extended over the boundary; they do not
conflict. Put `q=H-H0`. A partition of unity of inward boundary radial
fields gives one V0 with

    d(H0+tq)(V0)>0    for 0<=t<=1.

It can be chosen tangent to all separated marked ends. The single
time-dependent field

    Z_t=-q V0/d(H0+tq)(V0)

identifies the large levels. It vanishes identically on BOTH prescribed
corners, so their entire coordinate markings are fixed simultaneously.
Every denominator is positive on a sufficiently small boundary collar;
cutoffs outside a compact annular level collar give an ambient flow.

Choose one sufficiently small epsilon and one common target eta radius
`delta=c epsilon^N`, with `N>max(k_1,k_2,0)` and c positive small. Set

    rho_i=(delta epsilon^(-k_i))^(1/e_i).

Both rho_i tend to zero. On the same actual source level the two missing
solid tori are exactly

    |u_i|=epsilon, |w_i|<=rho_i,
    eta=u_i^(k_i) w_i^(e_i).                             (2.3)

Finite-map properness and separation of the inverse images of the compact
core circle allow c to be chosen once so that these two components and
all retained components are disjoint. Thus both tori are inverse images
of the SAME target tube. The source flow fixes both, including the normal
frames; this is stronger than separate collar identifications up to twist.

Let `N_B` be this rounded plumbing neighborhood of `B_infty`,
`W_Y=V-int(N_B)`, and `Delta_i=Mbar_i intersect W_Y`. These are two
disjoint properly embedded complex disks. Choose their disjoint full
normal disk bundles to match (2.3) on the boundary collars. Restore all
retained neighborhoods before replacing either missing solid torus by its
disk-bundle cap. Finite retained intersections with either disk are inside
its full neighborhood; they create no punctures or additional handles.
The union

    N_B union N_Delta_1 union N_Delta_2

is a regular neighborhood of the FULL `E_full`. All constructions use
the same level, same target tube, and same source compactification.

For the positive w_i circle `h0_i=m_i` and positive u_i circle `d0_i`,
the now trivial regular-fibre action and (2.3) give

    h=(k_i/e_i) h0_i-d0_i.

The finite normal frame is `w_f,i=u_i^(b_i)w_i`, so the actual disk-cap
meridian is `lambda_i=d0_i-b_i h0_i`. Consequently

    lambda_i=a_i m_i-h,
    a_i=(r+s-1)/e_i in Z_(>0).                           (2.4)

This is the new two-prime producer. It is not an application of a
one-prime review beyond its scope.

## 3. The pair-level B4 and the two primitive cocores

Remove both disk bundles from W_Y. Then

    W_X=W_Y-int(N_Delta_1 union N_Delta_2)
        =V-int(N_E_full).                                (3.1)

This is a standard oriented B4. To verify the assertion at the level of
the four-manifold, resolve the identity on X between V and `P2_source`.
The two birational morphisms factor into point blowups in the full
boundary. A boundary point blowup, with its FULL total transform retained
in the plumbing neighborhood, is a diffeomorphism on the complementary
core; its local plumbing shell is absorbed by rounding a collar. This
holds both at a smooth boundary point and at a crossing. Induction on
both morphisms compares the actual complement in (3.1) to the complement
of a neighborhood of the source infinity line, which is B4. The comparison
preserves the complex orientation. Knowing just that the boundary is S3
would not prove this pair-level statement.

Each disk bundle is `D2_t times D2_z`, with t the complex disk coordinate
along M_i and z its positive complex normal coordinate. Its interface
with W_X is `D2_t times S1_z`. Exchanging the two oriented real 2-factors
preserves orientation, so restoring both bundles attaches two smooth
2-handles to that SAME B4. They attach simultaneously along an oriented
link `K_1 union K_2` in its S3. K_i is the positive z circle, Delta_i is
the cocore, and m_i is a parallel oriented attaching-core circle. These
are smooth handles; no Legendrian presentation is assumed.

The positive meridian of K_i in the oriented source S3 is lambda_i. The
outward normal of the complement points toward decreasing |z|. For the
positive z circle its positive normal meridian is therefore the negative
boundary of the complex t disk. At infinity `u_i` is reciprocal to that
finite disk parameter, and the normal transition is `w_f,i=u_i^(b_i)w_i`.
The negative finite-disk boundary is precisely `d0_i-b_i h0_i=lambda_i`.
The two computations occur in disjoint product bundles with the same
source orientation, so no relative sign is free to change.

Let ell_i be the preferred longitude and n_i the actual integer handle
framing. Since m_i goes once around the positive handle core,

    m_i=ell_i+n_i lambda_i,
    h=a_i ell_i+(a_i n_i-1)lambda_i.                     (3.2)

Cap a pushed-in Seifert surface for K_i by its normal handle core. The
resulting closed embedded surface Sigma_i lies in W_Y and is oriented
to meet Delta_i positively. The handles give a free basis
`H2(W_Y;Z)=Z Sigma_1 plus Z Sigma_2`, with

    [M_j].Sigma_i=delta_ij.                              (3.3)

These pairings follow from the disjoint core/cocore products. They are
not inferred from a Picard-group relation or a determinant. The surfaces
need not be mutually disjoint; their mutual intersection records linking.

The end collar shows that W_Y is a core of Y. Also it can be realized,
with its inherited almost-complex class, as a compact Stein domain.
Use first the proper `f0=|P|^2+|Q|^2` on Y. A large regular level is
isotopic to the chosen plumbing level by the same positive logarithmic
pole comparison, transporting both marked disk bundles together. For
an algebraic closed embedding `i:Y->C^N`, add `epsilon ||i||^2` to f0.
On a fixed large compact collar, sufficiently small positive epsilon
keeps the level regular and isotopic; the perturbation is strictly
plurisubharmonic and creates no exterior sublevel component since it is
nonnegative. The resulting domain is Stein and carries the restriction
of `T_Y`. In fact, the later adjunction argument only needs the compact
surfaces in the affine Stein surface Y itself.

Equation (2.1) now yields the INHERITED Chern vector

    c_i=<c1(T_Y),Sigma_i>=1-e_i.                         (3.4)

Neither the B4 subdomain nor the displayed normal handle attachment is
assumed to be a Stein handle presentation.

## 4. Simultaneous transfer determines the full linking matrix

Write `L0=r+s`. Let `A_1,...,A_t>=2` be the genuine inherited cone orders
of the connected exterior cover, and put

    D=product_j A_j,       Pi=a_1 a_2 D,
    E_fill=mu/(rs)-1/a_1-1/a_2.

The ordinary fibre has degree one. Transfer of the positively marked
target relation `[h_t]=rs[m_target]` therefore gives

    sum_all_tori [m_j]=mu/(rs)[h].                       (4.1)

Restore the retained tori by their actual meridians. What remains is
the literal exterior of `K_1 union K_2` in the source S3; (4.1) becomes
`[m_1]+[m_2]=mu/(rs)[h]` in its homology. The two missing cap slopes
extend the Seifert fibration over the source S3. The filled base is S2,
and the number of genuine orders obeys

    t + #{i:a_i>1} <= 2.                                (4.2)

Indeed otherwise the filled fundamental group surjects onto a nontrivial
positive-genus or at-least-three-cone orbifold group. With two genuine
orders they are coprime. The integral Seifert presentation has determinant

    Pi*|E_fill|=1.                                      (4.3)

This follows by eliminating the cone relations and actual cap relations
in the integral presentation. It is the order of H1(S3), not an assertion
that a rational relation alone computes integral homology.

The base-orbifold cover has `d+2` boundary circles and genus zero. Hence

    -d-t+sum_j 1/A_j=mu*(1/r+1/s-1).

Using `d=mu-e_1-e_2` and `e_i a_i=L0-1` gives

    L0 E_fill=-t+sum_j 1/A_j-1/a_1-1/a_2 < 0.

Thus the SIGN is forced, and the exact simultaneous equality is

    E_fill=-1/Pi,
    L0=Pi*(t-sum_j 1/A_j+1/a_1+1/a_2).                 (4.4)

No cap slope was selected to arrange (4.3) or (4.4).

In the actual link exterior `H1=Z lambda_1 plus Z lambda_2`. Substitution
of (2.4) into (4.1), followed by (4.4), gives the integral fibre class

    [h]=-a_2 D lambda_1-a_1 D lambda_2.                 (4.5)

Let `ell=lk(K_1,K_2)`. Then `[ell_1]=ell lambda_2` and
`[ell_2]=ell lambda_1`. Comparing (3.2) with (4.5) proves

    ell=-D,
    n_1=(1-a_2 D)/a_1,
    n_2=(1-a_1 D)/a_2.                                 (4.6)

Therefore the complete actual trace matrix is

    Q = [ (1-a_2 D)/a_1       -D           ],
        [       -D       (1-a_1 D)/a_2   ].              (4.7)

In particular its diagonal entries MUST be integers. Equation (4.7)
comes from the simultaneous link exterior and the normal handle markings,
not the outgoing boundary of W_Y. The source S3 is the INCOMING boundary
of this trace.

## 5. The oriented link and every two-prime cap pattern

A Seifert fibration of S3 with at most two genuine orders admits the
genus-one splitting obtained by separating its two cone locations in
the base. A regular fibre is a torus knot with those absolute winding
numbers, with a missing order replaced by 1. The sign in (4.5)--(4.6)
fixes the negative product of those winding numbers. Concretely use
the standard oriented S3 action

    (z_1,z_2) -> (exp(i A theta)z_1,exp(-i B theta)z_2),

for coprime positive A,B. Its regular fibres are `T(A,-B)`, two regular
fibres link `-AB`, the order-A axis is oriented by positive z_1, and it
links a regular fibre `-B` times. These sign checks also specify the
exceptional-core cases below. No split-link assumption is made.

### Both caps regular

Here `a_1=a_2=1`, and (4.2) allows `t=0,1,2`.

* `t=0`: (4.4) gives `L0=2`, already incompatible with `r+s>=5`.
* `t=1`, order A: `L0=3A-1`, `D=A`. The link is two parallel regular
  fibres of the `(A,-1)` fibration, namely the coherently oriented torus
  link `T(2A,-2)`. Each component is an unknot.
* `t=2`, orders A,B: `L0=4AB-A-B`, `D=AB`. The link is the coherently
  oriented `T(2A,-2B)`, two parallel copies of `T(A,-B)`.

In every case the full data are

    Q=[ [1-D,-D],[-D,1-D] ],
    c=(2-L0,2-L0),       e_1=e_2=L0-1.                (5.1)

The two regular fibres bound an embedded annulus: take the preimage of
an arc in the Seifert base joining their two regular points and avoiding
all cone points. Push its interior into B4 and cap with the two handle
cores, with opposite orientations. This gives an embedded sphere S in
the primitive nonzero class `Sigma_1-Sigma_2`. From (5.1),

    S^2=2,       <c1,S>=0.                              (5.2)

This is a direct full-lattice obstruction; it does not need the torus-knot
genus formula or the size of e_i.

For a separate component check, when t=2 each Sigma_i has genus
`g=(A-1)(B-1)/2`. Its adjunction left side is

    n_i+|c_i|=3AB-A-B-1,
    2g-2=AB-A-B-1.                                     (5.3)

The excess is `2AB`. For t=1 the component is a sphere and the left side
is `2A-2`, again greater than -2.

### One cap exceptional

Relabel `a_1=a>1`, `a_2=1`. At most one inherited order remains. Write
A for it, and use `A=1` if there is no genuine inherited order. The two
possibilities in (4.4) combine as

    L0=2aA-a+A,
    e_1=(L0-1)/a=2A-1+(A-1)/a,
    e_2=L0-1=a e_1.                                    (5.4)

The oriented attaching link is the order-a axis unknot K_1 together with
a regular `K_2=T(a,-A)` in the `(a,-A)` Seifert fibration of S3. Their
linking number is `-A`. Formula (4.7) gives all framings:

    Q=[ [(1-A)/a,-A],[-A,1-aA] ],
    c=(1-e_1,1-e_2).                                   (5.5)

Integrality implies `a|(A-1)`. The unknot core gives a primitive sphere
Sigma_1. Its actual Chern pairing satisfies

    Sigma_1^2+|<c1,Sigma_1>|
       =(1-A)/a+(e_1-1)=2A-2.                         (5.6)

When A=1 this is 0, even though `e_1=1`. Thus the unramified exceptional
missing prime is included, and it still violates the sphere bound.

### Both caps exceptional

Here `a_1,a_2>1` and t=0. Their cores would be the two oriented axes of
the negative Hopf link. Formula (4.7) would require

    Q=[ [(1-a_2)/a_1,-1],[-1,(1-a_1)/a_2] ].            (5.7)

If `a_1<=a_2`, the second diagonal entry lies strictly between -1 and 0.
It cannot be an integer trace framing. Equivalently (4.4) gives
`L0=a_1+a_2`, whereas `a_2 e_2=L0-1` would require
`a_2|(a_1-1)`, which is impossible. Thus no two-exceptional pattern
reaches a smooth two-handle trace with the actual cap equations.

These cases exhaust (4.2), without a bound on r,s,mu or any normal index.

## 6. Stein adjunction on the actual lattice

The external theorem used is the following full signed-square version:
if a closed connected oriented surface Sigma is smoothly embedded in a
Stein surface, then

    Sigma^2+|<c1(TY),Sigma>| <= 2g(Sigma)-2,              (6.1)

unless Sigma is a homologically trivial sphere. Negative self-intersection
is allowed. In this packet every sphere to which (6.1) is applied has a
nonzero primitive handle class, so the exception does not apply.

An explicit primary statement and proof are Franc Forstneric,
*Stein domains in complex surfaces*, J. Geom. Anal. 13 (2003), 77--94,
Appendix Theorem II, printed pp. 91--92, DOI `10.1007/BF02930998`.
The [author's published PDF](https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf)
was read at Theorems I--II and their proofs, including the negative-square
sphere case. This receipt uses the exact general theorem, not a version
restricted to nonnegative square or positive genus. No theorem about
Legendrian realizations of all Stein traces is imported.

In the handle basis, the statement for any embedded representative of a
nonzero `v=(v_1,v_2)` is precisely

    v^T Q v + |(1-e_1)v_1+(1-e_2)v_2| <= 2g(v)-2.       (6.2)

This does not assign a genus to an arbitrary lattice vector. The required
representatives were actually constructed: `v=(1,-1)` has genus zero in
the two-regular case, and `v=(1,0)` has genus zero in the exceptional-core
case. Equations (5.2) and (5.6) contradict (6.2), respectively. The
two-exceptional case already fails integrality. This proves Theorem T2 at
AUTHOR level.

Compared with the one-prime trace, which attained ordinary adjunction and
required a sign-sensitive tau inequality, the second actual handle adds
either a positive-square annulus sphere or an excessive Chern pairing on
an unknot sphere. No multicomponent Floer extension is assumed.

## 7. Controls, review boundary and first unhandled source

The companion `affine-control.md` supplies a genuine smooth affine Y with
the literal plane complement and two missing disks, a non-split attaching
link, primitive cocore pairings and its actual Chern class. It passes
Stein adjunction. Its finite cusp map fails the Keller condition exactly
through retained critical divisors; these also prevent using the claimed
complete complement as an etale cover. This tests the new construction
against an actual surface, rather than only a matrix mutation.

The finite arithmetic script reconstructs the two-prime equations over Q,
tests every cap pattern within its declared small range, verifies the
polynomial control identities over Q[x,t], and applies deliberate framing,
linking, Chern and homology mutations. It is an author check and supplies
neither the collar isotopy nor independent review.

Priority fresh-review scopes are:

1. One actual compactification and one target/source isotopy for both
   corners, with all retained ends present and both markings fixed.
2. Centrality preserving literal retained sets in the presence of missing
   fixed sheets; no accidental equality with the meridian fixed set.
3. The pair-level B4 and two actual normal handles, with primitive signed
   cocore pairings and the original ambient complex Chern class.
4. Transfer and the negative E_fill sign, followed by the full integral
   link-matrix comparison; the three-manifold alone is insufficient.
5. The embedded annulus sphere and exceptional-core sphere, and the exact
   adjunction theorem including its homologically trivial sphere exception.
6. The affine control, including its additional retained critical divisors.

No new independent review is claimed. Thus this is an author exclusion of
the stated actual-source class, not a reviewed source-status change. If
the simultaneous adapter fails, (4.7)--(6.2) survive as a conditional
two-component trace obstruction with exactly those hypotheses. The first
remaining promotion step is independent reconstruction of the new adapter.
Outside the theorem's source contract, singular Y or missing curves,
higher residue degree, reducible support and noncoprime/special infinity
still require their own source-to-handle data. More than two missing
primes were not assigned to this bounded packet and are not claimed here.

The unrestricted target remains open; no four polynomial inverse identities
or exact polynomial Keller counterexample are produced.
