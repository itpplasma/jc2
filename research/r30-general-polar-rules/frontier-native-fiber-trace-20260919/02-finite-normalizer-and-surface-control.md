# Finite-normalizer restriction, a plane-open countercontrol, and cusp accounting

19 September 2026. **AUTHOR-PROOF; independent review pending.**
This packet attacks the whole-surface and reconstruction lanes. It proves
conditional exclusion criteria and a source-specific Euler restriction, not
unrestricted JC2. No historical novelty is asserted for the classical inputs
or their consequences. Initial repository source: main@5899deff; concurrent
Luna assignments through a3cedb1f are preserved.

CLAIM: the finite normalization of a hypothetical noninvertible plane Keller
map cannot have torsion canonical class; give an explicit smooth affine surface
containing A2 that refutes a tempting way to force that torsion; derive an exact
cusp-excess obligation for any finite candidate map on that surface.
INPUTS: Zariski's Main Theorem, divisor theory on normal surfaces, tame
codimension-one ramification, purity, and trivial finite etale covers of C^2.
All source-to-object steps are explicit below. No native-pencil cutoff is used.
FIRST OPEN IMPLICATION: force additional restrictions on the actual finite
normalizer, rather than an arbitrary affine surface containing A2.
CONSUMER: prune whole classes of reverse-reconstruction ansatzes; supply a
stronger countercontrol and a complete finite-map input contract for lane C.

## 1. The finite normalization remembers the missing boundary

For a polynomial Keller pair put A=C[P,Q], B=C[x,y], K=Frac A, L=Frac B.
Let S be the integral closure of A in L and Y=Spec S. Normalization is finite
here. Every element of S is integral over B and belongs to L, so lies in B.
Zariski's Main Theorem identifies X=Spec B=A2 as an OPEN subvariety of Y;
pi:Y->Spec A=A2 is finite. This is the finite normalization, not an arbitrary
projective resolution or a guessed boundary graph.

Let E_1,...,E_s be the missing prime divisors Y minus X. Then

    Cl(Y) = direct_sum_(i=1)^s Z[E_i].                 (1)

For surjectivity, restrict a Weil divisor to the factorial open X, subtract
the divisor of a rational function making that restriction principal, and
retain only its missing components. For injectivity, a rational function whose
divisor is supported on the missing E_i restricts to a unit on A2. It is a
nonzero constant, so all divisor coefficients vanish. Missing codimension-two
points do not alter this argument. In particular these boundary classes are
independent, not merely generators up to an unspecified relation.

At a missing divisor E_i with ramification index e_i over its target divisor,

    div_Y(pi^*(dU wedge dV)) = sum_i (e_i-1) E_i.      (2)

There are no other ramification divisors: pi agrees with the Keller map on X.
At the generic point of E_i this is the usual tame DVR calculation. If h is
a transverse target parameter, h=t^e times a unit; differentiating introduces
exactly e-1, while the residue-field differential is generically nonzero in
characteristic zero. Thus

    [K_Y] = sum_i (e_i-1)[E_i].                       (3)

**Theorem.** If [K_Y] is torsion in Cl(Y), the original Keller pair is a
polynomial automorphism.

Proof. By the free basis (1), (3) is torsion only when every e_i=1. The finite
normal map pi is then unramified at every codimension-one point. Purity of the
branch locus for the regular target makes it finite etale everywhere. Its
connected complex source is a degree-one cover of C^2, so L=K. The birational
quasi-finite plane map is an isomorphism; alternatively apply the retained-sheet
N=1 argument in note 01. This proves the assertion.

### Consequences for proposed constructions

A nontrivial counterexample's finite normalization cannot be globally factorial,
and cannot have torsion canonical class. In particular it cannot be a GLOBAL
complete intersection with trivial dualizing module. A monogenic finite normal
algebra A[T]/(f), f monic, is such a hypersurface and is excluded.

Do NOT replace 'trivial/torsion canonical CLASS' by 'locally Gorenstein',
'locally complete intersection', 'smooth', or 'free as an A-module'. Finite
freeness over the target does not make the dualizing module free as an S-module.
The next explicit surface defeats precisely those substitutions.

