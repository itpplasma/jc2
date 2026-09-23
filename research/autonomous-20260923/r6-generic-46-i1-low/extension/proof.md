# Generic (4,6), I=1: the e=6,7,8,9 extension

STATUS: AUTHOR-PROOF; fresh independent Luna review required.

CLAIM. No actual plane Keller source has complete irreducible nonproper
divisor, birational normalization of polynomial degrees (4,6), generic
infinity, intrinsic finite excess I=1, a finite multibranch point, and
missing normal index e in {6,7,8,9}. In fact the odd-index argument below
works for every odd e>=3, without an upper cutoff.

This is a distinct extension of the frozen and Luna-passed e=5 theorem in
the parent directory. That proof and review are unchanged. No assertion
about the e<=9 upper bound is needed or proved here; a complete-cell
composition needs its separately checked bound. No unrestricted JC2 claim.

ORIGINAL CARRIER: R=C[P,Q] inside S=C[x,y], Y the normalization of Spec R
in Frac S, X=Spec S open in the same Y. The actual source compactification,
retained tubes, missing tube and filling slopes stay fixed throughout.

FIRST CHECKPOINT: exhaust the cable Euler equation for g=gcd(e,8).
The e=8 cap adds no genuine exceptional cone, so the e=5 torsion step alone
does not extend there. Its replacement uses the exact outer peripheral
map and the Euler characteristic of every filled companion, not a guessed
framing or a collapse of all companions into one block.

## 1. Reviewed source and marked-end inputs

Sections 1--2 of the Luna-passed parent theorem reconstruct the following
source entrance at arbitrary e. The I=1 multibranch source identities force

    mu=2e, smooth Y, Y minus X=M=A1,
    residue degree one, one missing meridian e-cycle,
    exactly e retained sheets at the target meridian.

The source extension used there is coprime-free. The generic degree-(4,6)
end has j=1, so the reviewed CAP-SI marked adapter gives the actual cable

    J=C_(2,11)(T(2,3)), c_inf=14, B=8.

The Luna-reviewed Bridge B reduction gives

    pi_*(lambda)=-ell_1-14m_1, pi_*(m_M)=e m_1,
    g=gcd(e,8), N=e/g, A=8/g, h_*=A m_M-N lambda.

Thus the actual missing filling adds a cone of order A, with A=1 meaning
a regular filling. The normal meridian m_M and source cap meridian lambda
remain distinct. All signs agree with the unchanged reviewed parent.

Use also Bridge B section 4, reconstructed here at the needed scope.
After all actual retained and missing fillings, the splice tori are
embedded in the original source S3. Their incidence graph is a tree:
collapsing the vertex spaces yields a quotient of pi1(S3) onto the graph
group. A cable lift not containing the missing boundary has only retained
sheets; filling its retained tubes extends its cover over the companion
solid torus, hence gives a solid torus with one outer boundary. Its
meridian maps to the actual companion meridian m0 with normal degree one.
Therefore every such cable vertex is a leaf. If C_* is the distinguished
cable piece, each companion component has exactly one edge to C_*.
Restoring all its attached retained leaves gives a connected manifold Q_i
with one torus boundary, still Seifert fibred. These are actual disjoint
submanifolds of the source S3. All companion covering degrees sum to mu.

This star decomposition does not assume incompressibility or any universal
solid-torus formula. It keeps every retained leaf and its peripheral map.

## 2. Embedding and companion-cover lemmas

The parent theorem's elementary Mayer--Vietoris argument shows that a
connected compact orientable submanifold of S3 with exactly one torus
boundary has H1=Z. For a Seifert manifold with orientable base of genus b
and nonempty boundary, H1 has rational rank 2b+t, where t is the number
of boundary components. Its abelian presentation includes

    alpha_i q_i+beta_i h=0, gcd(alpha_i,beta_i)=1.

Two exceptional orders divisible by a common prime force torsion (reduce
these relations modulo that prime). In particular a one-boundary Seifert
submanifold Q_i of S3 with inherited cone orders only 2 or 3 has base genus
zero and at most one cone of each order. Consequently its orbifold Euler
characteristic belongs to

    E={1, 1/2, 1/3, -1/6}.                         (2.1)

**Even-degree cover lemma.** No connected unbranched even-degree cover of
the trefoil exterior with exactly one boundary torus embeds in S3.

Proof. Write pi1(trefoil exterior)=<x,y | x^2=y^3>, h=x^2=y^3.
For a transitive D-sheet action, centrality makes rho(h) have a uniform
cycle length k dividing D. The induced base orbifold cover has degree
d=D/k and Euler characteristic -d/6. If the total space embeds with one
boundary torus, (2.1) forces -d/6=-1/6, hence d=1 and k=D.
Then rho(h) is one D-cycle. If D is even, it cannot be a square: squaring
an even cycle gives two cycles of the same length; squaring an odd cycle
leaves an odd cycle. This contradicts rho(x)^2=rho(h). QED.

We need a refinement that counts retained leaves. Let a raw connected
trefoil cover have total degree D, regular-fibre degree n, and exactly one
distinguished boundary of degree L. Suppose it has r other boundary
components, each restored by an actual purely retained leaf. Centrality
of h makes n constant on this component. Each retained leaf is an
unbranched solid-torus cover whose meridian maps to m0. Since
h0=6m0+ell0, its longitude permutation and h0 permutation agree there;
the longitude acts transitively on that boundary orbit. Thus each leaf
has degree n, and filling its meridian is a regular Seifert filling.
We obtain

    n divides L, D=L+rn,
    chi_orb(Q)= -D/(6n)+r = -L/(6n)+5r/6.          (2.2)

