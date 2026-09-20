# D0 checkpoint 2: every balanced three-layer constructor fails

Date: 2026-09-20. Author: GPT-6 Astra Pro, assigned D0 frontier lane.
Status: AUTHOR-PROOF; fresh independent Luna review pending.
Novelty: NOVELTY-UNRESOLVED; elementary synthesis/generalization of the
existing weight-halfspace and legal end-subtraction mechanisms, not a claim
of historical priority. No unrestricted JC2 result or counterexample.

Source checkpoint: 76bd9de6aee4be9c1b97cc2e342a0fe964fc8a8d (D0/01).
Live synchronization: main 1cf68a48dfe6f7d2c3a504630993811192ee238e,
then 52a8ef04c880e50d637ef9ae34dcad4b21f93bf3 before this write. Comparisons
and the changed graph/PLAN patch were read. The changes add E packets and a
scoped cyclic-boundary review; none changes the Poisson dependencies here.
Only the assigned D0 directory is written.

## 0. Construction change and exact claim

The first attempt had one negative and one positive weight layer. Its exact
critical algebra is D0/01. The changed attempt inserts an ARBITRARY
nonconstant zero-weight profile C(w), not a bounded-degree correction:

    F=q^(-a)H(w)+C(w)+q^b K(w),                         (1)

where n>=2, a,b>=1, H,K are nonzero polynomials, C is arbitrary, and
T^ceil(a/n) divides H, with T=w(w-1). These conditions make F a literal
element of B_n=C[q,w,r]/(q^n r-T). There is NO degree bound on H,K,C or G.

THEOREM BT. No G in B_n satisfies {F,G}=kappa for any kappa in C*.
This includes every constant, repeated-root, shared-root, and degree-drop
stratum satisfying the displayed nonzero H,K assumptions.

The theorem excludes the whole balanced three-layer family, not every
three-layer polynomial: two negative layers and one positive layer, or one
negative and two positive layers, remain outside BT. Nor does BT by itself
exclude rational G or arbitrary native Q not descending from B_n.

CONSUMER: POISSON_BRACKET_ONE is narrowed beyond D0/01; its
POISSON_COUNTEREXAMPLE child cannot be supplied by any (1). No A0/B0/C0/E
parent is removed. The exact construction to try next must have more than
one negative or more than one positive weight layer; merely increasing the
profile degrees or adding C(w) cannot repair this construction.

## 1. Ring, bracket and halfspace lemma, rederived

In the faithful localization, B_n[q^(-1)]=C[q,q^(-1),w], and

    {q^i A(w),q^j B(w)}
      =q^(i+j+n-1)(i A B'-j A' B).                    (2)

Weight-k membership is T^max(0,ceil(-k/n)) | A. This follows directly from
r=q^(-n)T and the C[T]-basis 1,w of C[w]; see D0/01 for the literal
representative q^(nm-a)r^m(H/T^m), m=ceil(a/n).

LEMMA W (existing X1 theorem, reconstructed here). Every coordinate of a
bracket-constant pair has both positive and negative weights after its scalar
constant is removed.

For the nonnegative case let k>=0 be the lowest weight of a nonconstant F.
If k=0 its coefficient H is nonconstant after scalar removal. A mate G must
have lowest weight ell<0, since otherwise every bracket weight is >=n-1>0.
Its coefficient K is divisible by T and has degree e>=2. The unique lowest
bracket coefficient in (2) is nonzero and nonconstant: when k>0 its leading
coefficient is proportional to k*deg K-ell*deg H>0; when k=0 it is
-ell H'K. A lowest bracket weight different from zero cannot give the
constant, and at weight zero the coefficient is nonconstant. Contradiction.

For the nonpositive case, if G also has all weights <=0, evaluate at
p_0=(0,0,0). A weight-nonpositive polynomial has no q-linear term there;
the other bracket coefficients vanish except {q,r}=-1. Thus the bracket
vanishes at p_0. Otherwise let ell>0 be the highest weight of G and k<=0
the highest of F. For k<0 the coefficient H has degree >=2, and the unique
highest coefficient kHK'-ell H'K is nonzero and nonconstant, its leading
coefficient having sign k*deg K-ell*deg H<0 after removing the nonzero
complex leading scalars. For k=0 it is -ell H'K at strictly positive
weight ell+n-1. Again it cannot equal a nonzero constant. This proves W.

This argument is algebraic; the signs refer to the integer multiplier of
nonzero leading coefficients, not an ordering of C.

## 2. Two finite legal descent lemmas

LEMMA P1. Any element F of B_n with maximum positive weight exactly 1 has
no polynomial mate, irrespective of its entire zero/negative tail.

Proof. A mate has highest weight d>=1 by W. Write the top coefficients of
F,G as qK(w), q^d L(w). The unique highest bracket weight is d+n>0, so

    K L'-d K' L=0.

In C(w), (L/K^d)'=0, hence L=lambda K^d for a nonzero constant lambda.
The GLOBAL POLYNOMIAL target shear

    (F,G) -> (F,G-lambda F^d)                            (3)

