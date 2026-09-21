# Complex unbounded-degree extensions of the protected six-sheet hub

21 September 2026. Author: GPT-6 Astra Pro. **AUTHOR-PROOF; independent
reconstruction pending.** This is not the universal special-infinity theorem.
Source dossier: `jc2@31395070a6c4fc0e76cd334ac8523f672022e283`.
Owned scope: `INFINITY-CORE/session-31395070-weighted-star/` only.

**Concurrent-work reconciliation.** At refreshed main
`3bd90237445a1d74f55307898055609616e90695`, the parent lane's `proof.md`
(blob `b841e930c8e8d9bcfc91ebbabf4078dc6efe584d`) supplies the same six-sheet
seed and cyclic-region mechanism at AUTHOR-PROOF scope. Its files are left
unchanged. Theorems A and the regional lemma below are a self-contained
reconstruction/calibration of that shared seed, NOT a second novelty claim
or independent review. This continuation's substantive extension is Theorem
B: arbitrary finite-dimensional small COMPLEX, unbounded-degree deepest
families, with arbitrary other finite singularities handled by inequality
rather than a nodal-profile assumption. The rational separation identities
(8) are an alternative exact certificate, not a competing seed theorem.

## 1. Results and source passport

**Theorem A.** For

    p(t)=t^6+t^4,
    q(t)=t^9+3t^7/2+3t^5/8-19t^3/64-3t/32,                 (1)

the two cusp local complement groups admit connectors in ONE normal tube
over the smooth curve that jointly generate the entire affine complement
group. Thus (1) cannot be the COMPLETE reduced irreducible nonproper divisor
of a polynomial Keller map of field degree mu>1.

C/303 previously established that this same fixed six-sheet projection has
no simple smooth tangency and no finite local cluster containing all six
punctures. We do not reverse either control. Our producer uses a smooth
ramification block of weight four and BOTH cusp groups, not a single root
with simple-edge absorptions. It does not claim the complement is cyclic.

**Theorem B.** The conclusion extends to small complex perturbations in the
explicit deepest families of section 7, with arbitrarily large second
coordinate degree. Every nonzero higher-degree member of those families
has only shear directions in the literal infinity-protected space. This
is a different source obstruction inside the protected-rigid residual.
The smallness bound depends on the chosen finite-dimensional family; no
bound uniform in degree or arbitrary coefficients is asserted.

Let F=(F_1,F_2):X=A2 -> A2 be the hypothetical ACTUAL polynomial Keller map.
Use R=C[F_1,F_2] subset S=C[x,y], L=Frac(S), K=Frac(R), mu=[L:K]. Its finite
normalization Y and open immersion X subset Y are those of C/201--202.
D=S_F is the WHOLE reduced nonproper divisor; in the applications D is the
image of a stated finite birational normalization A1 -> D. G=pi1(A2-D)
acts on the original mu-sheet complement cover. N=deg(p)=6 counts target
projection punctures and is never substituted for mu. No target example,
abstract action, or parameter deformation is declared to be a Keller map.

## 2. Source consumer: selected unibranch points suffice

We spell out a consequence of the reviewed C/251--252 Euler inequality and
C/284--285 tube transport. It is not a replacement of those source inputs.
Other finite singularities need not be ordinary nodes.

For any complete irreducible A1-normalized actual D, let d be the retained
source degree over D_smooth. For a finite stratification set S_D containing
all singular points and any selected additional values, write b_y for the
number of analytic branches and n_y=#F^{-1}(y). The actual C/126 branch
separation and C/31 source Euler interface, supplied by C/201--202, give

    n_y <= b_y*d-(b_y-1)*mu,
    1 = d + sum_y [n_y-b_y*d+(b_y-1)*mu].                 (2)

The first inequality counts actual etale source points in the intersection
of branch-retained sets. It does not count missing singleton sheets as
source points. Every bracket is nonpositive. For ANY k distinct selected
unibranch points y_i, discarding only the OTHER nonpositive terms gives

    sum_i n_(y_i) >= (k-1)*d+1.                          (3)

Take local balls and connectors tau_i in the same small oriented normal
circle bundle over D_smooth, with common base b0. C/284--285 transports all
branch-retained sets to the SAME R0, |R0|=d, and supplies

    n_(y_i)=|R0 intersect Fix(rho(K_i))|,                 (4)

