# Fresh review: irreducible r=1 wall degree descent (Astra `r1-wall-closure.md`)

Reviewer: Opus (fresh, not the author), 23 Sep 2026. Frozen input: `r1-wall-closure.md` at
8910abf8, sha256 4e0073c5...5d5185, and `assembly.md` s.3; HEAD 742968e3. Check: `check_r1_descent.py`.

## Card
1. Verdict: INDEPENDENT-PASS-WITH-SCOPE.
2. Scope: COMPLETE irreducible D, A1-normalized, with a birational polynomial parametrization (I1/G0 input).
3. Proved: r=1 (m | n) reduces by target shears (U,V-cU^k) and swaps to a line or to r'>=2.
4. Descent: deg p + deg q strictly drops, so termination. The terminal state has m<n, m not dividing n.
5. Line terminal: closed by C/242 [IPWS] (a fibre of a target coordinate). The author's meridian argument is also valid.
6. Preserved: Keller, mu, A_F -> Theta(A_F), completeness, irreducibility, I, MB, local analytic types, Y, M_j, hM, f_j, a_j.
7. Not preserved: m', r, s, generic/special infinity, SP/Puiseux labels, rigidity stratum. They are recomputed, not transported.
8. Leaves: the terminal source enters the existing r>=2 cells. Some of them are RED (I.MB1.np, I.MB2 m'>=2 with H2, rigid coprime rows).
9. Excluded from scope: reducible D (an r_i=1 component in II.2.b stays in R7), closure of any RED cell, and any bound on F's degrees.
10. Example: A_(Theta G) computed independently equals Theta(A_G) = {V^2=U^3} for a (2,4) r=1 nonproper curve.

## (1) One step
Take m=deg p<=n=deg q, m|n, k=n/m and c=lc q/lc p^k. Then deg(q-cp^k)<n because the top terms
cancel, and deg p is unchanged. Theta(U,V)=(U,V-cU^k) is a polynomial automorphism with
det DTheta=1. So Theta o F is polynomial with Jacobian det J(Theta o F)=det J F (Keller), and
C(P,Q-cP^k)=C(P,Q), so mu is unchanged. Theta is a homeomorphism, so F is proper over a
neighbourhood of b exactly when Theta o F is proper over one of Theta(b), which gives
A_(Theta o F)=Theta(A_F)=Theta(D) (complete and irreducible). Theta o nu is birational onto Theta(D) and is its
normalization. Swaps preserve the sum, and the case m=n uses k=1. The sum strictly drops. Confirmed.

## (2) Termination and the terminal states
The sum is a nonnegative integer, so the process terminates. At a stop with both degrees positive,
m<n (m=n would allow k=1), and m does not divide n. So r=m/gcd(m,n)>=2 (r=1 would mean m=g divides n) and
s>r, gcd(r,s)=1. If a coordinate becomes constant, birationality of A1->D forces the other
to have degree 1, so D is a line. A shear can drive q to a constant while deg p>=2 only if D is a line
parametrized with degree >=2, which contradicts birationality. So that path does not occur. If deg p=1, then q lies in
C[p], and the shears straighten D into a line. All four examples in the check follow this pattern,
and each step keeps the resultant factor at multiplicity 1 (birational).

## (3) Terminal leaves (FA/01, FA/06 s.2, FA/11 s.2-3; proof-graph)
* Line: `C_20260921_COORDINATE_DISJOINT_UNION_EXCLUSION` [IPWS, C/242] applies directly, since D is the
  zero fibre of the target coordinate V-const. The author's own argument is also sound once one fact
  is supplied. A generic point b of D has a preimage a. Otherwise F(A2) would miss a curve h=0, so the polynomial
  h o F would have no zeros, hence be constant, which contradicts dominance. A small meridian at b lifts to a closed loop near
  a, where F is locally biholomorphic, so it fixes a sheet. pi_1(A2-line)=Z is transitive on mu sheets, so mu=1. The note leaves this preimage fact implicit (assembly s.3 cites the Euler ledger).
* r'>=2, m'=1: I.1 / I.MB1.cop / coprime I.MB2 rows. r'>=2, m'>=2: I.2 / I.MB1.np / I.MB2 m'>=2.
  The FA/06 split invariants I and MB are intrinsic to the affine curve and preserved by Theta. The
  RED r=1 cells are MB with I>=1, because I.U and I.MB0 are closed for any r. A line is unibranch, so from
  those cells the line exit cannot occur, and the terminal state is always r'>=2 at the same I, MB and source data.
* "Covered" means the terminal source has a leaf of the tree. It does not mean the leaf is CLOSED.
  I.MB1.np, the I.MB2 m'>=2 rows (with audit hole H2) and the rigid coprime rows stay RED/COND.

## (4) Keller data under a target automorphism
The integral closure of C[P,Q-cP^k]=C[P,Q] in C(x,y) is unchanged. So Y, X=Y\M, the missing primes
M_j, hM, Ysm, Mj_A1, the normal indices a_j and the ramification indices are literally the same, with
pi'=Theta o pi. The residue degrees f_j of M_j -> C are unchanged because Theta: C -> Theta(C) is an
isomorphism. The complement cover over A2\D is carried isomorphically. Finite singularities of D and their
analytic branch data (b_y, mult, I) are preserved. Nothing at infinity is preserved: the P2 closure, the
Puiseux data at infinity, the generic/special infinity type, m', r, s, SP labels and canonical rigidity
all change. The note says this (l.31-33, l.87-100), and that restriction is load-bearing.

## Test (independent oracles)
G=H o (x,xy) with H(U,V)=(V^2,U+V^4+V^3) finite. By Jelonek's minimal-polynomial criterion,
A_G={U^4-U^3-2U^2V+V^2}, the image of (t^2,t^4+t^3) (the C/146 r=1 control), recomputed
from scratch. For Theta(U,V)=(U,V-U^2), the same oracle gives A_(Theta o G)={U^3-V^2}. This equals Theta(A_G), the
cusp (t^2,t^3), which has r=2. Descents: (4,12)->(4,6); (2,6)->(2,4)->(2,3); (2,6)->...->line.

## Defects (non-blocking)
D1. The line terminal: cite C/242, or add the preimage fact above. The "generic meridian fixes a
    retained sheet" step is otherwise unsupported in the note. D2. Statement item 2 should read
    "coprime m'=1 or nonprimitive m'>=2 with r'>=2". The leaves are those r>=2 cells, possibly RED.

Integration: I.0.b / I.MB1.np "r=1 with m>=2" / I.MB2.np.r1 can go as an independent residual; each member
re-enters the tree at r'>=2 with I, MB and source data unchanged. No RED cell closes; no status changed here.
