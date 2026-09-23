# Every odd local cusp orbit: homology from three cycle counts

24 September 2026. **AUTHOR-PROOF; fresh independent review pending.**
Frozen predecessor: `b794342fa841c334ce01bfaa8ede6cc9bb63f774`.
This removes BOTH the full-product and single-nontrivial-meridian-cycle
hypotheses of the previous packet. It does not remove the isolated T(2,n)
cusp, odd local orbit degree, or actual-source link hypotheses.

## Theorem OP

Let n>=3 be odd, k=(n-1)/2, and let rho be ANY transitive permutation
action of G_n=<a,b | (ab)^k a=b(ab)^k> on N odd sheets. No restriction is
placed on the meridian cycle type or on the cycles of c=ab. Set

    c=ab,         x=c^k a,          h=c^n=x^2.

Let B be the set of orbits of the central permutation h, and let a0,c0,x0
be the induced permutations of B. For any permutation v let z(v) denote
its number of cycles INCLUDING fixed points. Let M be the connected
branched cover of S3, branched over T(2,n), obtained using the ACTUAL
meridian-power fillings. Then

    dim_F2 H1(M;F2) = z(x0)+1-z(a0)-z(c0).                  (OP)

Equivalently, let r=|Fix(x0)| and let g be the genus of the closed Seifert
base. Then

    dim_F2 H1(M;F2)=2g+r-1,     r odd and positive.          (OP')

The right side is always a nonnegative even integer. Hence every odd
local cusp orbit of an ACTUAL plane Keller normalizer necessarily has

    g=0, r=1,   or equivalently   z(x0)+1=z(a0)+z(c0).       (KOP)

A positive value rejects the orbit by the reviewed finite-cyclic local
link condition. A zero value gives NO general existence or inversion
conclusion; odd-primary torsion and global compatibility may still fail.

The source contract is a full local ramified divisor equal to this one
cusp and its actual connected sheet orbit. Additional active branches
through the point are not silently omitted. N is local orbit degree,
not global field degree. Inactive decorations away from this local link
do not change the argument. Even-degree orbits require a different test.

## 1. Central orbits and the true base

The identity x^2=c^n and equivalent torus-knot presentation were proved
in proof.md. Thus h is central. A central permutation in a transitive
action is semiregular: if a power fixes one sheet, it fixes every sheet.
Consequently all h-orbits have one length d, the permutation order of h.
Since d divides odd N, both d and N0=N/d are odd.

The cover of the knot exterior inherits its Seifert fibration, with fibre
degree d and base degree N0. This remains valid for a non-Galois cover:
connectedness and centrality make the lifted regular-fibre degree constant.
On B, x0 is an involution and c0^n=1. The cone generators of the base
D2(2,n) are x0 and c0^(-k). Since gcd(k,n)=1, c0 and c0^(-k) have the
same cycles. The boundary generator is a0=c0^(-k)x0.

Let cx=z(x0), cc=z(c0), ca=z(a0). The underlying exterior-base surface has

    chi = cx+cc-N0,             number of boundaries = ca.

This follows by removing disks about the two cone values, lifting the
resulting unbranched surface cover, and putting back one disk for every
cycle at each cone. Filling the ca outer boundaries closes the base;
therefore its genus g satisfies

    2-2g-ca = cx+cc-N0.                                  (1)

Since x0 is an involution on odd N0 letters, r=2cx-N0 is odd and at least
one. This identifies all counts intrinsically from the SAME local action.

## 2. All additional fibre multiplicities are odd

Above the order-two target fibre, x0 fixed points give precisely r source
fibres of order two; x0 two-cycles give regular fibres. Above the order-n
fibre a base cycle of length l gives order n/l, which is odd because l
is an odd divisor of n. These are unbranched exterior-cover calculations.

The meridian fillings require more care because h can permute cycles of a.
A boundary torus corresponds to an orbit of the peripheral group <a,h>.
On such an orbit, a has t cycles of a common length L, and h acts transitively
on the t cycles. Here t divides d. The boundary-cover degree is Lt.
Its actual filling slope is a^L, and its primitive regular fibre is h^d.
In the primitive target basis (a,h), their intersection upstairs equals

    |det((L,0),(0,d))|/(Lt) = d/t.                         (2)

Thus the filling extends the Seifert fibration by a fibre of order d/t,
which is odd. This explicitly includes the original fixed-sheet cycles;
they are not dropped from the branched filling. No arbitrary cap slope is
substituted. The equality (2) also shows why calling every filled fibre
regular would be incorrect, but irrelevant to parity once d is odd.

The closed M therefore has orientable base genus g, exactly r even-order
fibres, each of multiplicity two, and otherwise only odd-order fibres.

## 3. Abelianization and the cycle-count formula

Using a section off the exceptional fibres, the homology relations are

    alpha_i q_i + beta_i h = 0,        sum_i q_i + b h = 0,

together with 2g free surface generators; gcd(alpha_i,beta_i)=1. At any
one of the r order-two fibres beta_i is odd, so modulo two h vanishes.
Every odd-order fibre then kills its q_i. The r remaining q_i have only
one sum relation. Hence dim_F2 H1=2g+r-1. Neither b nor any Euler-number
formula is assumed. Substituting (1) and r=2cx-N0 gives cx+1-ca-cc,
proving (OP).

Because g>=0 and r is positive odd, the dimension is even and vanishes
exactly at g=0,r=1. The actual normalizer's finite-cyclic link homology,
supplied by the reviewed Theorem A/MLAT, permits dimension at most one.
It therefore requires dimension zero, proving (KOP).

## 4. Relation to the earlier result and controls

For full-cycle c and one e-cycle per meridian, c0 is a full cycle and
ca=N0-e/d+1. Equation (1) gives r+4g=(2e-N)/d, recovering theorem CS and
its necessary d=2e-N. The new result also applies when c has MANY cycles
or the meridian has several nontrivial cycles; its conclusion is the
cycle-count test, not the old full-product saturation formula.

Both controls survive correctly: the nine-sheet centre-three example has
(N0,cx,ca,cc)=(3,2,2,1); the nine-sheet non-full-product example with
H1=Z/3 has (9,5,3,3). Both give zero. Thus a non-full product is no longer
an admission gap for this parity test, but it is not automatically excluded.
The five-sheet cyclic trefoil cover has central order five, base degree one
and zero parity defect; it is also retained by the test.

## 5. Exact replay and remaining obligations

`odd_orbit_check.py` constructs lifted knot-relator and actual meridian-filling
chains via the unchanged check.py, separately from the Seifert cycle-count
formula, and compares their mod-two ranks. Executed: 22,103 comparisons,
including all transitive labelled N=3,5 actions for n=3,5,7,9 and all
involutions at each of four fixed nine-sheet product permutations with cycle
types (9), (3,3,3), (5,3,1), (7,1,1), at three compatible exponents each.
The two covering constructions agree in every test. This is an independent
behavioral calculation, not an independent reviewer or a universal proof.

The mathematical proof has no degree or exponent cutoff at its stated odd
scope. Fresh independent review is REQUIRED, especially of (2) and the
isolated actual-source cusp-link adapter. It is not performed by a second
execution of the author's checker. No Lean proof is claimed. The reviewed
MLAT and Theorem-A inputs and primary Seifert background are pinned in
proof.md; neither their scope nor their review status is broadened here.

Immediate consumer after review: compute the central blocks and three cycle
counts for EACH odd local orbit of a candidate R7 cusp action before expensive
Smith normal form or a higher-index scan. A positive defect rejects that
actual local profile at every ambient degree. Zero-defect odd orbits, even
local orbits, other singularity types and global source admission remain
open. This does not close all R7, row 8c, or JC2.
