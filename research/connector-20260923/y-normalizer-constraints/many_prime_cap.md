# Arbitrarily many smooth residue-one primes: the simultaneous cap obstruction

23 September 2026. ChatGPT connector session. **AUTHOR-PROOF; independent
review required.** Frozen source `827092b880452a8117444864cf4b86f4e44c39db`.
This extends a reviewed TWO-prime argument by constructing one simultaneous
h-corner source model and deriving its full h-handle matrix. It does not
infer a link trace from an outgoing three-manifold or from componentwise
one-prime exclusions.

## 0. Quantified claim and exact inputs

Let F:X=A^2_C -> A^2_C be a polynomial Keller map of generic degree mu>1.
Let Y be its ACTUAL finite normalization. Suppose:

(H1) The COMPLETE reduced nonproper divisor C is irreducible and has a
     finite birational polynomial normalization of coprime degrees 2<=r<s.
(H2) Y is smooth; its missing divisor consists of h>=3 smooth affine lines
     M_1,...,M_h, all of normalized residue degree one over C.

The normal indices e_i may equal one. Missing unramified sheets remain
missing; d=mu-sum_i e_i counts only retained sheets. Use C/201--202 and
C/126 at their actual-plane scope, and the reviewed coprime outer-exterior
and local-retention interfaces.

**Theorem H.** (H1)-(H2) are incompatible. There is no bound on h, mu, the
e_i, or the finite singularities of C.

The h=1 result is supplied by the one-prime Stein consumer and the fresh
I-independent CAP audit at
`research/coord-20260922/w7r2-r1-yside-fibration-cap/review-opus/review.md`.
The h=2 source proof and independent review are
`research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/`
`{proof.md,review-luna-multi-20260921/review.md}`. In particular their
sections 1-3 reconstruct the actual exterior, source core, normal markings
and signed cap construction. Their h=2 numerical conclusion is not used as
an h>=3 theorem. Sections 1-3 below perform the simultaneous extension.

Combining the three h ranges gives a source exclusion for any positive
number of smooth residue-one missing primes. Combining it with
`central_fibre_residue.md` gives, at AUTHOR level, the following necessary
condition for every hypothetical coprime irreducible source: Y or its
missing divisor must be singular. This is a reduction to the R5-type
singular-pair obstruction, not a proof of JC2. R6/R7 are outside (H1).

## 1. One completed source, h disjoint corners

Normalize P^2_target in C(x,y) and resolve its boundary, without modifying
the smooth affine open Y. Make the whole boundary SNC, using only centres
outside Y, and denote the resulting projective surface by S. Put
B=S\Y and Mbar_i=closure(M_i). The map pi_bar:S->P^2_target satisfies
pi_bar^{-1}(A^2)=Y. The support B of pi_bar^*(L_infinity) is connected by
the reviewed nef-big/Hodge-index argument. The FULL boundary

    E=B union Mbar_1 union ... union Mbar_h=S\X

is the actual rational tree of the original affine plane.

After the boundary-only resolution the Mbar_i are disjoint P^1 leaves,
each meeting B in one transverse smooth point. To check that this is a
SIMULTANEOUS statement, a path through distinct Mbar_i between two points
of the connected B would form a cycle in E. Likewise a single Mbar_i
cannot meet B twice. All finite intersections of distinct M_i are excluded
by C/126. Resolving an intersection of closures at infinity inserts only
curves in B. Thus finitely many disjoint full corner polydisks can be chosen
at once in this ONE completion.

Set Mbar_i^2=-b_i, allowing either sign for b_i. Residue one identifies
each normalization parameter with the same target end parameter. On the
corner choose analytic coordinates (u_i,w_i) with

    B={u_i=0},  Mbar_i={w_i=0},  Q=u_i^(-s),
    P(u_i,0)=u_i^(-r) A0(u_i),        A0(0)!=0.          (1)

The same A0 occurs for all i, because these are isomorphisms to C^nu, not
independent changes of the target parametrization.

On the smooth Y the actual Keller identity gives

    div(pi^*(dP wedge dQ))=sum_i (e_i-1) M_i.            (2)

