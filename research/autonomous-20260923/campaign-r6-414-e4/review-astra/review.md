# Independent audit of the actual (4,14), I=1, e=4 exclusion

23 September 2026. Fresh Astra audit; no author or authoritative files edited.

VERDICT: PASS
STATUS: INDEPENDENT-PASS-WITH-SCOPE
REVIEWED SCOPE: All six residual actual complete irreducible plane Keller
source sectors (j,e)=(1,4),(5,4),(9,4),(13,4),(17,4),(21,4), under the
stated birational normalization degree (4,14) and intrinsic excess I=1.
Together with the already reviewed small-gcd result this excludes e=4.
FIRST BAD BRIDGE: none.

The frozen base is 873653dc66d5dfd13205e6b7f9ef084fa4d5bb76 and candidate
patch SHA256 is 55c6f954927049cecaff1ea92112ff32b45abbd385e5fd71039c01700f0e14a3.
All 30 dependency hashes and the patch, proof, oracle and oracle-log hashes
match freeze.json. The author oracle exits zero and its output exactly
matches the frozen log. Independent arithmetic results are retained in
oracle-results.json. The checkout was inspected and origin fetched; no
commit, push, index mutation or authoritative promotion was performed.

## Source and dependency closure

I checked the source-bridge Theorem A's existing scoped review: its entrance
covers every odd literal 1<=j<4s, not merely the two excluded levels in its
Corollary C. At s=7 every reviewed C414 level j<=21 meets this range.
The node-free alternative is separately excluded. Otherwise SP1/SP3 supply
smooth Y, its unique omitted A1 of residue one, mu=2e and Y-M equal to the
original plane. The repaired source adapter supplies the actual marked
CAP-SI corner, full source boundary S3 and retained ends on that same Y.
Thus this application does not repeat the older signed-consumer Theorem C's
failed source-to-cap inference. The signed consumer's conditional Theorem P
and its reviewed structural equations are used after the repaired entrance.

I read Bridge B's peripheral and star derivation and its scoped review.
They preserve the two actual boundary covering maps and the source filling.
The literal constants specialize to a=28-j, c_inf=39-j and B=17-j;
a>0 and odd j give the required two-pair cable. Only C414 sections 1--3
are imported; its conditional section 4 is unnecessary. Neither the e=3
exclusion nor a G<=2 exclusion is used to prove any of these six cells.
The already reviewed G<=2 result is needed solely to remove the other e=4
levels when stating the whole-index corollary.

## Structural equations and fibre endpoint

For a connected submanifold of S3 with t torus boundary components,
Mayer--Vietoris gives torsion-free H1 of rank t: its complement has t
components and each side has rank at least its boundary-torus count.
The Seifert presentation therefore forces cable base genus zero. Reduction
modulo 2 excludes two inherited order-two cones, and excludes even one
when the cap contributes another even-order cone. These restrictions do
not use G<=2. Substituting G=4 in the covering Euler equation gives
2(t-1)+v=4-k. For even nonzero cap orders the profiles are (4,1,0),
(2,2,0),(0,3,0); for odd/regular orders add (3,1,1),(1,2,1).
Negative A=-1 is correctly treated as regular, not as a negative cone.

For B=0 the cap kills the cable fibre. Bridge B section 5's free-product
calculation forces genus zero and no genuine cable cones, and yields
D*=2(e-t+1). Combining with D*=4+k gives k=6-2t and precisely the
three even-k profiles. This uses no division by B and no zero-order cone.

The full star has exactly t companion components, with all retained
solid-torus leaves restored. A leaf is a regular filling of base degree
one and fibre degree n_i. Hence D_i=n_i(q_i+r_i), L_i=n_i q_i,
sum D_i=8 and sum L_i=4+k. Prime companion orders divide 2 and 7;
embedded integral homology permits at most one of each. Direct Euler
multiplicativity yields 9r=5q+14-7 epsilon_2-12 epsilon_7. This is
componentwise and independent of G. When r=0, q=1 and h0 acts as a full
D-cycle; x^2=h0 excludes even D by sign. No unjustified parity condition
was applied to r>0 records.

