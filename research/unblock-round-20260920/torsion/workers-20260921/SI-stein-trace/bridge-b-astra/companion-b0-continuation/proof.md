# The simultaneous companion fillings when B is zero

22 September 2026. Astra author continuation. **AUTHOR-PROOF; independent
reconstruction required.** Input revision:
`afc549e23237159ad78d69dd122f663d34dc9c12`. No shared status is changed.

The intended reader is the independent referee of the marked two-piece
end calculation. The new step uses the actual companion covers and their
edge maps to compute the integer framing. At the fibre-filling value
`B=0`, this gives a contradiction at every degree under the stated cap
contract. The case `B!=0` remains open.

## 1. Contract, conventions, and conclusion

Keep the original finite normalization of a polynomial Keller pair:

    R=C[P,Q] inside S=C[x,y], A=integral closure of R in Frac(S),
    X=Spec S inside Y=Spec A, pi:Y->Spec R, degree mu>1.

Assume the literal smooth one-prime residue-one marked-cap contract of
`C_20260922_SI_CHART_TRACE_IDENTITY`. In particular `Y\X=M=A1`, its normal
index is `e>=2`, and the source sphere, normal disk bundle, ordered framing,
and branched boundary map are the actual objects. Write

    N=E(K_cap), N(lambda)=S3_source,
    N(m_M)=S3_n(K_cap), m_M=ell_K+n lambda.                 (1.1)

Here `lambda` is the positive meridian of `K_cap`, `ell_K` its preferred
longitude, and `m_M` the positive normal meridian of `M`. We use the reviewed
chart-side consumer

    n+e=sl(beta_M) <= 2 tau(K_cap)-1.                      (1.2)

The complete target end is supplied as the actual two-pair cable

    J=C_(m,a)(T(r,s)), 2<=r<s, gcd(r,s)=1, m>=2,
    a=ms(r-1)+beta>0, gcd(m,beta)=1, beta<ms.

The first cabling coordinate is longitudinal winding. On the companion
torus use its positive meridian/preferred-longitude basis `(m_0,ell_0)`.
Put

    L=r+s, Delta=mrs-a=ms-beta>0,
    c=m(r-1)(s-1)+(m-1)(a-1),
    B=ma-c=a-mrs+mL-1.

We consume the independently reviewed peripheral reduction in `../proof.md`
and its scoped review. Its signed data are

    h_0=rs m_0+ell_0,
    h_C=a m_0+m ell_0=m h_0-Delta m_0,
    pi_*(lambda)=-ell_1-c m_1,
    h_*=A_*m_M-N_*lambda,
    N_*=e/gcd(e,B), A_*=B/gcd(e,B).                       (1.3)

All covers, sheet labels, connectors, and edge maps below are restrictions
of this one boundary cover. `h_0` and `h_C` are different fibres. In
particular `det(h_C,h_0)=-Delta` in `(m_0,ell_0)`.

**Theorem.** Under this contract, `B=0` is impossible. More precisely, the
actual companion decomposition would express `K_cap` as a connected sum
of mirror torus knots and unknots. If `G` is the sum of the genera of the
nontrivial summands and `u` is the number of solid-torus companion pieces,
the same edge maps give

    n+e=2G+2u-1, tau(K_cap)=-G.                          (1.4)

There is at least one companion piece. Every nontrivial summand has
positive genus, so `4G+2u>0`. Equation (1.4) contradicts (1.2).

This theorem removes the `B=0` subclass at the literal supplied two-pair
marked-cap scope. It proves neither the marked-cap entrance for every
special-infinity source nor a general Puiseux-to-cable recognition theorem.

## 2. Companion edge lattices and transfer

The reviewed source-sphere reduction gives one distinguished lifted cable
piece and `t>=1` actual companion covers. After restoring the purely retained
solid-torus leaves, call the companion pieces `Q_j`. Each has one boundary
torus, with its original covering map to the common target torus. For one
such piece suppress the index and define:

    D = degree of the connected cover of E(T(r,s)) before leaf fillings;
    delta = degree of its distinguished boundary adjoining C_*;
    R_leaf=D-delta = total degrees of its retained-leaf boundaries;
    nu = degree of a primitive lifted companion fibre H;
    rho = length of an m_0-cycle on the distinguished peripheral orbit;
    f=delta/rho = number of those cycles;
    M_0 = primitive lift of rho m_0 on that boundary.

Thus `pi_*(H)=nu h_0` and `pi_*(M_0)=rho m_0`. These are actual closed lifts;
the rational combinations below take place in the homology of that fixed
torus. No auxiliary choice of longitude changes its lattice.