where K_i is the local image using precisely tau_i. The finite-set union
bound, (3), and (4) imply a common retained fixed sheet. Hence these K_i
cannot jointly generate rho(G) for mu>1. The retained labels need only be
preserved as a set along the tube; individual path independence is not used.
If d=0, (2) itself is impossible. All other finite branch types remain in
(2), with their nonpositive terms, so they create no omitted case here.

## 3. Relative fibre lemma and the protected-hub criterion

A vertical disk bundle W -> Omega below means an actual embedded family
of disks in the target vertical lines, over a simply connected bounded
plane domain, with smooth boundary disjoint from the curve. Its curve
intersection is finite over Omega with exactly e distinct punctures in a
regular fibre. Only finitely many fibres are exceptional.

**Relative fibre lemma.** A regular punctured fibre surjects on pi1(W-D).
To see this, remove the finite exceptional values. The complement is then
a locally trivial punctured-disk bundle: local root continuation and an
ambient isotopy of finitely many distinct points supply its trivializations.
Its fundamental group is generated by one fibre group and lifts of base
loops. A section near the disk boundaries exists over all Omega, because
this disk bundle is trivial over a contractible planar domain. Use it to
lift the base loops. Restoring each exceptional fibre contracts its base
meridian on this section. Every loop in the full complement can be perturbed
off the exceptional vertical slices, so restoring them adds relations, not
generators. The asserted surjection follows. Internal collisions are ALLOWED;
this argument does not transport a puncture configuration THROUGH them.

Suppose W contains, in a small local ball, a smooth point with projection
ramification degree e, accounting there for all its e sheets. All meridians
of a nearby W-fibre map to the same positive normal meridian m in that
smooth local complement. That ball lies in W after shrinking. Consequently
pi1(W-D), and its image in G, are generated by m.

Here is the based criterion used below. Suppose in a regular vertical fibre
D0 is the W-disk and there are additional disks E_i, each contained in an
actual local ball at a selected unibranch point y_i. Their union with D0 is
a disk containing ALL N punctures. Each E_i overlaps D0 in a disk carrying
at least one central puncture; overlaps between added disks are unnecessary.
Suppose the smooth central normalization locus joins the hub to these
inner punctures by paths in W. Lift them to ONE sufficiently small normal
tube, obtaining connectors tau_i in W-D, ending in the respective local balls.

Then m belongs to every K_i, since normal meridians are transported by tau_i.
Disk-amalgamation stems based in D0 need not equal tau_i literally. Both lie
in W-D, so their comparison loop maps to a power of m. Conjugation by this
power preserves K_i, because m belongs to K_i. Thus the images of the
punctured E_i groups with the disk-amalgamation stems are in precisely those
same tube-based K_i, not in uncontrolled conjugates. The D0 group maps into
<m>, also contained in every K_i. Van Kampen on the actual disk union gives
its image in <K_i>. The full monic affine fibre surjection then gives

    G = <K_1,...,K_k>.                                  (5)

For that last surjection, finiteness over the projection bounds all target
punctures over compact base sets. The usual outside section contracts the
finitely many exceptional base loops; this is the fixed-polynomial argument
of C/267, not a universal-coefficient-space/member identification. This
criterion works for any e,N,k with the stated geometry. Once the finite
configuration is supplied, it uses k disk attachments and terminates.
No existence theorem for such configurations on arbitrary curves is assumed.

## 4. Exact six-sheet geometry

The invertible parameter change t=i*u and target change (x,y)->(x,y/i) send
(1) to

    P(u)=u^4-u^6,
    Q(u)=u*H(u^2),
    H(z)=z^4-3z^3/2+3z^2/8+19z/64-3/32.                 (6)

These are lawful changes of the actual target/source question, not a change
of sheet degree. The Jacobian of the target change is 1/i; both its inverse
and the parameter inverse are explicit. Finite birationality is checked
without a coprime-degree assumption: at t=0 the two divided differences
p(T)/T and q(T)/T have resultant -675/134217728, nonzero. A common factor
over C(t) of the general divided differences would force their resultant
polynomial identically zero. Thus C(p,q)=C(t). Monicity of p makes t integral,
so this is the finite normalization. This simple certificate also handles
all parameter-dependent birationality assertions in section 7.

