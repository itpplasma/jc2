# Plane genus and infinity ledger

Read base: 51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3.
Author reconstruction; independent review NOT RUN.
**VERIFIED — Verdict: SLACK LOCATED.** The exact plane infinity compensation
is Theta=2 Delta_inf-r. The old residual is
L_local+d(d-3)-Theta. No new restriction is proved; park this ledger.

## Frozen frontier

**HYPOTHESIS — First arrow tested.** For the SAME noninvertible polynomial
Keller pair on C[x,y], plane adjunction and all infinity branches impose a
restriction beyond the reviewed degree/infinity budgets. The prospective
extra input is a bound on infinity singularity deltas, not another Hurwitz
identity.

**VERIFIED — BEFORE/AFTER: unchanged.** This calculation has not removed any
surviving hypothetical Keller source. The original source, both outputs,
constant Jacobian and full normalization stay fixed. No numerical profile is
asserted to have a polynomial realization.

**VERIFIED — Cheapest rejection/retrieval.** The named
global-degree-field-slack-20261007/result.md, section 3, does NOT use the
degree/genus/delta formula. Its lines 109–125 use smoothness, connectedness,
chi<=1, and Abhyankar–Moh–Suzuki to exclude chi=1 for a nonautomorphism.
The exact loss is replacing 2g+r-2 by zero. The boundary-defect-transport
packet already records that loss as -chi. The controls below compute infinity
deltas independently by exact point blowups, rather than defining them by
substitution into Hurwitz.

## One source, one plane closure, all places

**VERIFIED — Fixed data.** Let F=(P,Q) be the actual polynomial Keller pair,
S=C[x,y], R=C[P,Q], L=C(x,y), mu=[L:Frac R], and A the FULL normalization.
Choose ONCE a generic linear source frame (x,y), one generic target linear
coordinate H=aP+bQ, a complementary coordinate T, and a generic level H=c.
Avoid leading cancellation at every boundary divisor; choose H of degree
d=max(deg P,deg Q), nonconstant along every affine missing image. The finitely
many excluded directions and exceptional values leave a nonempty open choice.
The original pair and its constant Jacobian are transported together.

**VERIFIED — Common model.** Normalize target P2 in L, obtaining Ybar with
affine chart Spec A. Resolve the SAME rational source-plane map to obtain
p:V->P2_source, q:V->P2_target, factoring through Ybar. All blowups of p lie
over the source infinity line. The normalization Ctilde of the degree-d
plane closure D of C={H=c} is also the smooth generic line section on this
common model. Thus the genus computation on P2_source and valuations on the
full normalization refer to the SAME completed curve, not different optimized
models. Divisors contracted by q are retained in the model; a generic target
line avoids their finitely many image points, so they contribute no punctures.

**VERIFIED — Notation.** For every affine missing prime E let
e_E>=1 be its normal index, f_E its residue degree, Gamma_E its target image,
gamma_E=deg Gamma_E, and M_E=max(0,-v_E(x),-v_E(y))>0. For every prime W
over generic target infinity let e_W,f_W be its index/residue degree and
m_W=max(-v_W(x),-v_W(y))>0. Define

    N=sum_E f_E gamma_E,       n=sum_W f_W,
    B=sum_E e_E f_E gamma_E,   S_pole=sum_E M_E f_E gamma_E,
    mu=sum_W e_W f_W,         eta=sum_W f_W(m_W-e_W).

Here B is a boundary weight, NOT the Keller-lift ring called B in target.md;
S_pole is the old numerical S, NOT the source ring S. On Ctilde all source
infinity places split into N finite-T punctures and n poles of T, so r=N+n.
Above E there are f_E gamma_E places, each with pole M_E of a generic source
linear coordinate; above W there are f_W places, each with pole m_W. Hence

    d=S_pole+sum_W f_W m_W=mu+eta+S_pole.                 (1)

This is also intersection with the source infinity line. It counts branch
intersection multiplicities, not just distinct points of D at infinity.
The reviewed noninvertible-Keller estimate gives, in this very frame,

    m_W>=2e_W+2, eta>=mu+2n,
    d>=2mu+2n+S_pole.                                   (2)

It is not imposed on non-Keller controls or on mu=1 automorphisms. Combined
with the reviewed Chau/nonproper lower bound S_pole>=3 it recovers
d>=2mu+5; no genus/delta input was used in that reviewed deduction.

## Exact plane genus ledger