Every purely retained leaf has meridian image `m_0`, with degree one, and
longitude orbit of length `nu`: on that orbit `h_0` equals `ell_0`, while
centrality of `h_0` within this connected companion cover gives its common
cycle length `nu`. Hence there are `R_leaf/nu` such leaves. Their fillings
are regular Seifert fillings, since their meridians meet the primitive
lifted fibre once. Every remaining genuine cone order divides `r` or `s`.

Transfer the target equality `[h_0]=rs[m_0]` to the companion cover, then
restore those actual leaves. Their meridians vanish, giving

    (D/nu)[H]=rs f[M_0].                                 (2.1)

For example the transfer of `h_0` consists of `D/nu` positive fibre lifts;
the distinguished contribution to the transfer of `m_0` consists of `f`
copies of `M_0`. This proves the coefficients and signs in (2.1).

The actual embedded one-boundary `Q` has rational homology of a solid
torus. One can see this directly from its separating boundary in `S3`:
Alexander duality gives `H_2(Q;Q)=0`, and its Euler characteristic then
gives `b_1(Q)=1`. Its orientable Seifert base is therefore planar and its
fibre is nonzero in rational homology. Equation (2.1) identifies the
rational longitude on the distinguished edge. Its image downstairs spans

    rs R_leaf m_0+D ell_0.                               (2.2)

Indeed the corresponding kernel vector before reversing its sign is
`rs delta m_0-D h_0`. Formula (2.2) includes the retained leaves; setting
`R_leaf=0` without proving their absence changes the kernel.

Write

    X_j=mrs delta_j-Delta D_j
       =a delta_j-Delta R_leaf,j.                        (2.3)

The two primitive fibre lifts on the same actual edge satisfy

    h_*/N_*=(m/nu_j)H_j-(Delta/rho_j)M_0,j
            =X_j/(nu_j rs delta_j) H_j in H_1(Q_j;Q).
                                                                  (2.4)

When all `X_j` are nonzero, set `S_edge=sum_j D_j delta_j/X_j`. Transfer
of `[m_0]=m[m_1]` within the distinguished cable cover, followed by its
actual retained fillings, gives

    sum_j f_j[M_0,j]=m[m_M],
    m[m_M]=(S_edge/N_*)[h_*] in H_1(N;Q).

Since `[m_M]=n[lambda]`, (1.3) gives the useful general identity

    n=e S_edge/(B S_edge-me).                            (2.5)

The denominator cannot vanish for an actual configuration: the preceding
linear equation would force `S_edge=0` and then `mN_*=0`. If an `X_j`
vanishes instead, (2.4) makes `h_*` zero in `H_1(N;Q)`, so
`A_*n=N_*`. This alternative must be retained when `B!=0`.

Formula (2.5) records the original edge data; it is not permission to
assign independent degree passports. For `B=0`, (2.4) has no zero `X_j`,
because `h_*=-lambda` is nonzero in `H_1(N;Q)`, and (2.5) becomes

    n=-(1/m) sum_j D_j delta_j/X_j.                      (2.6)

## 3. The actual simultaneous sphere fillings

Assume `B=0` for the remainder. Then

    Delta=mL-1, N_*=1, h_*=-lambda.

The reviewed fibre-filling argument, made in the actual source sphere,
states that the distinguished cable piece after retained fillings has
planar base, no cones, and `t+1` boundary circles. It also gives

    pi_1(Q_j(h_*))=1 for every j,
    sum_j delta_j=D_*=m(e-t+1).                          (3.1)

The filled curve on every companion edge is the primitive `h_*` mapping
with degree one to `h_C=a m_0+m ell_0`. This curve is generally not a
companion fibre. The source sphere and these marked curves, rather than
separate Seifert passports, supply (3.1).

The cone-free distinguished piece is a circle bundle over a planar
surface with boundary, hence a product. Choose `t-1` disjoint base arcs
with both endpoints on its missing boundary, cutting it into annuli with
one companion boundary each. Their circle inverse images are disjoint
annuli whose boundaries are the actual fibre slope `h_*=-lambda`.
Cap them by disjoint meridional disks in the missing solid torus. This
gives disjoint separating spheres in the actual `S3_source`, each meeting
the cap core twice. Cutting along those spheres expresses the actual knot
as

    K_cap=K_1 # ... # K_t, E(K_j)=Q_j.                   (3.2)