preserves kappa and strictly lowers maxwt(G). W forces the new maximum to
remain a positive integer. Repetition is impossible. This is genuine finite
integer descent, not truncation of a formal inverse. QED.

LEMMA NS. Suppose F has minimum weight -a, with a>=n-1, and the lowest
coefficient H has a root whose multiplicity is relatively prime to a.
Then F has no polynomial mate. In particular, depth a=n and a simple root
of H suffice.

Proof. A mate has minimum weight -c with c>=1 by W. The unique lowest
bracket weight n-1-a-c is negative. If E is its lowest coefficient, (2)
therefore gives

    -a H E'+c H' E=0.                                 (4)

At the specified root, a*ord(E)=c*ord(H); relative primeness forces a|c.
Write c=ma. The rational function E/H^m has zero derivative, so E=lambda H^m.
Subtracting lambda F^m from G removes its lowest layer and strictly decreases
its positive depth c. The unchanged F still satisfies the hypotheses. W
prevents the process from ending at a nonnegative minimum. Integer descent
is again impossible. QED.

The inequality a>=n-1 is material: it guarantees that (4) is a homogeneous
vanishing row at every iteration. It must not be dropped for arbitrary n.
NS generalizes the simple multiplicity/target subtraction mechanism, not the
whole composite-depth problem. It is compatible with U4's B_2 (4,6)
proper-power controls, whose lowest coefficients have no coprime root
multiplicity.

Every shear in (3), or its negative-end counterpart, has the literal inverse
(U,V)->(U,V+lambda U^m). Thus no localized or noninvertible target change
is used. The bracket is preserved by {F,F^m}=0.

## 3. Complete proof of BT, including both boundary origins

If b=1, use P1; K may be any nonzero polynomial.

Assume b>=2. At each point

    p_e=(q,w,r)=(0,e,0),   e=0,1,

q,r are local parameters. The differential of q^n r=w(w-1) at p_e gives
dw=0 because n>=2 and 2e-1 is nonzero. A nonzero q-linear term can only
come from weight 1, and a nonzero r-linear term only from weight -n.
This can also be checked monomial by monomial in the unique normal form
A(q,r)+w B(q,r); w-e has order at least n+1 in (q,r).

The term C(w) has zero differential. The positive term q^b K(w) has zero
differential since b>=2. If a!=n, the negative layer has neither weight 1
nor weight -n and also has zero differential. Thus dF(p_e)=0, contradicting
a bracket mate.

If a=n, the negative term is the literal polynomial r*H(w)/T(w). Its
r-linear coefficient at p_e is (H/T)(e). If this coefficient vanishes at
either origin, that origin is a critical point and again no mate exists.
Otherwise H has a simple root at both 0 and 1. Lemma NS applies with a=n.
This covers all possibilities and proves BT. QED.

BT is not a claim that every member has a critical point: the b=1 and NS
branches are global polynomial-mate obstructions, not critical-point claims.

## 4. A stronger native conclusion for a large subfamily

BT rules out descended polynomial mates. The following separate theorem
produces actual critical points with qHK!=0, and therefore excludes every
native polynomial mate after decoding, whether descended or not.

Put g=gcd(a,b), alpha=a/g, beta=b/g, s=alpha+beta>=2. For each distinct
root z_i of HK let h_i=ord_i(H), k_i=ord_i(K). Suppose

    s does not divide h_i-k_i for EVERY i,
    s does not divide deg H-deg K.                       (5)

Then for EVERY polynomial C the function (1) has a critical point with
qHK!=0. There is no bound on deg C.

Proof. Set c=C' and W=bKH'+aHK'. On qHK!=0 the critical equations are

    bK q^(a+b)=aH,
    W+bK c q^a=0.                                      (6)

Their exact compatibility eliminant is

    R=W^s-(-1)^s a^alpha b^beta H^alpha K^beta c^s.      (7)

The reduced exponent s, not a+b, is essential. If c and W are nonzero at
a proposed root, compatibility of q^(a+b)=U and q^a=V is U^alpha=V^s.
Since gcd(alpha,s)=1, this is necessary AND sufficient: first construct
z=q^g with z^s=U,z^alpha=V using Bezout integers, then choose any g-th root
of z. If c=0 at that root, (7) forces W=0 and any q solving the first
equation in (6) solves both. No zero stratum is divided away.

Let M=deg H,N=deg K and t=# distinct roots(HK)>=2. At z_i, W has EXACT
order h_i+k_i-1: its leading nonzero multiplier is b h_i+a k_i>0.
For c!=0, cancellation between the two terms in (7) at z_i could occur
only if

    beta h_i+alpha k_i=s(1+ord_i c).

Modulo s, this is equivalent to h_i=k_i mod s, excluded by (5). Hence
ord_i R <=s(h_i+k_i-1). At infinity deg W=M+N-1, with nonzero multiplier
bM+aN. Cancellation of the two highest terms could occur only if
beta M+alpha N=s(deg c+1), which requires M=N mod s. Thus

    deg R >=s(M+N-1),
    sum_i ord_i R <=s(M+N-t).                           (8)