Put c=4/27 and h=sqrt(2/3). For 0<x<c, the roots of P(u)=x are

    +a,-a,+b,-b,+i*v,-i*v,
    0<a<h<b<1,       0<v<1/sqrt(3).                     (7)

Indeed z^2(1-z)=x has one root in each of (-1/3,0),(0,2/3),(2/3,1).
The four CENTRAL punctures have parameters +/-a,+/-i*v; the other two have
parameters +/-b. At x=0 the central parameters all tend to 0. There Q'(0)
is -3/32, so the image is smooth with projection degree four. The remaining
parameters +/-1 give ordinates +/-5/64, distinct from that smooth point.

At +/-h both P' and Q' vanish; P''=-16/3 and
P''Q'''-Q''P'''=-135. They are ordinary cusps, with distinct values
(c,+/-31*h/1296). The other parameters in that fibre are +/-i/sqrt(3), whose
ordinates are nonzero imaginary because H(-1/3)=-431/5184. Thus each cusp
is genuinely UNIBRANCH on the complete curve, not just on one parametrized
germ of a multibranch value. This accounts for every projection-critical
parameter: P'=2u^3(2-3u^2).

## 5. Separation certificate and construction of W

Write eta=a/b in (0,1) and B=b^2. Equality P(a)=P(b) gives
B=(1+eta^2)/(1+eta^2+eta^4). Exact rational identities are

    [Q(b)-Q(a)]/b = (1-eta)^3*(eta^2+eta+1)*Aminus
                    /[64*(eta^2-eta+1)^4],
    [Q(b)+Q(a)]/b = (1+eta)^3*(eta^2-eta+1)*Aplus
                    /[64*(eta^2+eta+1)^4],              (8)
    Aminus=5eta^4-4eta^3+13eta^2-4eta+5,
    Aplus =5eta^4+4eta^3+13eta^2+4eta+5.

Aplus is positive, and
Aminus=(eta-1)^2*(5eta^2+6eta+5)+15eta^2>0. The denominators are positive.
Therefore |Q(a)|<Q(b) on the ENTIRE interval. The off-real central punctures
stay nonzero imaginary: f(z)=64H(-z) has f''=768z^2+576z+48>0 on [0,1/3],
f(0)=-6 and f(1/3)=-431/81. Convexity puts f below its negative endpoint
chord. In particular they never meet the two outer real punctures.

Fix epsilon>0 sufficiently small and x_b=c-epsilon, chosen regular. On
[0,x_b], take a rounded rectangle enclosing the four central ordinates:
its real half-width lies strictly between |Q(a)| and Q(b), and its imaginary
half-height exceeds |v*H(-v^2)|. At zero use the corresponding limiting
values. Its boundary has a positive uniform distance from ALL punctures,
by compactness. It extends to a smooth disk bundle over a thin simply
connected complex neighborhood Omega of [0,x_b], still with four central
sheets and no outer puncture. This follows also directly by continuing the
two simple outer roots near the compact interval; the other four form the
complementary root block even at zero. Shrink Omega and round its ends so
its closure is a disk. Boundary isotopy extends the displayed rectangles;
no continuation of individual colliding central roots is required.

Call the total space W. It contains a small smooth-origin ball. Its critical
values, including all internal image collisions, are finite by birationality.
The relative fibre lemma makes its image cyclic, generated by m. In fact
H has a root in (0,2/3), so the central real punctures do collide inside this
corridor. Any proof by collision-free transport along the full real interval
would fail. W and the relative lemma deliberately keep that exceptional fibre.

## 6. Actual cusp disks, tube connectors, and source composition

Take disjoint small cusp balls B_+,B_- around (c,+/-31*h/1296). At the common
nearby regular fibre x_b they contain exactly the pairs with parameters
(a,b) and (-a,-b), respectively. Here Q(a)>0 and Q(b)>Q(a); this holds by
continuity near c. In that fibre choose E_+,E_- as thin neighborhoods of the
two real joining intervals, inside their respective balls. They intersect
the rounded central disk D0 in disks around the respective inner punctures.
D0 union E_+ union E_- is a disk with all six punctures. These are local
cusp disks, not invented smooth tangency arcs. No other critical fibre lies
between x_b and c after shrinking the endpoint neighborhood.