**VERIFIED — Plane adjunction, including the affine correction.** For any
reduced irreducible affine plane curve with degree-d closure D, write
p_a=(d-1)(d-2)/2, Delta_inf=sum_{z at infinity} delta_z(D), and similarly
Delta_aff. If rho_z is the number of analytic branches at an affine singular
point, normalization gives

    g=p_a-Delta_inf-Delta_aff,
    chi(C)=2-2g-r-sum_aff(rho_z-1).                      (3)

The affine topological correction is rho_z-1, NOT delta_z. To check the genus
formula, use 0->O_D->nu_*O_Ctilde->T_delta->0: the last sheaf has length
sum delta_z, and its Euler characteristic yields g=p_a-sum delta_z.
The plane hypersurface sequence 0->O_P2(-d)->O_P2->O_D->0 gives p_a above.
For the actual Keller source dH never vanishes, so Delta_aff=0 and the last
correction in (3) vanishes. Generic irreducibility/connectedness is the
noncomposite-fiber argument in docs/plane-boundary-and-fibers.md section 1.

**VERIFIED — Retained critical term.** For a general dominant polynomial pair
with nonzero, possibly nonconstant J, choose a smooth generic line preimage.
Let R_aff=sum_{p in C}(e_p(T)-1), with multiplicities. The supplied boundary
transport derivation gives exactly chi(C)=mu-R_aff-B. Therefore in our common
plane model, with D smooth affine,

    2-2p_a+2Delta_inf-r = mu-R_aff-B,
    R_aff+B = mu+2g+r-2,
    Theta:=2Delta_inf-r = d(d-3)+mu-R_aff-B.             (4)

In the Keller case R_aff=0, without assuming e_E>1 at any E. The SAME J makes
T unramified on the whole affine C; it does not bound Delta_inf independently.
For example (4) implies B>=mu+r-2 and the parity constraint
B-mu congruent to r modulo 2. These already follow from curve Hurwitz and
g>=0 in every dimension; they are not new plane-specific exclusions.

**VERIFIED — A polar/Plucker rewrite adds no total information.** In the fixed
source frame choose projection x generically. It has degree d on Ctilde.
Its affine ramification length is d+2g+r-2=d-chi(C), by Hurwitz with all its
poles counted. Since C is smooth affine, that length is the intersection of
H-c with H_y in A2, including multiplicities. Bezout then gives

    I_inf(D,(H_y)^h)=d(d-1)-(d-chi(C))=2Delta_inf+d-r.    (5)

No smooth-projective dual-curve formula is being applied to a singular D.
The superscript h denotes degree-(d-1) homogenization. In the Keller case
dT=constant*dx/H_y on C. At a finite-T missing place this gives
ord(H_y)=-M_E-e_E, and at a target-infinity place ord(H_y)=e_W-m_W.
Consequently the branch contributions to (5) are respectively

    (d-2)M_E-e_E,              (d-2)m_W+e_W.             (6)

For nonconstant J add v_E(J), respectively v_W(J), to (6); their total
is -R_aff by the principal divisor of J|Ctilde. Summing (6) is exactly (4),
not a positivity theorem sending a missing prime to a retained Jacobian zero.
Source-projection ramification is allowed for Keller pairs: at H_y=0 the
identity H_x T_y=constant keeps dT nonzero.

## What was discarded, and the missing plane theorem

**VERIFIED — Exact residual.** Retain the old packet's common-frame local
corrections c_E and let

    C_local=sum_E c_E f_E gamma_E,
    L_local=sum_E [(d-2)M_E-c_E-e_E] f_E gamma_E.

When that local mate bound is supplied, L_local>=0. Nothing here promotes
the pending packet's review status. All values are for the original common
frame; no nonlinear E-dependent descent is inserted into these sums. One
generic H can avoid the finitely many bad target directions simultaneously.
Linear tangent descriptions at a source infinity point merely describe its
local germ and do not replace the frame in (1).

    (d-1)(d-2-mu)-(d-2)(eta-1)-C_local
       =L_local+B-mu
       =L_local+2g+r-2
       =L_local+d(d-3)-Theta.                           (7)

The old packet, lines 123–137, discards 2g+r-2 when it uses mu<=B; lines
131–133 also discard L_local. Its delta_i at lines 57–87 means a difference
of SOURCE POLE ORDERS and is not a singularity delta invariant. Thus the
suggested prior use of the plane genus formula is false for this named file.
The boundary-transport packet, section 6, already found L_local-chi(C).
Our additional location is Theta in the actual degree-d source plane closure.

**VERIFIED — The unrestricted plane identities do not improve that bound.**
Delta_inf<=p_a and r>=1 only give 2g+r-2>=-1. The Keller embedding argument
already raises this to >=0 in the nonautomorphism case. Equation (5) and
the nonnegative individual terms (6) return the same counts/local bounds.
Separating delta_z into branch self-deltas and pair intersection contacts
could retain extra data; their TOTAL is still exactly the free term in (7).
No profile is excluded by adding this equivalent description.

