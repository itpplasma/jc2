# Branchwise marked-cover transport and complete pure-power unions

21 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: UNION-CORE/contact-transport-b6921e3d-astra, GPT-6 Astra Pro.
Source pin: b6921e3d2039811dd4793337da20a3846db383b6.
Refreshed dependencies through 9b6a7afad7a1565c41ef05b4c51c575176ecb6ab.

## EXACT TARGET

Let F:A2_source -> A2_target be an ACTUAL polynomial Keller map of original
field degree mu>1, with complete reduced nonproper divisor D=union C_i.
Suppose its actual finite birational component normalizations, in ONE
common target coordinate system, can be written

    C_i: x=a_i+t^r_i, y=q_i(t),      r_i>=1, q_i in C[t].    (1)

A normalization of the form a_i+alpha_i(t-b_i)^r_i is reduced to (1) by an
invertible affine change of its normalization parameter. This is not a
change of the polynomial source. A common target automorphism is allowed
only with its actual polynomial inverse and transported source supplied.
No assertion constructs (1) for arbitrary nonproper divisors.

For every zeta with zeta^r_i=1 define the FINITE Puiseux polynomial part

    L_i,zeta(x) = [q_i(zeta*(x-a_i)^(1/r_i))]_(exponents >=0). (2)

Assume

    L_i,zeta != L_j,eta    for every i!=j and all zeta,eta.   (PP)

THEOREM. No complete D satisfying (1) and (PP) occurs for such an F.
All finite mutual contacts, collisions of intrinsic singularities,
intrinsic multibranch points, incidence cycles and arbitrary complex
coefficients are allowed. There is no sheet-degree bound, real-form
assumption, or fixed-disjoint-cluster assumption on the ORIGINAL D.

The consumer is the actual-source ledger of C/287--288 and its elementary
fixed-set union bound, composed with C/305's independently reviewed
separated-cluster generation. The new source-to-model map is constructed
below. It transports the ORIGINAL finite marked covering on the SAME
mu-element carrier. It does not assume a new polynomial Keller source,
apply Euler characteristic to a quotient action, or assign new defects
independently. This is a stronger source obstruction, not a claim that
arbitrary original local groups already generate in any whisker frame.

COROLLARY. Every finite reduced union of distinct curves

    (x,y)=(a_i+t^r_i, b_i+gamma_i*t^s_i),
    gamma_i!=0, 1<=r_i<s_i, gcd(r_i,s_i)=1,                 (3)

is excluded as a COMPLETE nonproper divisor of every mu>1 Keller map.
All complex centres/scales and all finite contacts in (3) are included.
The same conclusion holds after the invertible normalization rescalings
and common target transports just specified.

## FIRST UNSUPPORTED BRIDGE

The old separated-disk proof does not license moving the original curves
through a contact wall or changing their infinity contact. This proof
supplies source-faithful transport through FINITE contact walls using
C/126's distinguished-branch local orbit assertion. Condition (PP) supplies
the separately proved properness at infinity. Neither condition is
replaced by ordinary normal generation or an unbased contact graph.

The load-bearing new argument is the gluing of branch-only local covers
with the unchanged exterior cover, including the retained labels and the
sum of local defects. It is AUTHOR-PROOF, not independently reviewed.

## 1. Actual source data, including phantom retained cycles

Keep the actual finite normalization pi:Y->A2 of the target ring in the
source function field, its specified open X=A2_source, every missing
prime, and the original connected covering over A2 minus D. Its carrier
Omega has cardinality mu. C/126 is used only with the full actual-source
normalization/boundary hypotheses supplying it; none is dropped.

For a small ball B at a finite singular point p, write beta for an
ANALYTIC branch of D, not a transverse-slice puncture. The local cover
orbits correspond to points of the normal fibre. An actual retained point
gives a singleton on which every branch test is retained. Each missing
orbit O has one distinguished branch beta(O), and the meridians of ALL
other branches, with their normal closures in the LOCAL group, act
trivially on O. Their retained sets contain O. This is exactly C/126.

For the distinguished branch put

    m_O = |O minus R_beta(O)| > 0,
    delta_O = |R_beta(O) intersect O| = |O|-m_O >=0.        (4)