There are no retained critical divisors. If A_i is the volume order on
the B-component adjacent to Mbar_i, adjunction gives

    b_i-2=-(e_i-1)b_i+A_i,
    A_i=e_i b_i-2.

At fixed Q, integrate the normal derivative of P and absorb the e_i-th
root of its unit. This yields exact product-corner equations

    P=u_i^(-r)(A0(u_i)+u_i^(k_i) w_i^(e_i)),
    k_i=e_i b_i+r+s-1.                                 (3)

The unit root is taken on a small simply connected polydisk and introduces
no winding. This applies to e_i=1 as well. Projective regularity gives
k_i+s-r>=0, so the reviewed homogeneous target exhaustion is exactly |Q|^2
on all sufficiently small full product corners.

## 2. One target isotopy, one source flow, and h actual caps

The simultaneous construction is the following finite-patch version of the
two-prime proof, not h unrelated collar identifications.

Use on the target the SINGLE family

    T_t(u,eta)=(u^(-r)(A_t(u)+eta),u^(-s)),
    A_t=(1-t)A0+tA0(0).

Coprimality separates the s normalized root disks at fixed Q. The compactly
supported target vector field with dQ/dt=0 and
`dP/dt=u^(-r)(A0(0)-A0(u))` on the inner root disks carries T_0 to T_t
while fixing the labelled eta coordinate. The same identity is used over
every missing end; no separate target twist is chosen.

On the source let H=log(f composed with pi_bar), where f is this exhaustion.
Choose a single plumbing exhaustion H0 with the same positive logarithmic
pole coefficients and with

    H0=H=-2s log|u_i|

on all h disjoint full corner patches. Such metrics extend from finitely
many disjoint patches over B. A boundary radial field V0 can be chosen
with `d(H0+t(H-H0))(V0)>0` on the whole small collar for 0<=t<=1, tangent
to the separated marked ends. The time-dependent field

    Z_t=-(H-H0)V0/d(H0+t(H-H0))(V0)

identifies the large levels. It vanishes on EVERY prescribed corner,
simultaneously preserving its full normal frame. Positivity is uniform on
the compact collar; a cutoff gives an ambient flow. No new compatibility
condition appears when the number of disjoint patches increases from two
to a finite h.

Take one epsilon, one small constant c>0, and an integer
`N>max(0,k_1,...,k_h)`. Set

    delta=c epsilon^N,
    rho_i=(delta epsilon^(-k_i))^(1/e_i).

The h actual missing solid tori on the same level are

    |u_i|=epsilon,   |w_i|<=rho_i,
    eta=u_i^(k_i) w_i^(e_i).                            (4)

All radii tend to zero. Properness of the original finite map and the
separation of its finitely many inverse images allow c to be chosen for
all missing and retained pieces at once. Thus (4) describes inverse images
of the SAME target tube.

For the rounded core W_Y=S\int(N_B), the surfaces
`Delta_i=Mbar_i intersect W_Y` are disjoint complex disks. Their full normal
disk bundles match (4). Retained curve intersections inside these bundles
do not puncture the disks. Restoring all retained neighborhoods first
leaves exactly these h missing caps. Their union with N_B is a regular
neighborhood of the FULL boundary E of X.

## 3. Source B^4, integral handle basis, and slopes

Deleting all h disk bundles from W_Y gives

    W_X=S\int(N_E) ~= B^4.                              (5)

The pair-level identification in (5) is the reviewed source-plane argument:
resolve the identity between S and P^2_source, with all point blowups in the
full boundary. Keeping the FULL reduced transform in the plumbing
neighborhood leaves the complementary core unchanged up to oriented
boundary-collar diffeomorphism. Compare with the standard P^2 infinity
line, whose complementary core is B^4. This is not the converse
"boundary S^3 implies B^4".

Restoring the h disjoint normal disk bundles attaches h ordinary smooth
2-handles to that same B^4, along a link K_1 union ... union K_h. Exchanging
the two oriented real 2-factors preserves orientation. Each Delta_i is
a cocore. Capped pushed-in Seifert surfaces give an integral basis

    H_2(W_Y;Z)=direct_sum_i Z Sigma_i,
    [M_j].Sigma_i=delta_ij.                              (6)