**HYPOTHESIS — Precise missing theorem, with a testable direction.** Fix the
SAME pair, frame, H=c and full boundary data as above. To obtain an additional
topological margin h(profile)>0, prove the following plane-curve assertion
on a specified surviving profile class using the global Keller hypothesis:

    2 sum_{z at infinity} delta_z(D) - #(infinity places)
          <= d(d-3)-h(profile).                         (8)

It would add h to the right side of the old slack inequality in (7).
It is new only if its hypotheses are source-forced on that class and it
removes a profile allowed by all existing restrictions. To contradict a
whole fixed local budget A_max=(d-2)(d-mu-eta)-C_local, a sufficient exact
version would be Theta<=d(d-3)+mu-A_max-1; the ledger/local bound give the
opposite Theta>=d(d-3)+mu-A_max. Neither version is proved here.

**VERIFIED — Classification scope audit.** Abhyankar–Moh–Suzuki already
handles g=0,r=1 in the old packet. Rational/elliptic few-place classifications
cannot be invoked before proving those genus and place hypotheses for THIS
generic C. The repository's docs/irreducible-fiber-genus.md and statement
FRIEDLAND99-C52 record stronger low-genus conclusions AFTER an irreducible-
fiber target reduction. Their old genus, d and infinity data cannot be
transported unchanged into this fixed pencil. No such reduction, new
classification import or new genus exclusion is claimed here. Bound (8)
states the exact needed theorem rather than assuming its classification
hypotheses or citing a theorem from memory.

## Exact controls and source normalization

**VERIFIED — Common-frame rows.** Every row uses one complete polynomial pair
and its known FULL normalizer; inherited E/W markings are checked against
the curve's independently resolved infinity places. The first two rows use
exactly the source coordinates of the supplied transport packet.

| Pair/frame and target line | d | mu | R_aff | B | S_pole | eta | g | r | Delta_inf | chi |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| G0, X=s+y^m,Y=y, g=3h+2 | 2m+1 | 2 | 2 | 1 | 1 | 2m-2 | 0 | 3 | m(2m-1) | -1 |
| polar, X=s+y^2,Y=y, g=h+1 | 5 | 8 | 11 | 1 | 1 | -4 | 2 | 2 | 4 | -4 |
| G0 inverse shear, then linear | 3 | 2 | 2 | 1 | 1 | 0 | 0 | 3 | 1 | -1 |
| polar inverse shear, then linear | 4 | 8 | 11 | 1 | 1 | -5 | 2 | 2 | 1 | -4 |
| two-shear automorphism, Q=P+2 | mk | 1 | 0 | 0 | 0 | mk-1 | 0 | 1 | (mk-1)(mk-2)/2 | 1 |
| proper mutation (s^n,y), g=h+2 | n | n | n-1 | 0 | 0 | 0 | 0 | 1 | (n-1)(n-2)/2 | 1 |

**VERIFIED — Negative sources.** G0=s+s^2y,H0=y has rational parameter
y=(2-s)/(s^2-3). Its poles at s=+sqrt(3),-sqrt(3),infinity give the three
places; critical numerator -s^2+4s-3 has two simple retained roots. Its
affine curve is smooth: simultaneous partial zeros would force s^2=3 and
s=2. In the degree-five frame all three places meet ONE point [1:0:0].
The blowup multiplicities 3,2,2,2 give delta=3+1+1+1=6, not a single place.
At m=2 all three branches are smooth: the two target-infinity branches
have intersection multiplicity four and each meets the finite-T missing
branch with multiplicity one. Thus all six units of delta here are contact
between branches, not positive genus or a singular individual branch.

**VERIFIED — Polar source.** Keep G=s+s^2y and H=y-sy^2+(3/2)y^4 on the SAME
source. For g=h+1, the quadratic in s has squarefree discriminant
6y^5+y^4+6y^2+4y+1, giving a genus-two completion. At y=0 the curve is smooth
since its s derivative is one; the discriminant proves smoothness elsewhere.
Its two punctures consist of one missing e=1 point and one target-infinity
point. Elimination of the SAME J gives eleven simple retained critical
points; the resultant factor y^2 is removed because J(s,0)=1. Independently,
the infinity germ has multiplicities 3,2,1, hence delta=3+1=4. Both controls
violate the ledger with R_aff removed; neither is a Keller counterexample.
Here the target-infinity branch has self-delta two and meets the smooth
finite-T missing branch with intersection multiplicity two.

