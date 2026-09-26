# Finite multidisk capacity: a genuine common-source discriminator

AUTHOR-LEVEL proof candidate; independent review required. 26 September 2026.
Consumer `W16_SCOPE_ASSEMBLY`; DISCOVER, one mechanism, no row-prefix extension.
Frozen base `8d79d4c75b1371c08145689836c485408e20c8ab`.
Exact input hashes/snapshots: `input-hashes.json`; results: `provenance.json`.
No shared graph, queue, rules, scripts, commits, pushes, subagents, or hosts changed.

## Frontier and source adapter

Terminal conditional: one unchanged Source(P,Q), all actual marked charts,
and a positive-weight nonpositive-capacity certificate imply contradiction.
This does not require Source => r>=2, nor assert that r>=2 produces that certificate.
The immutable single-orbit candidate is an input under review, not a promoted fact;
the proof below independently supplies its capacity and transcendence-degree steps.

Keep S=C[x,Y], R=C[P,Q], and the complete actual prime list M_i. In the reviewed
common x-frame each whole chart is x=u_i^(-q_i),
Y=u_i^(n_i)(c_i-beta_i(u_i^-1)), n_i=q_i+e_i. Put m=lcm_i(q_i),
K=C((t)), ord(t)=1, x=t^(-m), u_i=t^(m/q_i). The common source-cover field
is C(t,Y), with C(x,Y) embedded by this formula; it is not the source field.
The map back to chart i on the common punctured source cover is
c_i=t^(-mn_i/q_i)Y+beta_i(t^(-m/q_i)); its field degree is m/q_i.
For each deck label zeta in mu_(q_i), retain the marked disk v=(i,zeta):

    a_v=-sum_k b_(i,k) zeta^(n_i-k)t^((m/q_i)(n_i-k)),
    N_v=mn_i/q_i>0,  G_v(F)=ord_t F(t^-m,a_v+t^N_v Z).

Z is an independent residue variable. Substituting zeta*u_i and rescaling c_i
by a nonzero constant proves G_v(F)>=0 for every unchanged source polynomial
regular in chart i. All labels, stabilizers, endpoint hypotheses and original
maps remain attached; conjugates are not extra actual primes. Coincident disks
may be aggregated numerically by summing weights, without deleting their marks.
Because all expressions are Laurent polynomials, G_v(F)>=0 is exactly absence
of negative t powers. Thus the common literal intersection equals
I={F in S: G_v(F)>=0 for all v}, not merely an intersection of cover fields.

## Exact finite contact-tree theorem (including unequal radii)

Take any finite nonempty marked disk list with Laurent centers, integer N_v>0,
and positive real weights w_v summing to one. Extend ord to an algebraic closure
of K, write d_jv=ord(a_j-a_v), ord(0)=infinity, and define

    M_jv=min(d_jv,N_v),  H_w(r)=sum_v w_v min(ord(r-a_v),N_v).
    C(w)=max_r H_w(r)=max_j sum_v w_v M_jv.                 (1)

Proof: choose j maximizing T=ord(r-a_j). If d_jv<T, then ord(r-a_v)=d_jv.
If d_jv>=T, maximality gives ord(r-a_v)<=T<=d_jv. Hence every capped contact
of r is at most the corresponding capped contact of a_j. The case r=a_j is
immediate. This proves the upper bound; choosing a maximizing center attains it.
The finite matrix records exactly the center branchings and disk cutoffs of
the contact tree; no separation, equal-radius, or distinct-center premise occurs.

For positive weights, equality in (1) at r holds exactly when a nearest center
j has maximal row sum and all its capped contacts equal those of r. In
particular ord(r-a_j)>=N_j is necessary, but alone need not be sufficient when
another, smaller disk nests inside it. This avoids the disjoint-disk shortcut.
If D_j is contained in D_i, i.e. N_j>=N_i and d_ij>=N_i, then each root's
capped contact for i is <= that for j, so G_i(F)<=G_j(F). Nonnegativity on
the larger disk implies it on the smaller disk. The smaller disk constraint
is redundant; its radius must still be used if it carries positive weight.

Let nonzero F in I have Y-degree D>0 and A=deg_x(lc_Y F). Factoring over the
valued algebraic closure, with roots r_l counted with multiplicity, gives

    G_v(F)=-m A+sum_(l=1)^D min(ord(r_l-a_v),N_v).
    0<=sum_v w_v G_v(F)<=-m A+D C(w), hence m A<=D C(w).     (2)

Gauss multiplicativity is exact, including equal contacts: Z prevents residue
cancellation in a linear factor. The leading coefficient has value exactly -mA.
Equality in (2) forces every G_v(F)=0 and every root to maximize H_w; these
conditions are also sufficient. Positivity of all weights is used here.

If C(w)<0, (2) excludes D>0. A polynomial in x alone has value -m deg_x,
so I=C. If C(w)=0, (2) forces A=0 for D>0; the preceding weighted sum is
zero, hence every G_v(F)=0. Constants have the same property. For each v,
reduction at t=0 therefore defines an injective C-algebra map I -> C[Z].
Consequently trdeg_C Frac(I)<=1, including the equality case. Independent
P,Q cannot lie in I; J(P,Q) in C* implies independence in characteristic zero.
Thus any actual source requires C(w)>0 for every positive weight vector.

For one orbit with m=q and uniform weights, the distinct centers are transitive,
have common N=n, and pairwise contacts n-K_jv. The candidate's descending
support gcds g_0=q, g_l=gcd(g_(l-1),n-k_l) give
C(w)=n-(1/q)sum_l k_l(g_(l-1)-g_l)=B_beta/q. Duplicate deck labels give the
same average. For a larger common m, this value scales by m/q. At equality,
disjointness and transitive deck action give the candidate's s|D refinement.