The inner parameter intervals from 0 to +/-a lie over the central block.
Their image can meet finite singularities, but the inverse images of such
points are finite. Make small complex detours in the central normalization
locus to avoid them. Its relevant open component is connected: the four
local sheets join at the smooth origin, and both inner intervals lie in that
component. Removing finitely many points leaves it path connected. The
strict boundary separation leaves room for every finite detour. Lift these
paths to one actual normal circle bundle, with a sufficiently small radius
on the compact union of paths; choose b0 near the origin and endpoints in
B_+ and B_- close to the inner punctures. All these connectors lie in W-D.

Section 3 now proves (5) with these two exact tube-based local groups.
Explicitly, changes from fibre stems to tube stems are loops in W-D with
image in <m>, and m is already in BOTH cusp groups. This is the step that
an abstract transposition graph, or independent rewhiskering, cannot supply.
The six-puncture fibre surjects onto the full affine group; no r=2 shadow
has been used. Section 2 with k=2 supplies a common retained fixed sheet
for any hypothetical original Keller action, contradicting (5) and mu>1.
This proves Theorem A, conditional only on the reviewed source interfaces.

## 7. Explicit unbounded-degree, small complex families

Keep p in (1). In the formal monic branch w=p^(1/2) set

    J0=t^3+t/2=Pol_positive(w),
    J_j=sum_(k=0)^(3j+1) binom((2j+1)/2,k)*t^(6j+3-2k)
        =Pol_positive(w^(2j+1)),     j>=1.

Let alpha be either root of 3alpha^2+2=0, and put

    c_j=J_j'(alpha)/(-3/2),      h_j=J_j-c_j*J0.          (9)

J_j is odd, so its derivative is even and c_j is rational and independent
of the choice of alpha. Since J0'(alpha)=-3/2, both cusp derivatives of h_j
vanish. Its degree is 6j+3 with leading coefficient one. Directly c_1=15/64
and h_1=q from (1). Formula (9), not a finite regression, defines every j.

For EACH integer J>=2 there exists delta_J>0 such that, for EVERY vector
(epsilon_2,...,epsilon_J) in C^(J-1) with max|epsilon_j|<delta_J, the curve

    (p,q_epsilon),     q_epsilon=h_1+sum_(j=2)^J epsilon_j*h_j              (10)

is finite birational and has the same protected-hub/two-cusp construction.
Here is a proof including the degree-drop parameters. At parameter zero,
q'(0) and q(+/-i) are nonzero. They stay nonzero in a coefficient
neighborhood. Thus p(T)/T=T^3*(T^2+1) and q_epsilon(T)/T have no common
root. Their resultant, evaluated with the FIXED monic first polynomial,
is nonzero, even when the degree of the second drops. The divided-difference
argument in section 4 gives birationality for EVERY such vector; integrality
is unchanged. This is not an assumption of generic birationality.

Choose the fixed truncated W and two endpoint cusp balls of sections 5--6.
All their required separations away from the cusp tips have a positive
compact margin. For fixed J, small complex coefficients change q and its
first three derivatives uniformly on these compact normalization sets.
The disk boundary still avoids every puncture, the hub remains smooth, the
two cusp values remain distinct and isolated from all other fibre images,
and their nonzero cusp determinants persist. Both cusp parameters themselves
are fixed by (9), so there is no loss of the cusp singularities.

For precision at a cusp tip, an analytic local parameter z makes p-c=z^2.
The equation q_epsilon'(alpha)=0 gives
q_epsilon=A_epsilon(z^2)+z^3*B_epsilon(z^2), with B_epsilon(0) nonzero by
the cusp determinant. This form varies analytically with coefficients after
shrinking their neighborhood. The analytic target change
(x,y) -> (x,(y-A_epsilon(x))/B_epsilon(x)) makes this germ the fixed cusp
z -> (z^2,z^3). It produces the actual two-puncture cusp disks and a
compatible shrinking cap. On their fixed regular boundary
fibre these caps are isotopic to the original caps, relative to the other
punctures. Use the same overlapping disk neighborhoods there, adjusted by
that small isotopy. This is a LOCAL cusp construction, not an assertion
that the whole curve or infinity germ is equisingular.