## Independent arithmetic reconstruction

I enumerated total degree D=1,...,8 first, then its divisors n, setting
base degree d=D/n and considering leaf count r=0,...,d-1 and q=d-r.
For each pair of cone indicators I tested the rational orbifold identity

    1-epsilon_2/2-6epsilon_7/7 = -5d/14+r.

This differs from the author's q/r integer-equation enumeration. Subject
to ordinary parity it yields precisely (L,D)=(1,1),(3,3),(5,5),(7,7),
(4,7),(5,8), with respective nonordinary records (q,r,n)=(4,3,1)
and (5,3,1). Combinations with replacement of t records were then tested
against the full sums, avoiding the author's ordered Cartesian product.
Exactly one profile survives at each of j=5,13,21: k=1,t=2,v=1, with
(L,D)=(4,7)+(1,1). All other profiles, including every B=0 profile, fail.

A short independent hand check is that D-L is zero for every ordinary
record and three for each nonordinary record. The required total is 4-k.
Thus k=4 or k=1 are the only possible profiles. At k=4, t=1 would require
one ordinary degree-eight record, excluded by parity. At k=1 exactly one
nonordinary record is required; (5,8) leaves no degree for the second
component, whereas (4,7) leaves exactly (1,1). This reproduces the census
without an enumeration. The equation-only record (q,r)=(8,6) has D>=14
and cannot enter the degree-eight star.

## Decisive same-edge lattice reconstruction

Choose one actual edge torus and its sheet stabilizer Lambda in the
positive (m0,ell0) lattice Z^2. This is one cover of the common torus,
not independently chosen lattices from two Seifert descriptions. Its index
is L=nq. Since N=e/gcd(e,B)=1, hC fixes the missing sheet. Centrality
inside the connected cable action makes hC fix every sheet of that cable
component, in particular the chosen edge sheet. Thus hC belongs to Lambda.
On the connected companion component h0 has constant cycle length n;
hence n h0 belongs to the very same edge stabilizer. Conjugating paths
inside the respective pieces does not change these central fibre elements;
the peripheral lattice is abelian. No centrality in the entire knot group
is asserted or needed.

The marked slopes are hC=(a,2) and h0=(14,1). Their scaled determinant
is n(a-28)=-nj, nonzero for every current j. Therefore the sublattice
generated by hC and n h0 has index nj and lies in Lambda. Index
multiplicativity gives nq | nj, equivalently q | j. In the sole arithmetic
profile q=4, while j=5,13,21 are all odd. This is a genuine incompatibility
of the actual covering lattice and eliminates every arithmetic survivor.

## Controls, scope and dependency minimization

The hostile (q,r)=(4,3) companion with D/L=7/4 is retained, not rejected
by the false 5/3 bound. The new obstruction is its marked gluing index.
The source-specific input is the original plane's S3 boundary and full
marked torus star; no such premise is provided by the dimension-three
control, so no dimension-free inversion claim is inferred. Abstract curve
and cap records alone do not supply an actual Keller source.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: the lattice divisibility lemma applies
whenever the stated same-edge covering and N=1 premises hold.
UNNECESSARY DEPENDENCIES: e=3; C414 section 4; the G<=2 exclusion inside
the six-cell proof; the stronger companion bounds. C414's detailed cusp
ceiling is unnecessary beyond its reviewed literal level range here.
NON-CLAIMS: e>=5, I>=2, other degree profiles, reducible support,
unrestricted JC2, or formal verification. Existing scoped source reviews
are reused rather than every older geometric dependency re-audited.
REOPENING CONDITION: a changed decisive lattice map or source premise
requires a fresh scoped review; no present missing bridge was found.