The annular collars add no knotting to `Q_j`. The ambient orientations of
the summand spheres are inherited from the source sphere. Choose the
orientation of `K_j` so that its positive meridian is `mu_j=h_*`; reversing
a summand orientation does not change tau. Section twists only change an
auxiliary section of this product; they do not replace any gluing map or
the actual meridian. Thus (3.2) is a decomposition of the marked knot,
not a conclusion drawn from an unmarked surgery manifold.

For each `Q_j` put

    a_j=nu_j Delta/delta_j>0.                            (3.3)

This is an integer: on its actual torus, it is the distance between the
primitive filling slope `h_*` and the primitive companion fibre. In the
positive meridian/preferred-longitude basis `(mu_j,ell_j)` of (3.2), the
orientation-preserving covering has determinant `delta_j`. Therefore

    det(h_*,H_j)=-nu_j Delta/delta_j=-a_j,
    H_j=-a_j ell_j+F_j mu_j, [H_j]=F_j[mu_j].             (3.4)

The minus sign is forced by `det(h_C,h_0)=-Delta`; it is not chosen from
the desired chirality. As `Q_j(mu_j)=S3`, `H_1(Q_j;Z)=Z[mu_j]`, so `F_j`
is an integer. Equation (2.4) gives

    F_j=nu_j rs delta_j/X_j.                             (3.5)

## 4. The companion Euler equation and signed fibre class

Let `v_j` be the number of genuine cones of `Q_j`, of orders
`alpha_j1,...,alpha_jv`, and let

    chi_j=1-v_j+sum_k 1/alpha_jk.

The base has one boundary and genus zero, either from its knot-exterior
homology or from the sphere filling. The target companion base has
orbifold Euler characteristic `L/(rs)-1`; its cover has degree `D_j/nu_j`.
Restoring the `R_leaf,j/nu_j` regular leaf disks gives

    chi_j=(D_j/nu_j)(L/(rs)-1)+R_leaf,j/nu_j,
    D_j L/(nu_j rs)=delta_j/nu_j+chi_j.                  (4.1)

Substitute this and `Delta=mL-1` into (3.5). Since
`a_j=nu_j Delta/delta_j`, the result is the signed equation

    nu_j L=F_j(1-a_j chi_j).                             (4.2)

The sphere filling extends the Seifert structure because `a_j>0`; its
base is `S2` with the old cones and a cone of order `a_j` if `a_j>1`.
Its orbifold fundamental group is a quotient of its trivial fundamental
group. A sphere with at least three genuine cones has nontrivial orbifold
group: for three this follows from its spherical, Euclidean, or hyperbolic
triangle action, and for more one maps onto a three-cone group. Therefore
`v_j<=2`, and `a_j=1` when `v_j=2`.

For completeness, the integral fibre multiplicity can be read without an
unmarked embedding theorem. The homology presentation of a disk-based
Seifert piece has generators `q_1,...,q_v,H` and relations

    alpha_i q_i+beta_i H=0, gcd(alpha_i,beta_i)=1.

With no cones, `H` is primitive. With one cone of order `A`, its absolute
coefficient in the primitive free generator is `A`. With two cones of
orders `A,C`, torsion-freeness of `H_1(Q;Z)` forces `gcd(A,C)=1`; a primitive
kernel vector is `(-beta_1 C,-beta_2 A,AC)`, so the absolute fibre
coefficient is `AC`. These coefficients apply to `F_j` because `mu_j`
is a generator, not merely a rational generator.

There are exactly three possibilities.

1. **No cones.** `chi_j=1`, `|F_j|=1`. Since `nu_j L>0`, (4.2) forces
   `F_j=-1` and `a_j=1+nu_j L`. This is a solid torus.
2. **One cone of order A.** `chi_j=1/A`, `|F_j|=A`. Here `A` divides `r`
   or `s`, hence `A<L`. A positive `F_j` in (4.2) would give
   `nu_j L=A-a_j<A<L`, impossible. Thus
   `F_j=-A` and `a_j=A+nu_j L`. This is again a solid torus.
3. **Two cones of coprime orders A,C>=2.** Here `a_j=1`,
   `chi_j=-1+1/A+1/C<0`, and (4.2) gives

       F_j=AC, nu_j L=2AC-A-C.                          (4.3)

   The meridian filling is regular. Separating the two exceptional fibres
   in the filled `S3` gives its genus-one splitting, and the filled core
   is a regular fibre of type `(A,C)` up to signs. By (3.4), orienting its
   parallel in the longitude direction gives `ell_j-AC mu_j`. Its torus
   push-off thus has linking `-AC`, so in the inherited orientation

       K_j=T(A,-C), g_j=(A-1)(C-1)/2>=1.                (4.4)