This criterion is a conditional geometric gate. Nothing here proves that the
actual normalization S is globally monogenic, a complete intersection, or has
torsion canonical class. Assuming any of these without a source proof merely
moves the JC2 gap into a new premise.

## 2. An explicit affine surface containing A2 with positive canonical boundary

Fix a!=0. Define Y_a in A4_(q,w,r,s) by

    q r = w(w-1),
    q s = (w-1)(r-a),
    w s = r(r-a).                                    (4)

These are the two-by-two minors of the three-by-two matrix with rows
(q,w-1), (w,r), (r-a,s). There is an explicit open embedding

    (x,y) -> (q,w,r,s)
           = (x, 1+xy, y(1+xy), y(y(1+xy)-a)).        (5)

Its complement is the line

    E={q=w=0, r=a}, s arbitrary.                     (6)

Here are proofs of the scheme-theoretic assertions, rather than a drawing of
a candidate graph. On q!=0 recover y=(w-1)/q; on w!=0 recover y=r/w. The two
expressions agree by (4), and all four coordinates are recovered from (5).
The locus q=w=0 forces r=a, so these patches cover exactly Y_a minus E, and
(5) identifies it with the entire affine (x,y)-plane.

The opens D(q), D(w), D(r) cover Y_a: modulo the second equation,

    a = q s - w r + w a + r.

On D(r), solve q=w(w-1)/r. The remaining equation is ws=r(r-a); the other
minor follows from it. This hypersurface is an irreducible smooth surface
on r!=0: its possible singularity would have w=s=0, 2r-a=0, incompatible
with ws=r(r-a) for a!=0. The other two opens are plane opens. They intersect
D(r) densely, so Y_a is reduced, irreducible, smooth and affine. Thus (5)-(6)
are an actual plane-open surface, not a surface missing an unproved smoothness
or normality hypothesis.

The source volume form extends as a rational two-form. On D(r), first compute

    dx wedge dy = (1/r) dw wedge dr.

Using ws=r(r-a), near E one obtains

    dx wedge dy = w/[r(2r-a)] dw wedge ds.            (7)

At E, r=a and the denominator is a nonzero unit. It has a simple zero on E,
and it has no zero or pole on the embedded A2. Therefore

    K_(Y_a)=E,       Cl(Y_a)=Z[E].                   (8)

The second equality follows from the same elementary divisor argument as (1).
This is a genuine NON-TORSION positive canonical boundary on a smooth affine
surface containing A2. It refutes a blanket inference from 'plane-open affine
surface' to nonpositive or torsion canonical boundary.

Y_a has NOT been supplied with a finite map to A2 that is etale on the open
plane. It is not a counterexample to JC2. Its role is to isolate what such a
map still has to add. A local or graph-only argument must survive this control.

## 3. The exact finite-map obligation on this stronger control

Suppose pi:Y_a->A2 is finite and its restriction to (5) is a Keller map of
constant Jacobian kappa!=0. Equation (7) forces the ramification divisor to be
EXACTLY the smooth reduced line E. This supplies the following necessary data.

### 3.1 The boundary normalizes its image without an extra covering degree

The restriction E->D=pi(E) is finite. Its normalization D^nu is A1: its function
field is rational by Luroth as a subfield of C(E)=C(s), and its units inject into
C[s]^*=C*. A smooth affine rational curve with only constant units has precisely
one missing point on P1. Factor E->D through D^nu.

We claim E->D^nu is unramified. At a point of E the map differential has rank
one, because a rank-zero differential makes its determinant vanish to order at
least two, whereas the ramification divisor is smooth and reduced. Choose
local source/target coordinates so pi=(u,g(u,v)), with g_v defining E.
If g_vv!=0, E is a graph over u and the restriction is immersed. Otherwise
smoothness gives g_uv!=0. Write E as u=phi(v); then phi'(0)=0, and along E

    d(g|E)/d(u|E) = g_u|E,
    d(g_u|E)/dv at 0 = g_uv !=0.

