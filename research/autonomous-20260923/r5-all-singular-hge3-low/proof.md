# All-singular multiprime R5: the whole-boundary L-space obstruction

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: r5_two_singular_trace_low. Exact base and dependency hashes: freeze.json.

## 1. Claim, carrier, and removed hypotheses

Let X=C^2 -> Y -> C^2 be the actual finite normalization of a polynomial
Keller pair. Assume its complete nonproper curve is irreducible and has a
birational polynomial parametrization of coprime degrees 2<=r<s, with the
non-special marked T(r,s) end. Let Y minus X have H>=3 missing primes,
and suppose Y is singular on every one of them. Then no such source exists.
No bound is placed on H, degree, normal indices, or quotient orders.

This removes the exactly-two-prime hypothesis from the freshly Luna-reviewed
r5-two-singular-trace-low theorem. It also removes the smooth-cap requirement
from the existing H>=3 mixed-prime argument, using a different consumer.
The latter's arbitrary-H assembly is reused only at the steps that do not
require a smooth prime, with that independence verified below. The proposed
consumer is a positive intersection direction in the WHOLE resolved Stein
normalizer filling, whose boundary is a lens space. The boundary of an
embedded subtrace is not used as a symplectic boundary.

The source-pinned dependencies are:

* Theorem R and its Opus review in connector-20260923/y-normalizer-constraints:
  the same marked h has trivial action, and every missing residue degree is one.
* r5-hmge3-smooth-cap-low/proof.md and its Luna review, committed in bc23880c:
  arbitrary-H common source collar, local quotient caps, and signed all-H Euler
  and transfer equations. Its final smooth-cap consumer is not imported here.
* r5-two-singular-trace-low/proof.md and its fresh Luna review: actual singular
  cable framing, whole-boundary Stein deformation, and L-space contradiction.
* BB1 Lemma S and its scoped review: the signed per-prime quotient cap equation.

The BGV/ADM input retained at these reviews' scope makes the missing primes
disjoint A1s, with exactly one quotient point on each singular prime. The
local pair at z_i is 1/g_i(1,-e_i), where g_i>=2, e_i>=1 and gcd(g_i,e_i)=1.
The theorem does not address special ends, reducible nonproper curves, or
unrestricted JC2. The decisive input is specific to complex surfaces and
the original plane's S3 boundary; the C3 control does not supply it.

## 2. All caps and handles on one original source

There are finitely many missing primes in each source, though H has no
uniform bound. Their finite quotient neighborhoods and infinity corner
patches are pairwise disjoint. The common compactification with P2_source
preserves the marked original X and gives a source core W_X=B4. Minimal
resolution at all z_i changes only their finite neighborhoods, disjoint
from X and all infinity collars.

The reviewed arbitrary-H construction uses one target isotopy, fixing the
marked target coordinate eta, and its lifted source flow on the union of
all corner patches. These boundary-only operations do not require any
prime to be smooth at its finite point. At corner i,
eta=u_i^{k_i}w_i^{e_i}; Theorem R makes the negative u_i-turn at fixed eta
lift closed, giving

    h=(k_i/e_i)m_i-d0_i,     e_i divides k_i,
    Delta(m_i,h)=1.                                         (1)

This is the same h at every corner, not an independently chosen Seifert
fibre or longitude. Retained sheets and their fillings are kept throughout.

At each z_i, the invariant coordinate-torus splitting of the quotient lens
link gives a complementary solid torus P_i with meridian beta_i. Its core
K_i is embedded in the original source S3, and Delta(beta_i,m_i)=g_i.
The finite collection of disjoint cuts gives

    S3 = V0 union (union_i P_i).                             (2)

Here V0 contains all retained fillings. Restoring all missing primes fills
its boundary tori along the normal meridians instead:

    boundary W_Y = V0(m_1,...,m_H).                          (3)

W_Y is the entire normalizer core, with outer boundary in the regular locus.
All quotient points are in its interior. Resolving them adds exceptional
curves there, not boundary components. Equation (3) is the simultaneous
version of the reviewed two-prime comparison: each replacement is supported
on its own torus, so their finite disjoint union has the same effect. No
extra gluing between the different tori is introduced as H increases.

Put L=r+s. BB1's per-prime Q-adjunction with different 1-1/g_i, together
with the corner Jacobian order, yields

    beta_i=a_i*m_i-g_i*h,      a_i*e_i=g_i*L-1,    a_i>0.     (4)