**VERIFIED — Unbounded positive family.** For all m,k>=2 let
P=x+y^m, Q=y+P^k, with inverse y=h-g^k, x=g-(h-g^k)^m. All four inverse
compositions and J=1 hold by substitution. The target line Q=P+2 is A1,
parametrized by P, with one infinity place and plane degree mk. Therefore
g=0, Delta_inf=p_a in every degree. Exact blowups independently regress
(m,k)=(2,2),(2,3),(3,2),(3,4). This refutes any universal Keller bound
Delta_inf<p_a, absent an extra nonautomorphism hypothesis. It does not test
a theorem premised on an actual missing prime.

**VERIFIED — Minimize avoidable source poles before interpreting deltas.**
For BOTH non-Keller rows the explicit inverse shear s=X-Y^m,y=Y lowers d
and Delta_inf without changing the affine curve, g,r,mu,R_aff or B. In the
inverse-shear rows a further single linear change s=x+y,y_old=y, with inverse
x=s-y, makes the source projection generic. G0 then has W:(e,f,m)=(1,2,1),
while the polar pair has W:(8,1,3). These are separate complete rows, not
hybrids with the old sheared d. Likewise the automorphism family's explicit
inverse changes to source coordinates P,Q and lowers d to one. High infinity
delta by itself can therefore be an avoidable embedding cost. No canonical
minimal frame or simultaneous nonlinear missing-prime minimization is assumed.

## Dimension test and execution limits

**VERIFIED — Original three-variable source.** check.py retains all three
outputs from docs/control-normalization.md, verifies determinant -2 and
substitutes the boundary-transport parametrization of (a,b,c)=(w,w,1+w):

    D=t^3+t-2, K=t(t^3+t^2-4t+4),
    w=(-t^3+2t^2)/D, x=D/K, y=-t(t-3)(t-2)/D,
    z=(2-3xy-(1+w)/x)/x^2, dw/dt=-2K/D^2.

Squarefree coprime D,K give three poles of w and four finite missing
points of index two, hence g=0,r=7,B=8,chi=-5=3-8. The point t=infinity
is retained as (0,-1,-5). At x=0 the two line equations give precisely this
point, so the rational parametrization hides no extra affine component.
The three D points have source-coordinate maximum pole four (z), and the
four K points maximum pole one (x); the space curve has degree 16. In
contrast max(deg a,deg b,deg c)=7. TWO equations cut this curve in A3.
The hypersurface sequence on P2 used in (3) is unavailable: this is a space
curve, whose arithmetic genus is not determined by degree alone. Hurwitz,
puncture counting and chi=-5 remain valid; the degree-d PLANE adjunction
step has no valid unchanged analogue here. It excludes no 3D source.

**VERIFIED — Computation and anomalies.** check.py uses only exact QQ
arithmetic, resultants, polynomial gcds and point blowups. It writes
checks.json with multiplicity trees, all valuations/counts and control data.
The final run passes 217 exact checks across 13 plane rows and the 3D control.
It includes proper non-Keller polynomial mutations and rejects deliberate
mutations omitting R_aff, changing delta, and equating one infinity point
with one place. The finite regression is not a universal theorem.
The first checker failed at its then-line 128, called at then-line 170:
unsheared G0 was not monic in y (leading coefficient x^2-3), so the proposed
unsaturated resultant oracle was inapplicable. Before continuing, the row
was transported by the explicit linear source change above; no test was
weakened. An earlier patch failed on result.md's then-line 21 because a
literal '+chi' had joined that line; it was inspected and corrected. The
initial directory lookup simply found the owned directory absent. A broad
retrieval was truncated, and the relevant genus/fiber records were reread
directly; the nonexistent historical docs/route-ledger.md was not used.
At final freezing, PLAN.md differed from the read base: the concurrent
controller revision added strategy at lines 163 onward and in section 6.
The base-to-current diff was inspected; the mathematical evidence files were
unchanged. freeze.json separates each base hash from its final snapshot hash.

**VERIFIED — Scope.** All writes are in this owned directory; no shared files,
commits, cluster jobs, other agents or models were used. The self-contained
normalization/genus proof, exact controls and inherited reviewed scope are
separated above. No new external classification theorem was imported.
freeze.json records scripts, outputs and read-source SHA-256 hashes.

**HYPOTHESIS — First unproved implication left.** The full global Keller pair
forces a new upper bound (8) on the fixed source-plane infinity compensation,
or a comparably strong bound on its branch self-deltas/contact terms. No
such source-forced bound was proved. Return this exact loss to the controller;
reopen only with a concrete theorem consuming the simultaneous polynomial
outputs and constant Jacobian beyond Hurwitz/adjunction/polar totals.