The core W_Y is a deformation core of Y, so these classes remain nonzero in
Y. Equation (2) gives the inherited Chern coordinates c_i=1-e_i. Y is
smooth affine and hence Stein; no Legendrian presentation of the handles
is needed.

The regular target Seifert fibre acts trivially on the source sheets.
The proof in `central_fibre_residue.md` section 1 (equivalently the reviewed
two-prime source-Euler argument) is independent of h. Thus its lifted
ordinary fibre makes one turn. With m_i the positive normal circle and
d_i the positive u_i-circle, the exact corner marking gives

    h_f=(k_i/e_i)m_i-d_i,
    lambda_i=d_i-b_i m_i=a_i m_i-h_f,
    a_i=(r+s-1)/e_i in Z_(>0).                          (7)

Here lambda_i is the POSITIVE meridian of the incoming attaching knot K_i.
The sign is fixed by the outward normal toward decreasing |w_i| and the
reciprocal finite-disk parameter, exactly as in the two-prime signed
normal-bundle computation. The closing of the one-turn lift implies
`e_i | k_i`, so a_i is integral. It is not a chosen filling coefficient.

If ell_i is the preferred longitude of K_i and n_i its actual integral
handle framing, the same marking gives

    m_i=ell_i+n_i lambda_i,
    h_f=a_i ell_i+(a_i n_i-1)lambda_i.                   (8)

## 4. Full h-handle matrix from one Seifert transfer

Let L=r+s and let A_1,...,A_t>=2 be the genuine inherited cone orders of
the connected end-exterior cover. Write

    D=product_j A_j,    Pi=D*product_i a_i,
    E_fill=mu/(rs)-sum_i 1/a_i.

The positive target relation `[h_target]=rs[m_target]`, transferred with
fibre degree one and then filled at all actual retained tori, yields in
the incoming link exterior

    sum_i [m_i]=mu/(rs)[h_f].                            (9)

The cap slopes (7) extend the Seifert fibration over the ORIGINAL source
S^3. Its base is S^2 and there are at most two genuine exceptional fibres:

    t + #{i:a_i>1} <= 2.                               (10)

This follows from the surjection to the closed base-orbifold fundamental
group; positive genus or three orders >=2 would give a nontrivial quotient
of pi_1(S^3). If two genuine orders occur they are coprime. The integral
Seifert presentation of this actual filling gives

    Pi*|E_fill|=1.                                     (11)

Before those fillings its base has d+h boundary circles, with
`d=mu-sum_i e_i`. The orbifold covering degree is mu, because the fibre
covering degree is one. Therefore

    2-d-h-t+sum_j 1/A_j=mu*(1/r+1/s-1).

Using e_i a_i=L-1 gives

    L E_fill=2-h-t+sum_j 1/A_j-sum_i 1/a_i < 0          (12)

for h>=2. Equations (11)-(12) fix the sign:

    E_fill=-1/Pi,
    L=Pi*(h+t-2-sum_j 1/A_j+sum_i 1/a_i).              (13)

Substitute (7) into (9). In the free abelian homology of the link exterior,
whose basis is lambda_1,...,lambda_h, it gives

    [h_f]=-Pi*sum_i lambda_i/a_i.                       (14)

Compare (14) with (8). For i!=j the full linking number and framing are

    lk(K_i,K_j)=-Pi/(a_i a_j),
    n_i=1/a_i-Pi/a_i^2.                                (15)

Thus the actual h-handle intersection matrix is

    Q_ij=delta_ij/a_i-Pi/(a_i a_j).                     (16)

Every diagonal n_i is an INTEGER. These are actual link meridian/longitude
calculations; no split-link assumption, sublink deletion, or independent
one-prime framing has been made. At h=2, (16) is exactly the reviewed
matrix `(1-a_j D)/a_i` on the diagonal and -D off diagonal.