Indeed, write Mbar_i^2=-b_i; Q-adjunction gives e_i*b_i=A_i+1+1/g_i,
the corner gives A_i=k_i-L-1, and the quotient meridian is
beta_i=g_i*d0_i-g_i*b_i*m_i. Substituting (1) gives (4).
The other missing closures are disjoint, so they contribute no terms to
this calculation. This explains why neither H nor a smooth prime is needed.

Choose one smooth disk on every M_i, avoiding all quotient points. Its
normal disk attaches a smooth two-handle to the SAME source B4. Each
attaching circle is m_i pushed into P_i; it winds g_i times around K_i.
Cap pushed-in Seifert surfaces with these actual handles to obtain compact
cycles Sigma_i. Surfaces for different indices may intersect, as they must
to record linking. They avoid the resolution chains. The actual Keller
volume divisor gives <c1,Sigma_i>=1-e_i, though the new consumer needs
only the intersection form.

## 3. Re-derive the all-H equations and actual cable form

Let A_1,...,A_t>=2 be the genuine cone orders of V0, let D=product_l A_l,
and let Pi=D*product_i a_i. Filling (2) extends the fibration over S3.
Thus its base is S2, and

    t + #{i:a_i>1} <= 2.                                   (5)

With d=mu-sum_i e_i, the actual base-orbifold equation is

    2-d-H-t+sum_l 1/A_l = mu*(1/r+1/s-1).

Hence mu*L/(r*s)=2-H-t+sum_l 1/A_l+sum_i e_i. The cap-filled Euler number
is E=mu/(r*s)-sum_i g_i/a_i. Multiplying by L and using (4) gives

    L*E=2-H-t+sum_l 1/A_l-sum_i 1/a_i<0.                    (6)

All singular corrections cancel, but the H-2 term remains. Since (2)
is the actual S3, Pi*abs(E)=1. Therefore E=-1/Pi. Fibre-degree-one transfer
on the same complete marked exterior, after retained meridians die, gives
sum_i m_i=(mu/(r*s))*h. Substituting (4) yields

    h=-Pi*sum_i beta_i/a_i.                                (7)

The classes beta_i freely generate H1 of the CORE-link exterior in S3.
On torus i, use beta_i and the zero-linking longitude lambda_i of K_i.
The coefficient of lambda_i in m_i is g_i; its beta_i coefficient from
(4),(7) is q_i=(1-g_i*Pi/a_i)/a_i. Thus its actual cable torus framing
is g_i*q_i. The coefficient comparison for h also gives core linking
lk(K_i,K_j)=-Pi/(a_i*a_j). Winding each attaching curve multiplies this
by g_i*g_j. Consequently the full actual intersection form is

    Q_ii = g_i/a_i-Pi*g_i^2/a_i^2,
    Q_ij = -Pi*g_i*g_j/(a_i*a_j)  (i!=j),
    Q = diag(g_i/a_i)-Pi*v*v^T,       v_i=g_i/a_i.            (8)

For example, the core linking follows without suppressing any other cap:
write h=c_i*beta_i+a_i*lambda_i on torus i. Since
[lambda_i]=sum_{j!=i}lk(K_i,K_j)*beta_j, comparing (7)'s beta_j coefficient
gives a_i*lk(K_i,K_j)=-Pi/a_j. The other H-2 meridians remain independent;
there is no additional relation obtained by deleting their handles.
All entries of (8) are integral on the actual attaching link, even though
written with denominators. This is a signed actual-link calculation, not
an assertion about an arbitrary abstract lattice.

For any two different indices i,j, set

    Z_ij=g_j*a_i*Sigma_i-g_i*a_j*Sigma_j.

Its coefficient vector has zero pairing with v, so (8) gives

    Z_ij^2=g_i*g_j^2*a_i+g_j*g_i^2*a_j>0.                   (9)

In fact Q is positive definite on ker(v^T), a subspace of dimension H-1.
For the contradiction only the single integral class (9) is necessary.
Its positive square proves it survives in the absolute real homology of
the ambient resolved core: a zero class has zero self-intersection. Extra
handles and resolution chains cannot erase a self-intersection computed
on compact cycles in that same oriented four-manifold. Full injectivity
of the trace homology is neither asserted nor needed.

## 4. The WHOLE boundary is still a lens space

Equation (1) says every normal filling in (3) adds a regular fibre. It
caps a base boundary circle without introducing a cone point. Thus the
base of (3) is S2 and its only genuine cone points have the original
orders A_1,...,A_t. By (5), t<=2, regardless of H.

Split this base sphere into two disks, each containing at most one cone
point. Their preimages are solid tori. Therefore (3) is a lens space or
S1 x S2. The Euler number of the all-normal filling is, up to a common
orientation convention,

    E_Y=mu/(r*s) != 0.                                    (10)