The second number need not vanish: retained primes over the SAME singular
branch can meet a missing prime. They contribute meridian-fixed cycles
inside a nontrivial local orbit. This possibility is retained, not erased.
For one analytic branch define delta_beta=sum_(O assigned beta) delta_O.
The sum of m_O over those orbits is the actual missing generic degree e_i
of its global component. Hence, writing n_p for the actual source-point
count and b_i,p for the number of branches of C_i at p,

    Delta_p = mu - sum_i b_i,p*e_i - n_p
            = sum_(beta at p) delta_beta.                 (5)

This is just the partition of Omega into retained singleton orbits and
missing orbits; it assumes neither immersion nor coprimality of local
indices. For a smooth distinguished branch the single-branch group is Z.
Every transitive orbit is one meridian cycle. An orbit marked missing has
no retained member, so delta_beta=0 there, including a missing 1-cycle.

The original source, not any later model, provides

    e_i>0,  sum_i e_i + sum_p Delta_p = mu-1.               (6)

Here the finite sum contains every singular value and any additional
exceptional marked points. Smooth additions have zero defect. Statements
(5) and (6) are kept separate: (5) transports locally, while (6) is first
proved only for the original source by reviewed C/287--288.

## 2. The local single-branch factorization

The inclusion B minus D -> B minus beta is pi1-surjective, with kernel
the normal closure of meridians of the other branches. Indeed paths in
the smooth real four-manifold B minus beta can be perturbed to avoid the
other complex curves. A nullhomotopy can be made transverse to their
smooth loci and disjoint from their finite singular loci. Removing small
disks at the finitely many transverse intersections expresses its boundary
as a product of conjugate meridians. This proves both assertions.

Therefore the action on a missing O factors through pi1(B minus beta(O)).
This factored action is still transitive. It determines a connected finite
cover of the SINGLE-BRANCH complement, with the original retained/missing
marking of meridian cycles. Nothing here forces that branch group or its
image to be abelian. A singular branch can retain a nonabelian orbit action.
A retained singleton instead extends as the identity cover of all of B.

## 3. Local transport under component translations

Move the global components by small independent vertical translations:

    C_i,v = C_i+(0,v_i).                                  (7)

Choose disjoint small balls around all original singular values, with
transverse boundaries and no additional singularities. Inside each ball,
each original analytic branch is translated with its own global component.
Several branches of the same component move together. Their intrinsic
germs do not smooth or change type. Different branches can cease meeting
at the old point and meet in several new points. This includes cusp-on-
cusp, cusp-on-smooth-branch and arbitrarily high smooth-contact collisions.

For each distinguished branch beta, translation supplies an isotopy of
its one-branch pair. Work with a collar of the ball boundary and adjust
this isotopy to the common boundary isotopy of the whole translated link.
Here is the relative compatibility: both isotopies track the same labelled
branch link; their difference is an isotopy of the boundary preserving
that link. Extend this difference through a boundary collar, tapering to
the identity in the interior and preserving the branch collar. Composing
makes the one-branch isotopy agree with the chosen full-link isotopy on
the overlap. It need not preserve the OTHER branches in the interior;
those branches act trivially on this orbit and will be removed by pullback.

Transport the factored one-branch cover and its meridian-cycle markings
by this isotopy. Pull it back along

    B minus D_v -> B minus beta_v.                        (8)

The inclusion in (8) remains pi1-surjective by the same path argument, so
the orbit cover remains connected. The boundary restriction is the
original orbit cover transported by the common full-link isotopy.
Take the disjoint union over the original missing O and the original
retained singleton covers. This constructs the required marked covering
of B minus D_v, with its boundary identification. No hypothetical new
finite-map coordinates or independently chosen permutations enter.

On each translated intrinsic singular branch the orbit, distinguished
meridian and retained-cycle marking are unchanged. Thus every delta_O
in (4) is unchanged there. At all newly separated or created contacts
where that branch is smooth, its cover is a union of cyclic meridian
covers; marked retained cycles are singletons, marked missing cycles
remain missing, and its extra defect is zero. Other branches are inert
on that piece. Formula (5) therefore proves

    sum_(new p in B) Delta_p,v = Delta_p,0.                 (9)

This proves defect conservation even when multiple intrinsic branches or
multiple original singular components met at the same point. Missing
1-cycles and retained cycles colliding with missing ones have not been
confused. The generic missing degree e_i and every normal-cycle length
are preserved. Source residue degrees and sheet labels are not replaced
by projection degrees.

## 4. Gluing, transitivity, and the original ledger