## 5. Two regular caps force an embedded +2 sphere

Suppose a_i=a_j=1 for two distinct missing caps. The knots K_i,K_j are
regular fibres in the SAME Seifert fibration of source S^3. Choose an arc
of its S^2 base joining those regular points and missing all other marked
and exceptional points. Its inverse image is an embedded annulus, disjoint
from all the other attaching knots. Push its interior into a collar of
B^4 and cap its two boundary circles with the corresponding handle cores,
with opposite orientations.

This constructs an EMBEDDED sphere S in Y, in the primitive nonzero class
Sigma_i-Sigma_j. Nonvanishing follows directly from its cocore pairings
+1 and -1 in (6). Equation (16) gives

    S^2=(1-Pi)+(1-Pi)-2(-Pi)=2.                         (17)

The Chern pairing is zero because e_i=e_j=L-1, although that equality is
not needed for the contradiction. Generalized Stein adjunction says
`S^2+|<c_1,S>|<=-2` for a homologically nontrivial embedded sphere in a
Stein surface. Equation (17) contradicts it.

Primary external input: F. Forstneric, *Stein domains in complex surfaces*,
J. Geom. Anal. 13 (2003), 77-94, Appendix Theorem II, printed p.91,
DOI 10.1007/BF02930998. The published author's PDF was read and the theorem
page inspected in this session. It includes the homologically trivial
sphere exception; (6) excludes that exception here. The h>=3 proof uses
only a sphere of POSITIVE square.

## 6. Exhausting every h>=3 cap pattern

By (10), at most two missing caps can be exceptional. For h>=4 there are
at least two regular missing caps, already excluded by section 5.

For h=3 the same holds unless exactly two missing caps have orders
`a,b>1`, and the remaining cap is regular. Then (10) gives t=0 and
Pi=ab. The two exceptional diagonal framings from (15) are

    (1-b)/a,          (1-a)/b.

Assume a<=b. Then `-1 < (1-a)/b < 0`, so the second framing cannot be an
integer. This is incompatible with the actual smooth handle in (5)-(8).
Thus the last h=3 pattern is impossible as well. This proves Theorem H.

No finite search, maximum h, bound on cone orders or representation
classification enters this exhaustion.

## 7. Source controls and cell-level effect

The affine controls `Y_(a,h)` in `y_fibration_scope.md` are NOT excluded by
surface-only facts: they contain A^2, have h missing A^1's, an affine
ruling, positive canonical coefficients and an exact source volume. They
lack the finite Keller map with the prescribed coprime target end. Thus
they do not supply the SAME-target transfer (9), the corner/cap slopes (7)
and the actual sign/diagonal data (16). This is the information added here.
They cannot be combined with unrelated local finite controls into one
source.

The extension is confined to smooth Y and smooth residue-one M_i over a
complete irreducible coprime C. Singular Y, singular missing curves,
nonprimitive/special infinity and reducible support are not assumed away.
They are outside the theorem and remain open. With the author theorem
`central_fibre_residue.md`, higher residue degree is separately excluded
at this coprime irreducible scope, even without smoothness.

Consequently, at AUTHOR level and subject to independent review of this
simultaneous extension, the smooth coprime irreducible portion of R3 is
closed for every h>=3, the existing h=2 source exclusion needs no new
fibration theorem, and all coprime irreducible survivors must lie in the
singular-pair R5 sector. This is not an unconditional promotion of the
repository's graph and not a closure of R6 or R7.

## 8. Review and exact-check boundary

`check_multicap.py` reconstructs (16) from the transfer and preferred-
longitude equations using rational linear algebra, tests all cone-slot
patterns in its printed bounds, and checks that two regular caps have
square +2 while the two-exceptional h=3 framings fail integrality. Negative
controls change the off-diagonal sign and use a Stein-compatible negative
matrix. These finite tests are not a proof of the source/collar topology.

Independent review should target the universal exterior-to-source input,
the finite-h extension in sections 1-3, the sign in (12)-(16), and the
embedded annulus and cocore class in section 5. No independent review of
this new h>=3 theorem is claimed here.