This follows either directly from the fibre-degree-one target-end
pullback, or by undoing every cap correction in E. Its Seifert homology
order is D*abs(E_Y), which is nonzero for this actual filling. Hence the
boundary is a rational homology sphere, excluding S1 x S2. It is a lens
space, including S3 when that order equals one. The formula's integrality
is automatic for the actual manifold; it is not an extra arithmetic
assumption. Adding more regular fillings does not alter this reasoning.
The orientation is the inherited boundary orientation of W_Y. All lens
spaces in either orientation are L-spaces.

## 5. The entire resolved core is a same-boundary Stein filling

A trace embedded in a Stein surface does not itself provide a Stein
filling of its surgery boundary. Here the compact domain is instead the
whole minimal resolution of W_Y, with outer boundary (3).

Take a strictly pseudoconvex normal core W_Y, using the finite-map
exhaustion |P|^2+|Q|^2 with a small affine-embedding norm perturbation.
At a large regular level this is a collar isotopy in Y_reg, preserving
(3). Take a slightly larger such domain and minimally resolve all H
quotient points there. Every compact analytic curve is exceptional, since
its image in affine Y is a point. The exceptional set is the disjoint
union of H minimal cyclic quotient chains, each with component squares
at most -2. It has no exceptional curve of the first kind.

Bogomolov--de Oliveira Theorem (2') applies to this smooth minimal
relatively compact strictly pseudoconvex surface. It has no connectedness
restriction on the exceptional set: their proof of Theorem (2), printed
p.14, explicitly reduces to one connected component and then handles the
general case. Proposition (2) gives the differentiably trivial deformation
used to reach a Stein surface. Transport the INNER resolved core and a
compact collar in the larger domain. Strict pseudoconvexity of its collar
persists under a sufficiently small complex-structure deformation. The
transported inner domain is relatively compact and strictly pseudoconvex
in a Stein surface, so it is a compact Stein domain W, with

    W diffeomorphic to the minimal resolution of W_Y,
    boundary W oriented-diffeomorphic to V0(m_1,...,m_H).

Only finitely many chains and handles occur for each source, so one
collar margin and one sufficiently small deformation parameter suffice
for all of them. No uniform deformation size across different H is
required. The diffeomorphism transports the cycles and (9), proving
b2+(W)>=1. The induced contact boundary is the actual complex-tangency
boundary of W; no contact-type claim about a subtrace is used.

## 6. Filling contradiction and literature scope

Ozsvath--Szabo, Holomorphic disks and genus bounds, Geometry & Topology 8
(2004), Theorem 1.4, printed p.315, says every symplectic filling of an
L-space has b2+=0. Their p.314 includes all lens spaces among L-spaces.
The exact published PDF, theorem and proof pp.328--329 were checked in
the reviewed two-prime packet and are pinned again by digest:
https://msp.org/gt/2004/8-1/gt-v8-n1-p08-p.pdf . The theorem imposes no
standard-contact-structure hypothesis. A Stein domain is a strong, hence
weak symplectic filling of its complex-tangency contact boundary. It
therefore applies to W, and contradicts (9).

For the deformation, the pinned primary source is Bogomolov--de Oliveira,
Stein small deformations of strictly pseudoconvex surfaces,
https://www.math.miami.edu/~bdeolive/amss.pdf : Theorem (2') printed p.2,
Proposition (2) and its proof pp.6--7, and the disconnected-exceptional-set
reduction in the proof of Theorem (2), printed p.14. These are theorem-level
imports; Section 5 verifies the new arbitrary-H actual-source application.

This proves the author theorem. No finite search or computation is used.

## 7. Controls and evidence boundary

The closest affine Danielewski plane-open controls can have many actual
caps and a lens boundary, but their trace forms are negative definite.
They fail the Keller cap and transfer equations (4),(7), which force (9).
Local quotient germs alone do not supply the common original B4 or the
complete target end. A general indefinite Stein-embedded subtrace need
not bound a Stein domain; Section 5 supplies the stronger whole-boundary
property in the actual source. The C3 control has no corresponding
four-dimensional filling or Seifert source S3.

First bad bridge claimed: none in the stated source contract. Review
should reconstruct the finite-family source assembly without invoking a
smooth cap; all-cable framing signs; the distinction between the trace
boundary and (3); and the same-boundary Stein domain for all quotient
chains. If any actual-source adapter is withheld, (8)--(10) plus the
same-boundary filling remain a conditional obstruction only.

No authoritative state is promoted. In particular, this packet alone does
not assert closure outside the non-special coprime irreducible marked-end
contract, nor does it assert unrestricted JC2.