Suppose, for the moment, that outside those balls the component motion is
a proper ambient isotopy, including the tails at infinity. Transport the
original exterior covering by that isotopy. On each boundary collar its
restriction is exactly the covering to which the pieces in section 3
were matched. Glue using those actual covering isomorphisms. This is the
usual local gluing of finite covering spaces, not a claimed isomorphism
of the two complement fundamental groups. Choose the exterior basepoint
and its fibre identification once. The carrier remains the original
Omega; all newly defined actions refer to that single identification.

Connectivity is preserved. One way to see this is the incidence graph
whose vertices are connected exterior-cover pieces and the original
local orbit covers, with edges the connected boundary-cover pieces.
The exterior and boundary pieces are unchanged. Each old local orbit
cover remains connected by (8). Their attachments are the same chosen
boundary isomorphisms, so the graph is unchanged and remains connected.
Equivalently local conical boundary representatives already generate each
old local orbit. Thus the new global sheet action is transitive on mu
sheets, not on an invented quotient or a smaller sheet set.

The retained-cycle labels glue too: on the overlap they came from the
same original labelled normal-tube covering, and the local construction
changes no labelled meridian cycle. For every new finite point define

    A_p,v = Fix(local image) intersect intersection_(branches) R_beta,v.

This is a DERIVED finite set in the transported covering. We do not call
it a fibre of an unproved polynomial Keller map. The local construction
makes its complement count exactly

    |Omega minus A_p,v| = sum_i b_i,p,v*e_i + Delta_p,v,
    Delta_p,v>=0.                                        (10)

By (9), and unchanged intrinsic data outside the chosen balls, the total
Delta sum is the original total. Consequently (6) gives

    sum_i e_i + sum_p Delta_p,v = mu-1.                    (11)

This is an explicitly transported invariant from the original source,
not a second application of plane-source Euler to an unknown surface.
The union-bound proof in C/288 is purely finite-set algebra once (10)--
(11) and based generation hold; it therefore applies to this constructed
marked cover. There is no need to claim algebraicity or polynomial-plane
identification of a deformed source.

All connectors for a new local group also transport its new A_p,v. A later
independent conjugation is forbidden. Ordinary isotopy transports both
together, while section 3 uses the specified common boundary maps. This
is the explicit source-to-model contract needed for this application.

## 5. A finite condition controlling the infinity motion

Write q_i(t)=sum_l q_i,l*t^l. In a ramified x-coordinate, (2) is exactly

    L_i,zeta = sum_l sum_(j=0)^floor(l/r_i)
      q_i,l*zeta^l*binom(l/r_i,j)*(-a_i)^j*x^(l/r_i-j).     (12)

The formula has finitely many terms. Its constant term B_i is independent
of zeta, because only l divisible by r_i contributes to that term. Write
L_i,zeta=A_i,zeta+B_i, where A has only positive exponents.
Under (7) the positive A are fixed and B_i becomes B_i+v_i. Therefore the
allowed parameter space for (PP) is

    V = C^h minus the hyperplanes
        B_i+v_i=B_j+v_j whenever A_i,zeta=A_j,eta
        for some zeta,eta and i!=j.                       (13)

It contains v=0 by hypothesis and is a nonempty connected complex open
set. No statement identifies one transverse slice puncture with an
analytic branch at a finite singularity; (12) is only infinity bookkeeping.

Along a compact path in V, distinct roots on different components have
either a fixed nonzero positive-power leading difference at infinity, or
a nonzero constant leading difference uniformly bounded away from zero.
Their negative-power tails tend to zero uniformly along that path.
Distinct roots on one component also stay separated at infinity. To check
the latter directly, q_i(zeta*t)-q_i(eta*t) is a nonconstant polynomial
for zeta!=eta: otherwise their constant terms cancel and it is zero,
contradicting finite birationality of (t^r_i,q_i(t)). Thus its leading
positive power is nonzero. The normalization shifts x-a_i change no
conclusion. All pairwise root distances on the tails therefore have a
uniform positive lower bound for sufficiently large |x|.

It follows explicitly that the tails admit proper ambient isotopy under
(7). Around each labelled component tail choose disjoint small tubular
neighbourhoods in the fibres and a smooth cutoff equal to one on that
tail. Give it vertical velocity dot(v_i). The supports for different tails
are disjoint; monodromy merely permutes roots belonging to the same global
component and the velocity is identical on them. These vector fields fit
together, are bounded on a compact parameter interval, and hence have
complete flows there. This tracks the components by their literal vertical
translations and prevents finite contacts from entering from infinity.
This is stronger information than just a count of infinity branches.