The slope is a rational function on the image curve. If E->D^nu had local
ramification m>1, its regular pullback minus its value would have order at least
m, contradicting the displayed order one. Finite maps cannot contract E, so
the slope identity is interpreted on the nonconstant image branch. Thus the
finite map E=A1->D^nu=A1 is unramified, and has degree one in characteristic
zero. All possible self-identifications of D are retained; they do not make
this normalization map a multi-sheeted cover.

### 3.2 Exact Euler/cusp-excess formula

Let N be the degree of pi, and let mu_p be its local mapping degree at p in E.
Generically mu_p=2. Only finitely many p have mu_p>2. The finite map is flat
between the smooth surfaces, so at every target point the sum of local degrees
is N. Euler integration of the finite fibers gives

    chi_c(Y_a)
      = N - integral_E (mu_p-1) d chi_c
      = N - 1 - sum_(p in E)(mu_p-2).

No correction is lost when several E-points map to the same target point:
their contributions are added BEFORE Euler integration. Since Y_a is the disjoint
union of A2 and A1, chi_c(Y_a)=2, and therefore

    N = 3 + sum_(p in E)(mu_p-2).                    (9)

This is an exact whole-SURFACE necessary restriction, not the earlier
single-fiber Riemann-Hurwitz budget. In particular a degree-N reconstruction
needs exactly N-3 units of cusp/local-degree excess along E.

For calibration, the actual finite plane maps

    (u,v) -> (u, u v - v^(k+1)/(k+1)), k>=1,

have smooth reduced critical curve u=v^k, one exceptional local degree k+1
for k>1, degree N=k+1 and chi_c(source)=1. The same formula correctly gives
1=(k+1)-1-(k-1). These maps are NOT Keller maps. The extra unit in (9) is
supplied by the actual surface Y_a, rather than local ramification alone.

### 3.3 A pure-fold reconstruction is impossible

If all mu_p=2, (9) gives N=3. No two points of E can have the same image,
since each would contribute local degree two, exceeding N. With no cusps,
D is consequently a smooth embedded A1. By Abhyankar-Moh-Suzuki, a target
polynomial automorphism carries D to a line. The complement has fundamental
group Z. Its connected degree-three etale cover would have transitive cyclic
monodromy, whereas a meridian of D acts by one transposition and one fixed
sheet. This is not transitive, a contradiction.

Thus any finite Keller reconstruction on Y_a must have cusp excess at least
one and N>=4. This does NOT exclude the cusp-bearing higher-degree possibilities,
and this note does not claim that every actual Keller normalization is Y_a.

## 4. Source-fidelity and the remaining discovery

The torsion-canonical criterion is uniform but conditional on an exact property
of the FINITE normalization. Surface (4) shows why a general affine-plane-open
argument cannot supply that property. Equation (9) and the pure-fold exclusion
are proved restrictions on this particular reconstruction class, not on every
possible boundary graph.

To reopen a full proof, one needs a constraint using the finite target algebra,
not just X=A2 inside Y, or a contradiction for all possible higher-degree
cusp-bearing maps on a class proved to cover the actual normalization. The
present packet supplies no such source classification and no polynomial
counterexample. It gives explicit falsifiers and precise missing hypotheses,
so Luna need not spend a new campaign on an invalid canonical-sign shortcut.

Primary background checked in this run:
- Stacks Project, Zariski's Main Theorem, tag 05K0:
  https://stacks.math.columbia.edu/tag/05K0
- Stacks Project, purity of branch locus, tag 0BMB:
  https://stacks.math.columbia.edu/tag/0BMB
- A. Borisov, arXiv:0912.4803, Propositions 1/5 and Section 3, for the related
  resolved boundary-class and canonical/ramification framework; those labels
  are not silently identified with the affine finite normalization here:
  https://arxiv.org/html/0912.4803

check_surface_component.py checks original embedding equations, patch identities,
a nonzero boundary Jacobian minor, canonical coefficient, four complete singular-
locus ideals, and nine finite local-map calibrations. These checks corroborate
but do not prove the general geometric arguments. Independent review is pending;
full repository gate could not run in the partial checkout. No existing frozen
claim is promoted by this packet.