The last sign argument is the same marked genus-one calculation used in
the reviewed coprime Stein-trace proof; it is applied here only after the
actual companion filling and its edge determinant have been established.

Let `T` be the indices in case 3, `u=t-|T|`, and `G=sum_(j in T) g_j`.
From (3.2), (4.4), tau additivity, and the mirror formula,

    tau(K_cap)=-G.                                      (4.5)

The literature input is Ozsvath--Szabo, *Knot Floer homology and the
four-ball genus*, Geometry & Topology 7 (2003): Proposition 3.2, printed
pp.626--627 (additivity), Lemma 3.3, p.627 (reflection), and Corollaries
1.5 and 1.7, p.618 (torus value and positive-chirality convention).
These exact primary passages were read for this continuation. The torus
and mirror interface is already recorded as `OS03-TORUS-TAU-MIRROR`;
additivity is used explicitly here without changing that shared registry.
[Published primary text](https://msp.org/gt/2003/7-2/gt-v7-n2-p02-p.pdf).

## 5. The exact framing sum and contradiction

Define `S_j=D_j delta_j/X_j`. Equations (4.1)--(4.2) give

    S_j=F_j(delta_j/nu_j+chi_j)/L
       =(m F_j-nu_j)/a_j.                               (5.1)

The boundary degrees in (3.1), together with (3.3), give

    Delta sum_j nu_j/a_j=m(e-t+1),
    e=t-1+(Delta/m) sum_j nu_j/a_j.                      (5.2)

Now use the actual framing transfer (2.6), not division by `B`:

    n=-sum_j F_j/a_j+(1/m)sum_j nu_j/a_j,
    n+e=t-1+sum_j (nu_j L-F_j)/a_j.                     (5.3)

For a solid-torus piece, cases 1--2 give
`(nu_j L-F_j)/a_j=1`. For a two-cone piece, (4.3)--(4.4) give
`(nu_j L-F_j)/a_j=AC-A-C=2g_j-1`. Hence (5.3) becomes

    n+e=t-1+u+sum_(j in T)(2g_j-1)=2G+2u-1.

Its difference from the required right side of (1.2) is

    (n+e)-(2 tau(K_cap)-1)=4G+2u>0.                     (5.4)

Strictness uses only `t>=1` and `g_j>=1` for every `j in T`. This proves
the theorem for all degrees in its contract, with no cutoff and without
discarding any retained leaf or changing the covering action.

## 6. Controls, computation, and remaining scope

The polynomial target `p=t^4+t, q=t^6+(3/2)t^3` has
`(m,r,s,beta,a)=(2,2,3,-3,3)` and `B=0`. It supplies a genuine target
cable, but no actual Keller normalization, cap, or sheet action. Its
existence is consistent with the theorem: target geometry alone does not
produce the source contract being excluded. Algebraically `B=0` gives
`beta=1-mr` and `a=m(rs-r-s)+1`, without bounding any source degree.

Two scalar controls used by the checker are deliberately not promoted to
cover realizations. At `(m,r,s)=(5,2,3)`, five no-cone rows
`(nu,a_j,delta,D,F)=(1,6,4,6,-1)` give `e=8,n=1,G=0,u=5`.
At `(m,r,s)=(2,5,6)`, the two-cone row of orders `3,5` with
`(nu,a_j,delta,D,F)=(2,1,42,112,15)` gives `e=21,n=-14,G=4,u=0`.
Both satisfy the exact scalar equations and expose opposite signs of the
companion fibre class. Neither constructs the required finite action or
global source. The proof uses necessary equations of the actual action,
so it does not need a realization of these controls.

`check_companion.py` independently solves the rational transfer equations
on these rows and on a declared bounded family, checks integral Seifert
homology by minors, and rejects mutations of the edge sign, retained-leaf
term, and sphere-filling coefficient. This checks arithmetic and signs;
it does not certify the source entrance, sphere decomposition, cable
recognition, or knot chirality. Those are explicit mathematical audit
obligations. No independent review, full repository gate, or Lean run is
claimed for this new packet.

For `B!=0`, (2.2)--(2.5) constrain the framing with the actual companion
data, but the distinguished cap filling is not a fibre filling. The
argument giving meridian spheres and (3.2) no longer applies. The first
remaining implication is to constrain those simultaneous marked
companion restrictions and the resulting knot type strongly enough to
compare (2.5), or its zero-`X_j` alternative, with (1.2). No independent
rewhiskering, arbitrary linking assignment, or whole-Seifert central-fibre
transfer is justified by this continuation. Deeper iterated cables,
higher residue degree, several missing primes, and singular normalizations
remain outside its theorem.