## 6. From an arbitrary allowed contact configuration to separated cores

There is a nonempty Zariski open subset U of V where all mutual contacts
are transverse double points and avoid every intrinsic singular point.
The individual components and all their intrinsic singularities remain
unchanged up to translation. Here is a direct finiteness argument for the
exceptional parameters. On each pairwise normalization fibre product
p_i(t)=p_j(u), the vertical difference q_i(t)-q_j(u) is algebraic. Its
nonconstant branches have only finitely many critical values after
compactification; constant branches merely forbid one equality of vertical
translations. Contacts with fixed intrinsic singularities forbid finitely
many pairwise differences as p_j is finite. Triple incidences impose a
proper algebraic condition on two independent translation differences.
Generic choices therefore give only the asserted nodes. Standard
elimination, or these finitely many algebraic incidences and their closures,
gives a proper algebraic exceptional set. Its complement is path connected
over C: generic polygonal complex-line paths avoid a proper algebraic
subset by detouring around finitely many points on each line.

Choose v' in U arbitrarily close to 0. Uniform tail separation and
compactness put all changing finite contacts in the balls of section 3;
outside the balls the smooth labelled strata and the tails have a proper
isotopy. Thus sections 3--4 transport the original marked action and ledger
to D_v'. This step is the one that treats original cusp collisions,
multibranch incidence cycles and arbitrary contact multiplicities.

Choose v'' in U with the centres q_i(0)+v_i'' very far apart. Such choices
exist in an open region of C^h and can avoid the proper exceptional set.
Connect v' to v'' in U. On this path the intrinsic germs and all transverse
nodes move without changing type. Compact-stratum isotopy extension, with
literal translations near intrinsic germs and node coordinates at moving
crossings, combines with the explicit tail vector fields of section 5.
It transports the entire marked covering, its carrier, and (11). This
ordinary isotopy changes neither any defect nor transitivity.

For completeness the separated endpoint has an explicit numerical choice.
Take R>max|a_i|, T_i with T_i^r_i>R+|a_i|, and
M_i=sum_(l>=1)|q_i,l|*T_i^l. Choose rho_i>M_i and v'' with

    |q_i(0)+v_i''-q_j(0)-v_j''|>rho_i+rho_j.                (14)

Every colour-i puncture over |x|<=R lies in its fixed disk of radius rho_i,
and these disks are disjoint. Each whole colour cluster collapses at
Y_i=(a_i,q_i(0)+v_i''). The normalization has one point over x=a_i,
so Y_i is unibranch on C_i and on no other component.

C/305's geometric construction now applies literally to D_v'': take a
regular fibre, exterior tree stems to the disjoint disks, and move each
whole punctured-disk group by boundary-fixed isotopy to its local group
at Y_i. The monic affine fibre-surjectivity argument then proves that
these based local groups K_i generate pi1(A2 minus D_v''). Both the
local groups and their derived retained sets use those SAME connectors.
This invokes only C/305's geometric generation, not a nonexistent
polynomial source at v''.

## 7. The source contradiction and why no repetition is unpaid

Let A_i be (10) at the selected Y_i using the just-constructed connectors.
Every K_i fixes A_i pointwise. The selected branch occurrence count is
exactly one for every component. Equations (10)--(11) imply

    sum_i |Omega minus A_i|
      =sum_i e_i+sum_i Delta_Y_i,v'' <= mu-1.              (15)

Thus the A_i have a common sheet. The generated action fixes it, although
section 4 preserved transitivity of the original mu-sheet covering. This
contradicts mu>1 and proves the theorem.

The original contact graph was not declared a forest. Its repeated
incidences and all its intrinsic branch defects were included in (5),
then redistributed by the actual branch-cover construction (9). There is
no extra defect slack in the immersed case: every delta_O is then zero
before AND after transport. What changes is the actual derived core
configuration, not the source ledger. No original e_i is chosen freely
and no missing source branch or infinity contact is discarded.

## 8. Proof of the all-translated-monomial corollary

For (3) write theta_i=s_i/r_i>1. Its infinity roots are

    b_i+gamma_i*zeta^s_i*(x-a_i)^theta_i.

