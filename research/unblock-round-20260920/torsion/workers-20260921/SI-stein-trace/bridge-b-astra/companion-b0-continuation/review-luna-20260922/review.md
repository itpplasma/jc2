# Independent audit: simultaneous companion fillings at B=0

22 September 2026. Fresh Luna reconstruction of the frozen Astra packet. I
did not edit the author packet, PLAN.md, the proof graph, the route ledger, or
any authoritative status file.

## Freeze and verdict

The exact candidate is author commit `50bc4704`, over base
`afc549e23237159ad78d69dd122f663d34dc9c12`.

```text
proof.md             12363321ffe189dc7dd169d12d5020bcbfbf7f9e0cabe06768c128ca670aade1
check_companion.py   d6e5789f19a43f60718488257b0909ae8b9287db459644508bdc04cd9ec96c02
```

The requested author hashes match exactly. The consumed Bridge-B proof and
scoped review, SI trace identity, and framed-pair follow-up have the hashes
recorded in the frozen FREEZE.md; their bytes were rechecked at this review.

```text
VERDICT: PASS
```

This is a scoped pass for the actual conditional theorem in proof.md. No
unsupported bridge remains after the literal source/cap contract
and the stated two-Puiseux-pair cable input are assumed. It is not a general
special-infinity entrance theorem and not an unrestricted JC2 proof.

## Reviewed scope

The scope is:

* the actual finite normalization X = Spec C[x,y] -> Y -> Spec C[P,Q], with
  smooth Y, one reduced omitted M = A1, residue degree one, normal index e,
  actual marked normal cap, source S3, and the same oriented boundary
  cover/action throughout;
* a complete irreducible target with supplied normalization degrees mr < ms,
  m >= 2, gcd(r,s) = 1, an actual two-pair input gcd(m,beta) = 1, and
  positive cable coefficient a = ms(r-1)+beta; and
* the B=0 branch of the actual cable cover, with all retained end tubes,
  companion leaves, sheet labels, peripheral lattices, and edge maps retained.

The already reviewed consumer is

    n+e = sl(beta_M) <= 2 tau(K_cap)-1.

The packet does not prove the marked-cap entrance or general
Puiseux-to-cable recognition; those remain application hypotheses.

## Independent reconstruction

### 1. Transfer and rational longitude

For one actual companion component Q_j, let D_j be the degree before its
retained solid-torus leaf fillings, delta_j the degree of the distinguished
edge to the cable block, R_leaf,j = D_j-delta_j, nu_j the degree of a
primitive lifted companion fibre H_j, and rho_j the m0-cycle length on that
edge. The number of edge cycles is f_j = delta_j/rho_j, and M0,j is the
primitive lift of rho_j m0.

These are not independently assigned passports. A connected finite cover of
the torus-knot exterior lifts its central regular fibre h0; centrality on the
connected sheet orbit makes every fibre cycle have length nu_j, so transfer of
h0 has D_j/nu_j positive lifts. Transfer of m0 has f_j copies of M0,j on the
distinguished edge. On each other boundary component its m0 lift is the
actual meridian of a retained solid-torus leaf and vanishes after that actual
filling. Since [h0] = rs [m0] in H1(E(T(r,s))),

    (D_j/nu_j)[H_j] = rs f_j [M0,j].                 (A1)

The filled Q_j is an actual one-boundary submanifold of the source sphere.
Its complement is connected, so Alexander duality gives H2(Q_j;Q)=0;
chi(Q_j)=0 for its torus boundary then gives b1(Q_j)=1. The boundary kernel
is therefore the rational longitude. Pushing the kernel vector
rs delta_j m0 - D_j h0 down to the target edge gives, up to sign,

    rs R_leaf,j m0 + D_j ell0.                       (A2)

The retained-leaf term is essential; setting R_leaf,j=0 without proving its
absence changes the longitude.

### 2. Edge relation and general framing

On the actual common edge torus h_C = m h0 - Delta m0, where
Delta = mrs-a > 0. The boundary covering map is invertible over Q, so the
actual lifted cable fibre satisfies

    h_*/N_* = (m/nu_j) H_j - (Delta/rho_j) M0,j
            = X_j/(nu_j rs delta_j) H_j,
    X_j = mrs delta_j - Delta D_j.                    (A3)

The second equality is (A1), not an auxiliary longitude choice. Transfer of
m0 = m m1 through the same distinguished cable cover gives

    sum_j f_j [M0,j] = m [m_M]
                       = (S_edge/N_*) [h_*],
    S_edge = sum_j D_j delta_j/X_j.                   (A4)