The polynomial R is nonzero and has at least s(t-1)>0 zeros counted with
multiplicity away from HK. When c=0 identically, the same conclusion follows
directly from R=W^s and the same degree/order count. Every such root supplies
an actual critical point by (6). This proves the theorem, including repeated
eliminant roots and common roots of H,K compatible with (5). QED.

For the D0/01 exact-endpoint control

    n=2, a=4, b=3,
    H=w^2(w-1)^6, K=w^5+2,

s=7. The root multiplicity differences are 2,6,-1,-1,-1,-1,-1, and the
degree difference is 3. All satisfy (5). Consequently NO choice of C(w),
of ANY degree, repairs this construction: (8) forces at least 42 eliminant
zeros counted with multiplicity away from HK. This is an actual all-support
failure of the changed construction, not just the old C=0 control.

## 5. Literal native adapter and its limits

Retain D=1+x^n y, q=xD, w=D^n and the finite polynomial r from D0/01.
If H=T^m h, m=ceil(a/n), the native first coordinate is precisely

    P=(q^(nm-a)r^m h(w)+C(w)+q^bK(w))/n.                (9)

This is a polynomial with only the nonzero scalar n in its denominator.
The exact chain rule is J_xy(A(phi_n)/n,B(phi_n))={A,B}(phi_n).

The off-HK critical points supplied by (5)--(8) have w!=0,1. Their n native
lifts are exactly

    D0^n=w0, x0=q0/D0, y0=(D0-1)D0^n/q0^n.

All denominators are nonzero at these points, and dP vanishes there. Thus
(9) has no arbitrary polynomial Jacobian mate under hypothesis (5).

The critical-origin branch a!=n,b>=2 also transfers directly: p_1=(0,1,0)
is phi_n(0,0), so P has a native critical point there. By contrast p_0 is
not in the image of phi_n; do not use p_0 alone as a native witness.

Outside these critical cases, BT alone only rules out a G in B_n. The
normalized field trace of an arbitrary polynomial Q in C[x,y] need NOT be
regular on B_n. An exact warning is

    (1/n)Tr_(C(q,D)/C(q,D^n))(y)=-w/q^n=-r/(w-1).

It has a pole on the w=1 boundary. Thus polynomial trace descent is NOT
silently imported. A no-rational-mate obstruction does transfer by trace;
that is a separate statement, not a consequence of BT.

## 6. Changed search mechanism and first remaining implication

A surviving surface pair must have both signs in every coordinate and in
every nonzero constant linear combination. BT adds: each such element has
at least two distinct strictly positive OR at least two distinct strictly
negative weights. A zero-weight interpolation profile cannot supply that
missing multiplicity of layers.

At p_0,p_1 a submersion also needs a nonzero weight-1 or weight-(-n) linear
coefficient. Combined with P1 and NS this gives a concrete changed family:
keep a proper-power negative bottom (for B_2, composite depth such as 4),
add a separate boundary-linear layer, and keep positive maximum >=2.
For example the ambient four-layer shape

    q^(-4)H(w)+q^(-2)T L(w)+C(w)+q^bK(w), b>=2,

or

    q^(-4)H(w)+C(w)+q A(w)+q^bK(w), b>=2,

escapes BT as a SHAPE. It is not asserted to have a mate or even to be a
submersion. The missing implication is to construct a finite G solving ALL
bracket rows with the exact T-divisibilities, not merely to remove the
critical points or pass the endpoint equation. No dense support cap is raised.

## 7. Independent Luna obligations and provenance

- Independently reconstruct W, P1 and NS, including constants, arbitrary K,
  the sign n-1 in the bracket weight, and the strict integer descent.
- Check the full first jets at BOTH boundary origins, especially a=n versus
  a!=n; retain the fact that only p_1 is an immediate native preimage.
- Rebuild eliminant (7) from (6), test gcd(a,b)>1, c=0, W=0, shared roots,
  repeated roots and the exact no-leading-cancellation hypotheses (5).
- Replay the exact-endpoint (a,b)=(4,3) example with arbitrary symbolic C'
  and check the 42 lower bound from degree and local orders, not sampling.
- Verify the native chain rule and the non-polynomial trace control before
  proposing any unrestricted native-mate conclusion.

Additional sources read at D0 checkpoint 1 or live descendant:
research/r16-u4-weighted-jung-20260916/01-negative-end-reciprocal-obstruction.md
(blob 7b44f100ee84516075a6213502e4abe7194cfa89), and the live U4/U3 graph slice.
The existing U4 n=2 endpoint and prime-depth results are credited, not claimed
as discoveries here. P1/NS are exact source-level end-subtraction arguments;
no external automorphism theorem or unreviewed universal Jung lemma is used.

Executed: written algebra and GitHub reads/comparisons/writes. NOT executed:
CAS, gate, Lean, independent review. All counts here are consequences of the
written proofs, not computational receipts. A search of primary literature
on Danielewski/etale/pseudo-plane constructions supplied comparison leads,
not a theorem imported in this packet or a verified novelty claim.