## Two-orbit discriminator and exact controls

For two transitive orbits of individual capacities c_1,c_2>0, suppose every
cross-orbit contact is the same h<min(c_1,c_2). Uniform weights within each
orbit and total masses lambda,1-lambda give
C=max(lambda*c_1+(1-lambda)*h, lambda*h+(1-lambda)*c_2).
The optimum occurs at lambda=(c_2-h)/(c_1+c_2-2h), with

    C_min=(c_1*c_2-h^2)/(c_1+c_2-2h).                       (3)

Deck averaging cannot increase (1), since it is convex and deck-invariant,
so this is also the optimum over all weights for these two orbits.
For h<0, the sharp nonpositive threshold is h^2>=c_1*c_2.

Take two marked abstract chart orbits q_1=q_2=2, e_1=e_2=1, n_1=n_2=3,
beta_1=w^2, beta_2=w^2+w^(3+2d), with d=0,1,2. The second is the first
with source expression Y replaced by Y+x^d; these are two requirements on
the SAME F(x,Y), not independently transformed outputs. Both have b_e=0,
nonempty interior support and g=1. Their source valuations are distinct:
Y has value 1 on the first and -2d on the second (value 0 when d=0).
No actual normalizer, missing-prime realization, or Keller pair is claimed.

With m=2 the four centers are -t,+t,-t^(-2d)-t,-t^(-2d)+t, all N=3.
Each orbit has internal contact 1 and capacity 2, equivalently B_beta=4.
All cross contacts are -2d. Uniform four-point weights give the matrix

    M = [[3,1,-2d,-2d], [1,3,-2d,-2d],
         [-2d,-2d,3,1], [-2d,-2d,1,3]],   C=1-d.          (4)

Every column has mean 1-d, so max_j(Mw)_j>=1-d for ANY weights; uniform
weights attain it. Thus these are exact optima, not just trial certificates.
Each single-chart intersection has transcendence degree two: it contains
z_i=Y+delta_(i,2)*x^d and K_i=x^2*z_i^2-x, whose pullbacks are
z_i=-t+t^3 Z and K_i=-2Z+t^2 Z^2. The pair is algebraically independent
because K_i is a nonconstant polynomial in x over C(z_i).

At d=1, define H=Y^2(Y+x)^2-x. In either representative chart set
B=-1+t^2 Z. The two pullbacks of H are exactly

    -2Z+t^2 Z^2 +/- 2t B^3+t^4 B^4.                      (5)

They are regular, with reduction -2Z. The C=0 injection I -> C[Z] from the
theorem is therefore surjective on C[H]. For any F in I, choose p with
p(-2Z)=red(F); injectivity gives F=p(H). Hence **I=C[H]**, trdeg=1.
The compatible pair H^2,H^3 has J=0; it is not a Keller control.
At d=2, C=-1 and **I=C** although both individual orbit capacities remain 2.
This is a strict multi-orbit strengthening, not an intersection of already
excluded single-orbit cases. Neither example needs actual-source realization
to exclude an actual source IF its marked tuple satisfies these conditions.

Hostile positive mutation d=0 has minimum capacity 1, and its common I contains
Y and L=x*Y^2*(Y+1)^2, with nonzero Jacobian -Y^2*(Y+1)^2. Thus trdeg(I)=2.
It defeats the assertion that two distinct admissible-shaped chart orbits
alone force nonpositive capacity. It does not defeat a still-unproved theorem
using actual-source geometry and the SAME pair's constant nonzero Jacobian.

## Fresh capsule, verification and exact remaining producer

Consumer: W16_SCOPE_ASSEMBLY. Premise -> consequence: admitted SAME-source full
chart system + positive weights with Mw<=0 -> trdeg(I)<=1 -> no nonzero-J pair.
Strict Mw<0 in every row gives I=C. Formula (1) is sharp; (2) need not be
attained by source polynomials for arbitrary tuples. No converse is asserted.
First named test: `TWO_ORBIT_SEPARATION`, compute c_1,c_2,h in one frozen
actual common frame and test h<0, h^2>=c_1*c_2; if contacts differ, use (1).
Never normalize away an invariant tail separately at different primes: that
would destroy the relative x^d displacement responsible for (4).

Exact unresolved producer: from Source(P,Q) AND r>=2, derive for its complete
marked list a positive rational vector w, sum w=1, satisfying
sum_v w_v min(ord(a_j-a_v),N_v)<=0 for EVERY center j, or a separately stated
source subcase implying this finite system. No such universal implication is
proved here. The d=0 control rules out deriving it from these chart conditions
alone. The next source input must constrain joint inter-prime contacts; a
prime-count producer, another single-orbit estimate, or a finite row prefix
does not supply that missing implication. Source => r>=2 is not a prerequisite
for this explicitly conditional branch. Singleton and positive-capacity
multi-prime cases remain open; no controller promotion is requested.

`oracle.py` uses exact QQ arithmetic and direct Laurent substitutions, not the
contact theorem, to verify (5), separate-ring independence, the d=0 positive
control, and ALL negative coefficients for x-degree<=4,Y-degree<=8. Those
finite kernels are compared to span{1,H,H^2} at d=1 and constants at d=2.
It also tests unequal-radius nested/duplicate disks and a non-source cover
mutation. This is bounded falsification evidence, not the all-degree proof;
the universal arguments are (1)--(2) and the injective reduction above.
No saturation or localization is used in the finite source-polynomial kernels.
Fresh independent Luna review, with this exact base and patch digest, remains
required before mathematical promotion; this bounded worker launches none.