Thus for each permitted coefficient vector there is its OWN W and its OWN
normal-tube paths. New finite singularities may occur elsewhere, including
at large parameter values; they do not change the monic six-sheet fibre
surjection or the nonpositive discarded terms of (2). On the compact central
normalization locus remove their finite preimages when choosing paths.
Section 3 and then section 2 apply directly to THAT curve. No cover, source,
or retained set is transported from epsilon=0. This proves Theorem B.

If L>=2 is the largest index with epsilon_L nonzero, the degrees in (10)
are (6,6L+3), with (m',r,s)=(3,2,2L+1). Formula (9) writes q_epsilon as the
positive part of a polynomial in p^(1/2); after the lawful scaling of q by
its nonzero leading coefficient, C/277's normalized deepest definition
applies. At the all-zero vector the degrees are (6,9) and Theorem A applies.
Since 6L+3>=15>2*6 for L>=2, C/304 gives W_inf=W_protected=span(1,p).
These members therefore lie in the genuine protected-shear-only residual.
The construction neither asks the separate deformation worker for a useful
direction nor repeats its cyclicity theorem. It allows the infinity type
to change and instead proves a finite based source obstruction afresh.

## 8. Limits, controls, and review boundary

The new quantified conclusions are Theorems A and B and the actual-hub
criterion. For general N, arbitrary complex coefficients outside those
neighborhoods, other m', and intermediate special-infinity strata,
no universal hub or attachment producer has been proved here. The incoming
COVERAGE-ASSEMBLY `branch-normal-41532917-astra/r1-wall-closure.md` at
`3bd90237445a1d74f55307898055609616e90695` separately gives an AUTHOR-PROOF
legal degree descent for r=1 to a line or a reclassified r>=2 case. We read
and preserve that weaker pending-review status; it does not make the
transformed member fall in this packet's families. The
selected-point source inequality covers arbitrary OTHER finite singularities,
but that fact alone supplies no geometry. The first universal open implication
is production of a complete, tube-compatible core for each remaining actual
member, or another source obstruction. No global classification, coefficient
smallness reduction, exhaustive template theorem, or full JC2 is claimed.

C/277's nonbirational, contact, and N-sheet controls and C/286's rejection
of coprime member transfer are respected. C/280--282 and C/293--294 supply
previous one-root/simple-corridor exclusions, not the present four-sheet hub.
C/303's fixed-projection negative control remains true. C/298's adapter is
not invoked for the degree-changing family. An abstract connected graph and
a failed sufficient criterion are not source constructions or counterexamples.

`check_weighted_star.py` verifies 54 exact algebraic assertions, including
separation identities, cusp/normalization data, a nonbirational negative
control and deliberate mutations. Its j=1,...,6 computations are regression
checks of (9), not the proof for all j. The polynomial identities and
positivity arguments above are universal; the based-topology arguments are
paper proofs requiring fresh review. Novelty remains unresolved. No new
external theorem beyond the explicitly scoped repository inputs is imported;
the relative and full fibre arguments are written out rather than attributed
to an unverified universal-member theorem. No independent review, full
repository gate, or Lean execution is claimed by this author packet.

## 9. Dependency and current-state boundaries

Source imports C/31, C/126, C/201--202, C/251--252, C/267 and C/284--285 were
read in full at `31395070a6c4fc0e76cd334ac8523f672022e283`; subsequent main
comparison through `3bd90237445a1d74f55307898055609616e90695` did not change
them. C/303 and its underlying weighted-forest control supply the original
negative scope. C/304 and its direction-dictionary proof supply only the
literal protected-space calculation. No reviewed theorem about a larger
conjugate-separation direction space is asserted. The new torsion/48 route
and its actual-member adapter remain separate work, not evidence that this
packet universally covers protected or separation-rigid members.

Torsion/35 and /42 were read with C/277 and C/286. In particular /42 still
prints fixed-monic-q dimension s+1, whereas the reviewed normalized repair
gives s. We use the repaired definition and do not consume the conflicting
dimension, exact-power classification, rank/triple inference or member
transfer. C/145--146, C/280--282 and C/293--294 were read at their restricted
scopes. Their conclusions are not silently generalized here.