In H1(E(K_cap);Q), [m_M] = n [lambda] and
[h_*] = (A_* n - N_*) [lambda]. Hence

    n = e S_edge/(B S_edge - m e).                   (A5)

The denominator cannot vanish for an actual configuration: the unsolved
linear equation would force S_edge=0 and then m N_*=0. If an X_j vanishes,
(A3) instead gives h_*=0 in the relevant rational homology and the
alternative A_* n = N_* must be retained. For B=0, N_*=1, A_*=0,
h_*=-lambda, so X_j=0 is impossible because [lambda] is nonzero in the
knot exterior. Thus

    n = -(1/m) sum_j D_j delta_j/X_j.                 (A6)

### 3. Actual fibre filling and meridian spheres

At B=0, the orbit computation gives h_*=-lambda. The distinguished cable
block is filled along its actual fibre slope. Its retained T1 boundary
components are filled by their actual meridian disks; the remaining base has
one missing boundary and t >= 1 actual companion boundaries.

Make the Euler step explicit. If D_* is the cable-block degree and
d_* = D_*-e is the total degree of retained T1 leaves, then the base
orbifold cover has degree D_*, inner-boundary degree e, and filling those
regular leaves changes its Euler characteristic to

    chi(B_*) = D_*(1/m - 1) + d_* = D_*/m - e.

After the source-group calculation below gives genus zero and no genuine
cones, chi(B_*) = 1-t, so

    D_* = m(e-t+1),       sum_j delta_j = D_*.         (A7)

This is the actual degree partition of the T0 boundary, not an assigned
degree vector.

For completeness, a Seifert presentation of the filled distinguished block
has fibre h_*, 2g_b handle generators, t+1 boundary generators, and cone
generators q_k. Filling the missing cap sets h_*=1. The base product relation
eliminates the missing-boundary generator. Gluing the actual Q_j along each
edge eliminates the remaining boundary generator and imposes only
h_*=1 in that Q_j. Therefore

    pi1(S3) = F_(2g_b) * (*_k Z/alpha_k)
              * (*_j pi1(Q_j)/<<h_*>>).               (A8)

The left side is the actual source sphere, not an abstract graph-manifold
model. Thus g_b=0, there are no genuine cones, and every displayed companion
quotient is trivial.

The cone-free base is a circle bundle over a planar surface with boundary,
hence a product. Choose t-1 disjoint arcs from the missing boundary to
itself, separating the t outer boundaries. Their inverse images are disjoint
vertical annuli with boundary slope h_*=-lambda. Cap each boundary pair by
disjoint meridional disks in the actual missing solid torus. The resulting
spheres lie in the original oriented source S3, each meets the cap core
twice, and cut the marked knot as

    K_cap = K_1 # ... # K_t,       E(K_j) = Q_j.       (A9)

There is at least one Q_j because a connected cover of the cable space has
nonempty preimage of its companion boundary. This is a meridian-sphere
construction in the source sphere, not a classification of unmarked surgery.
The actual edge gluing and every retained leaf remain in the Q_j's.

### 4. Integrality, sign, and companion types

On the actual Q_j edge, the orientation-preserving boundary covering has
determinant delta_j. Since det(h_C, nu_j h0) = -nu_j Delta, the source
determinant is -nu_j Delta/delta_j. Consequently

    a_j = nu_j Delta/delta_j is a positive integer,
    H_j = -a_j ell_j + F_j mu_j,                    (A10)

where mu_j = h_* is the actual positive meridian after orienting the
summand knot. The coefficient F_j is an integer because
H1(Q_j;Z)=Z[mu_j]. Equation (A3) gives

    F_j = nu_j rs delta_j/X_j.                        (A11)

The lifted companion base has

    chi_j = 1-v_j+sum_k 1/alpha_jk,
    D_j L/(nu_j rs) = delta_j/nu_j + chi_j,           (A12)

because every companion leaf is a regular m0 filling. Substitution gives

    nu_j L = F_j (1-a_j chi_j).                       (A13)

The one-boundary homology forces the Seifert base genus to zero. Every
genuine cone order divides r or s. Filling mu_j gives S3, so its orbifold
group is trivial. A sphere with three or more genuine cones has nontrivial
orbifold group; hence v_j <= 2, and a_j=1 if v_j=2.

The integral Seifert presentation alpha_i q_i + beta_i H = 0 shows that the
absolute coefficient of H in the free generator is 1, A, or AC in the zero-,
one-, or two-cone cases. In the two-cone case H1(Q_j)=Z also forces
gcd(A,C)=1. Equation (A13) gives exactly:

* no cones: F_j=-1, a_j=1+nu_j L, a solid torus;
* one cone A: F_j=-A, a_j=A+nu_j L, a solid torus; and
* two cones A,C: a_j=1, F_j=AC, and nu_j L=2AC-A-C.

In the last case the filling core is a regular fibre in the S3 Seifert
fibration with exceptional orders A,C. The signed edge determinant forces
the regular-fibre slope to be H_j=-ell_j+AC mu_j. The longitude-oriented
parallel is ell_j-AC mu_j, whose linking with the core is -AC. With the
inherited source orientation this is the mirror torus knot

    K_j = T(A,-C),       g_j=(A-1)(C-1)/2 > 0.         (A14)

The sign is fixed by the actual (mu_j,ell_j) frame and negative determinant;
it is not chosen to force the contradiction. This classifies actual filled
companions, not merely an unmarked surgery type.

### 5. Exact framing sum and tau

Set S_j = D_j delta_j/X_j. From (A11)--(A13),

    S_j = F_j(delta_j/nu_j + chi_j)/L
        = (m F_j - nu_j)/a_j.                         (A15)

Using the actual partition (A7) and a_j=nu_j Delta/delta_j,

    e = t-1 + (Delta/m) sum_j nu_j/a_j.               (A16)

Combining (A6), (A15), and (A16), without dividing by B, gives

    n+e = t-1 + sum_j (nu_j L-F_j)/a_j.                (A17)

The first two companion cases contribute 1; the two-cone case contributes
AC-A-C=2g_j-1. If u is the number of solid-torus companions and G the sum
of the two-cone genera, then

    n+e = 2G+2u-1,       tau(K_cap)=-G.                (A18)

The tau equality uses additivity under connected sum, reflection, and the
positive torus-knot value in Ozsvath--Szabo, Knot Floer homology and the
four-ball genus, Geometry & Topology 7 (2003), Proposition 3.2 (pp.626--627),
Lemma 3.3 (p.627), and Corollary 1.7 (p.618):
<https://msp.org/gt/2003/7-2/gt-v7-n2-p02-p.pdf>.

Since t >= 1,

    (n+e) - (2 tau(K_cap)-1) = 4G+2u > 0,

contradicting the reviewed transverse consumer. This contradiction is
degree-free within the stated contract.

## Arithmetic evidence (support only)

The supplied checker was executed under Python 3.14.6. It reported 158
admissible local rows, 356 one-/two-row scalar stars, 2610 integral
Seifert-presentation rows, and seven named mutation/negative-control
rejections. Its receipt explicitly says that these rows do not realize a
global action, cap, or Keller source.

I also ran the independent, non-importing spot-check
`independent_oracle.py`, SHA-256
`b2dc3a483ff6db0c80961ef6691c74812ff893ed0c28a5232e4ea887e294e33c`. It
solves the two transfer equations directly over exact Q, checks the
Euler/fibre/framing identities and both named stars
`(e,n,G,u,t)=(8,1,0,5,5)` and `(21,-14,4,0,1)`, and rejects reversed Delta
and omitted-leaf mutations. Its output was:

```text
PASS: independent exact transfer/Euler/star spot-check
CONTROLS: reversed Delta and omitted leaf sheets rejected
NON-CLAIM: no covering action, source cap, or topology
```

Neither arithmetic run is evidence for the actual source entrance, covering
action, meridian spheres, or chirality; those points were checked above from
the geometric hypotheses and actual maps.

## First gap, surviving scope, and non-claims

```text
FIRST BAD BRIDGE: none within the frozen conditional scope.

SURVIVING CONDITIONAL SUFFIX:
  all of (2.1)--(2.6), (3.1)--(3.5), (4.1)--(4.5), and (5.1)--(5.4),
  including the actual B=0 source-sphere connected-sum decomposition.

OUTSIDE SCOPE / NEXT GAP:
  for B != 0, determine A_* n-N_* from the same labelled companion edge
  maps, equivalently the actual retained-core linking sum; do not divide by
  B in the fibre case. Separately, prove the marked-cap entrance and the
  supplied two-pair cable recognition for arbitrary special-infinity Keller
  sources.
```

This review does not claim a universal source-to-cap theorem, general cable
recognition, a result for B != 0, deeper iterated cables, higher residue
degree, multiple missing primes, singular normalizations, or JC2. Reopen if
the actual boundary cover/action/frame changes, a retained component is
replaced by degree-only data, or the marked-cap/cable hypotheses are weakened.