This is the raw base-cover Euler characteristic followed by r ordinary
disk caps. There is no cancellation of a cone or change to its residue.
If Q embeds in S3, (2.2) must be one of the four values in (2.1).

## 3. Cable alternatives and all odd e

Let k be the number of retained boundary tori in C_*. Each has degree N.
After restoring them, let b be its base genus, t>=1 its number of outer
splice boundaries, and v its number of genuine order-two cones. The
reviewed cable Euler equation and bound are

    D_*=N(g+k), d_*=Nk<=e,
    1-2b-t-v/2=(k-g)/2,
    4b+2t+v=2+g-k, 0<=k<=g.                       (3.1)

For odd e, g=1,N=e,A=8. If k=0, (3.1) forces b=0,t=1,v=1.
The missing filling produces the actual one-boundary disk-based Seifert
piece with orders 2 and 8 inside S3; its H1 has 2-torsion, impossible.
If k=1, (3.1) forces b=0,t=1,v=0. Now D_*=2e=mu, so every sheet
is in C_*. After retained filling it is a collar. Its sole outer torus
is the connected degree-2e boundary of the full connected trefoil cover,
embedded unchanged in S3. The even-degree cover lemma excludes this.
This proves every odd e, in particular e=7 and e=9.

## 4. The e=6 case

Here g=2,N=3,A=4 and mu=12. Equation (3.1) becomes

    4b+2t+v=4-k, 0<=k<=2.

For k=2, the cable is a collar after retained filling and D_*=12;
the even-degree cover lemma excludes the companion.

For k=1, the sole solution is b=0,t=1,v=1. The cap yields one boundary
and cone orders 2,4, impossible by H1 torsion. For k=0 there are exactly
two solutions: (b,t,v)=(0,1,2) or (0,2,0). The first gives a one-boundary
piece with orders 2,2,4, again impossible.

In the remaining (0,2,0) case the base cable cover has degree g+k=2.
Its two outer boundary components have positive covering degrees summing
to two, hence each has degree one on the base and degree L=3 on the
total torus. The star decomposition therefore gives exactly two filled
companions Q_1,Q_2, each with distinguished boundary degree L=3.

For each, (2.2) has n dividing 3. If n=1, multiplying by six gives

    6 chi=-3+5r in {6,3,2,-1}.

The only nonnegative integer solution is r=1, chi=1/3, D=4.
If n=3, it gives

    6 chi=-1+5r in {6,3,2,-1},

whose only solution is r=0, chi=-1/6, D=3. Thus each raw companion
degree is at most four, whereas their sum must be mu=12. This contradicts
12<=8 and closes the final e=6 case. No retained sheet was discarded:
its degree is exactly the rn term in (2.2).

## 5. The e=8 case: use the outer map rather than cone torsion

Here g=8,N=1,A=1 and mu=16. The cap is regular, so the torsion argument
from e=5 is insufficient. Instead N=1 says that the target cable regular
fibre h_C acts trivially on the entire distinguished cable orbit. On its
outer tori the exact, reviewed peripheral relations are

    h_C=11m0+2ell0, h0=6m0+ell0,
    h_C=2h0-m0.                                   (5.1)

Thus the permutation action on each outer torus satisfies

    rho(m0)=rho(h0)^2, rho(ell0)=rho(h0)^(-11).

The peripheral subgroup has the same orbit as rho(h0), since h0 is also
a peripheral element. If that outer torus has covering degree L_i, h0
acts as one L_i-cycle on it. Centrality on the adjacent raw connected
companion makes its fibre degree n_i=L_i.

Apply (2.2) to every filled companion Q_i. It becomes

    chi_orb(Q_i)=(5r_i-1)/6 in E.

The four possibilities in E give 5r_i-1 in {6,3,2,-1}; the only
nonnegative integer solution is r_i=0. Hence no companion has any
retained leaf. By the actual star decomposition there are no purely
retained cable components anywhere. All 16 sheets therefore belong to
C_*, so D_*=8+k=16 and k=8. Equation (3.1) now forces
b=0,t=1,v=0. The distinguished piece after retained filling is a collar,
and its companion is a connected degree-sixteen trefoil cover with one
boundary embedded in S3. The even-degree cover lemma excludes it.

## 6. Evidence, controls and non-claims

The proof is a finite symbolic case analysis with all solutions displayed;
no CAS output, numerical experiment or enumeration is used as proof.
The generic curve control with a cusp (2,9) from the parent packet remains
valid and prevents transplanting the special-infinity cusp cutoff. This
extension uses actual source topology and actual retained leaf maps.

The new step at e=6 is total degree conservation across two different
companion components after their real retained fillings. At e=8 it is
the determinant-one peripheral relation (5.1), which forces each outer
orbit to equal a companion-fibre orbit. Neither step invokes the rejected
universal solid-torus framing assertion from the old census.

The arguments depend on the source being the original affine plane:
the final filling is its S3, so each Q_i must have H1=Z. The dimension-three
normalization control and C* times C do not have this interface. No
counterexample to Keller invertibility is supplied or assumed. Other
degree types, I>=2, reducible support and all e outside the stated scope
remain outside the claim. If an actual-source adapter is rejected, the
topological lemmas and the stated marked-end consumer survive conditionally.