Compare one branch from each of two distinct components. Unequal theta
or unequal leading coefficients give a positive-power leading difference.
If theta and the leading coefficient agree, reducedness of s_i/r_i
implies the same r,s. If a_i!=a_j, the next leading difference is

    -theta*gamma_i*zeta^s*(a_i-a_j)*x^(theta-1),

which again has positive exponent. If the a_i also agree, the difference
is b_i-b_j. A zero difference in this last case would make the two
monic equations identical, contrary to distinct reduced components.
Hence every pair has a nonzero nonnegative polynomial-part difference.
Condition (PP) is automatic and the theorem applies. This covers all
finite contact configurations, not only generic centres or nodes.

## 9. Decisive controls and exact stopping boundary

(1) Contact transport cannot be inferred from an arbitrary boundary
representation. For the two smooth tangent branches y=0 and y=x^3,
meridians a=(12), b=(23) satisfy (ab)^3=(ba)^3 in S3 but have nonabelian
image. A generic small translation splits the contact into three nodes.
The local complement then has abelian group Z^2, so that representation
cannot extend with its boundary action unchanged. It fails the
source's distinguished-branch factorization: both branch normals act
nontrivially on the same orbit. This is not a Keller counterexample.

(2) The branchwise positive local model is the disjoint union of an
identity sheet, a cubic-root cover (s,t)->(s,t^3+s*t) with its critical
prime removed, and a double cover of a different smooth branch with its
ramification prime removed. The degrees are 1+3+2=6. The cusp orbit has
a retained meridian-fixed sheet meeting its missing prime, so delta=1;
the smooth missing orbit has delta=0. Separating the branch centres
preserves e_cusp=e_smooth=2 and the TOTAL defect 1. It does not set the
phantom retained contribution to zero. This is a literal local model,
not a connected polynomial-plane source.

(3) Infinity cannot be ignored. For C0=(t^3,t^2) and
C1,v=(1+u^3,u^2+v), the two branches with matching leading roots have
the same polynomial part x^(2/3) at v=0 and a first negative difference.
Substitution into the second equation gives

    (t^2-v)^3-(t^3-1)^2
      =-3v*t^4+2t^3+3v^2*t^2-v^3-1.

Its degree jumps from 3 to 4 when v leaves zero: a contact comes from
infinity. Our transport theorem does not apply at v=0 in this frame.
The existence of another exclusion for that small pair does not repair
this invalid deformation. The nongraph negative-contact family in
01-negative-contact-radial-pair.md supplies a genuinely different,
source-faithful corridor beyond this infinity wall.

(4) Independent conjugation can change a generating S3 pair (12),(23)
into two copies of (12). Nothing in this packet allows such a change
without transporting the same labelled covering and fixed sets.

Residual: arbitrary components need not have a common pure-power
projection (1). Even when they do, some intercomponent polynomial parts
can agree exactly, giving negative-exponent contact at infinity. No
universal splitting or source-forcing theorem for those tied blocks is
proved here. The original universal union frontier and unrestricted JC2
remain OPEN; all four unrestricted inverse identities are not claimed.

## Sources and review contract

Logical repository inputs read at exact scope:
C/126 review blob ee7313cd1d7a4da094d91d0278128519ec0edad7;
C/288 review blob db6f86eafde5aef79f1e3ad05f3a415339578f3e;
C/305 review blob 11c3efea7acb7e63ef433f4b04ace96fca071160;
C/305 author source blob a42ba1435fa8ecef0c3742610f771223c2cbaf45.
The original source/boundary prerequisites of those reviewed results
remain mandatory. Their statements are not imported at a wider scope.

Related primary source inspected: W. Neumann and P. Norbury, The Orevkov
invariant of an affine plane curve, arXiv:math/0110286v1, Definition 2,
Theorem 1 and section 3 (pages 2,4--5). It proves invariance of a quotient
under local-component-preserving proper deformations. We do NOT import
it as a theorem about the whole group or replace a singular branch orbit
by its abelianization; sections 2--4 above give the source-specific
nonabelian orbit construction required here. Novelty is UNRESOLVED.

The independent reviewer must reconstruct the relative boundary matching,
cover gluing/transitivity, retained-cycle transport and defect identity,
proper infinity isotopy, generic parameter connectivity, and composition
with C/305 in the derived common frame. Exact arithmetic checks do not
certify any of these topological/source interfaces. No self-review or
authoritative parent promotion is made.
