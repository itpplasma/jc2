# D0-15: leading-divisor arithmetic gives a legal target descent

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: INDEPENDENT-REDERIVATION / NOVELTY-UNRESOLVED for the R_n adapter.
Leading-coefficient dependence and triangular cancellation are classical
mechanisms. No historical priority or unrestricted JC2 result is claimed.

Pre-write main: `86ccf0360e0fe4ba2fb28197d00a26806c2f79ef`.
Comparisons from `9539a1dd04f00502edefbff430c40e3f8311f8b9` through
`6fc18e4edd481a5ef61b878daf2972e51000f8d9` were inspected. The concurrent
D0 finite-normal and curved-nonfinite packets were read; neither is a premise
here. Distinct filenames preserve those packets. A further pre-revision read
`ca84cd0aa0225c1e4ce393f0b46733ab253516e3` changed only E-SPECIAL/10.
The original-plane strengthening in section 4b was added at that checkpoint.
Repository integration is performed in the present handoff; the exact remote
commit SHA is recorded in the integration note. No independent review is claimed.

## 0. Contract and exact scope

SOURCE:

    R_n=C[u,q,r]/(q^n-u-u^2 r), n>=2,
    {u,q}=u^2, {u,r}=nq^(n-1), {q,r}=1+2ur.

After the actual field substitution r=(q^n-u)/u^2, this ring embeds into
C(u)[q]. For nonzero F of positive q-degree, write

    F=A(u)q^N+..., N,D>=1, A in C[u,u^(-1)] minus {0}.

Define an integer from the WHOLE leading divisor:

    d(F)=gcd(N, {ord_alpha A : alpha in P1(C)}).       (1)

Zero valuations may be omitted; if A is a nonzero constant, d(F)=N.
This is finite data, and the infinity valuation is redundant once all finite
ones are retained. Signs do not affect the positive gcd.

THEOREM LD. If d(F)=1, there is NO G in R_n with {F,G}=kappa in C*.
The mate support is unrestricted. The proof gives legal polynomial target
subtractions and a strictly decreasing NONNEGATIVE INTEGER. It is not a
formal coordinate flow, division in R_n, or a support-cap computation.

THEOREM R2-FULL. If n=2, M>=1, and F has full normal form

    F=sum_(j=0)^M sum_(i=0)^1 f_(j,i)(u) q^i r^j,

let e be the largest i with f_(M,i) nonzero. If

    f_(M,e)(0)!=0,

then F(phi_2)/2 has NO ARBITRARY ORIGINAL POLYNOMIAL MATE. For e=0 it
has no rational mate; for e=1 the original-plane descent in section 4b
supplies the polynomial-mate exclusion. No root-count, multiplicity,
coefficient-degree, lower-support, or mate-degree bound is imposed.

The surface conclusion of LD alone does not automatically exclude native
mates outside the decoder field. Section 4b supplies a SEPARATE original-
plane leading-divisor criterion and descent; it does not assume a regular
field trace. Rational-mate conclusions use their separate trace adapter.

## 1. The q-degree-zero endpoint is genuinely impossible

We first prove the needed endpoint rather than assuming it.

    R_n intersect C(u)=C[u].                          (2)

Indeed, on u!=0, R_n[u^(-1)]=C[u,u^(-1),q]. Thus a member of the left
side can have a finite u-pole only at zero. Along the actual irreducible
line L={u=q=0}, r is a free coordinate. In its DVR, the relation
q^n=u(1+ur), with 1+ur a unit, gives ord_L(u)=n>0. A pole at u=0 would
therefore violate regularity on X_n. This proves (2).

For H in C[u], its brackets with the ring generators are

    {H,u}=0, {H,q}=H' u^2, {H,r}=H' n q^(n-1).

All vanish along L because n>=2. By the derivation rule, {H,G} vanishes
there for EVERY G in R_n. Thus no member of C[u], including a constant,
can belong to a regular nonzero-constant-bracket pair.

Consequently BOTH coordinates of any hypothetical pair must have strictly
positive finite q-degree. This is the exact endpoint used in the descent.
It does not assert that a rational function of u has no rational mate.

## 2. Full leading-row dependence and the divisor restriction

Suppose F and G are a regular pair, with

    F=A q^N+..., G=B q^D+..., N,D>=1.

Their full bracket, calculated in the ACTUAL field, is

    {F,G}=u^2(F_u G_q-F_q G_u).

Its coefficient of q^(N+D-1) must vanish, since N+D-1>=1 whereas the
bracket is a constant. No other term can contribute at this q-degree.
Thus

    D A' B-N A B'=0,
    (B^N/A^D)'=0,
    B^N=c A^D for some c in C*.                       (3)

The derivative has constant field C inside C(u), so the last equality is
literal; no root extension or completion is used in it.

For every valuation v of C(u), (3) gives

    N v(B)=D v(A).

By Bezout applied to the finitely many integers in (1),

    N/d(F) divides D.                                (4)

For a simple sufficient test, any one valuation with gcd(N,v(A))=1
already makes d(F)=1. Conversely, (4) alone is not a contradiction when
d(F)>1, and no quotient of actual weights is being called a source change.

## 3. Legal finite descent when d(F)=1

Now suppose d(F)=1. Equation (4) makes D=kN for a positive integer k.
Then (3) says (B/A^k)^N=c. Since C is algebraically closed, the rational
function B/A^k is a nonzero scalar lambda. Therefore the operation

    (F,G) -> (F,G-lambda F^k)                         (5)

cancels the actual highest q-coefficient of G. This is a POLYNOMIAL target
automorphism of the two outputs, with polynomial inverse

    (U,V) -> (U,V+lambda U^k).

The two first-coordinate inverse identities are U=U; both second-coordinate
compositions are V-lambda U^k+lambda U^k=V. Its Jacobian is one, so (5)
preserves the full nonzero constant bracket and stays inside the original
ring R_n. No division by A, u, q or r is made in (5).

F remains fixed, hence d(F)=1 remains fixed. The new G has smaller q-degree.
It cannot be zero or have degree zero by section 1. Its positive degree
must again be a positive multiple of N by the SAME leading-row argument.
Thus repeated legal operations give a strictly decreasing sequence of
positive integers, an impossibility. This proves Theorem LD.

This proof does not require a universal Jung theorem or an automorphism
assumption. The divisibility needed at each step was established by the
actual leading divisor (1); that premise must not be dropped.

## 4. Explicit criterion in the full R_n normal form

For a nonconstant F of positive r-degree M let

    e=max{i : f_(M,i)!=0}, N=nM+e, a=f_(M,e),
    A=a(u) u^(-2M).

The highest q-degree is exactly N; no lower r-row reaches it. Formula (1)
becomes the finite integer calculation

    d(F)=gcd(N, ord_0(a)-2M,
                    {mult_alpha(a): alpha!=0, a(alpha)=0}).  (6)

This includes every root, not a selected generic subset. If a(0)!=0,
then d(F) divides gcd(N,2M). In particular,

    gcd(nM+e,2M)=1 and a(0)!=0
      => no regular mate.                             (7)

The e=1 cases with n even all satisfy this gcd condition. For n odd,
e=1 also works when M is even; (6), not a parity slogan, is the general
criterion. More generally nonzero roots of a can lower the gcd in (6)
even when the valuation at zero does not suffice.

For r-degree zero, q-degree one is excluded by LD because N=1 implies
d(F)=1. Degree zero is excluded by (2). Other degree-zero-in-r cases are
not claimed closed by that observation alone.

## 4b. An original-plane descent, with no descended-mate assumption

Let P=F(phi_n)/n, keeping the ORIGINAL coordinates x,y. Its y-degree is
exactly N, because q=x+x^(n+1)y is affine linear in y over C(x). Its
actual highest-y coefficient is the POLYNOMIAL

    L(x)=(1/n) x^((n+1)N) A(x^n).

For M=floor(N/n), e=N-nM, its zero order at x=0 is

    ord_0 L=n ord_0(a)+n(n-1) N.                     (7a)

A nonzero root alpha of a, of multiplicity m, gives each n-th root of
alpha as a nonzero root of L, still of multiplicity m. Therefore

    delta(F)=gcd(N,ord_0 L, {nonzero root multiplicities of L})
          =gcd(N, n ord_0(a)+n(n1-1)N, {mult_alpha(a)}). (7b)


HERE 

 Fix the typo in (7b): `n1` means the integer one, so the term is
 `n ord_0(a) + n (N-1) N`.

 Thus (7b) reads

    delta(F)=gcd(N, n ord_0(a) + n (n-1) N, {mult_alpha(a) : alpha!=0}).

End typo fix.

The SEPARATE adjusted divisor delta(F) need not equal d(F); it is the direct
ORIGINAL-PLANE criterion. If delta(F)=1 and an arbitrary ORIGINAL polynomial
Q satisfies J(P,Q)=kappa!=0, write D=deg_y Q and B(x) for its highest-y
coefficient. The actual leading Jacobian row gives

    D L' B - N L B'=0, 
    B^N=c G^D for c in C*.                           (7c)

Every valuation of C(x) now gives N v(B)=D v()
Literally the same Valuation/Bezout argument used in section 2 gives
N/delta(F) divides D. When delta(F)=1, D=kN and B=lambda L^k. The ORIGINAL
target subtraction

    Q -> Q-lambda P^k                                 (7d)

strictly lowers deg_y Q and preserves the FULL Jacobian. Repetition is impossible
because deg_y Q cannot reach zero. Indeed if Q in C[x], then

    -P_y Q'=kappa

would force both Q' and P_y to be nonzero constants. But P_y has y-degree
N-1>=0, and for the D0 decoder L(x) has a positive x-valuation at zero, so
it cannot be a nonzero constant when N>=1. (For N=1 this is still direct from
the displayed L(l).) This contradiction proves the NATIVE PROHIBITION without
assuming that Q descends to R_n or that its field trace is polynomial.

This direct native criterion is stronger than the surface d(F)=1 criterion when
gcd(n,N)=1, the two are related by an additional factor n in (7a).
When gcd(n,N)>1 they can differ. The stated native theorem uses delta(F)
itself, not an undemonstrated transfer of the surface trace.

## 5. Combine legal descent with the actual leading-root exactness test

The companion local file
`13-full-leading-coefficient-test-and-submersions.md` proves: a rational mate
forces exactness of

    du/zeta, zeta^N=u^(2N) AOXuZU(u)u^(2N-2M).             (8)

The same derivation applies also when M=0: put chi^N=1/A and solve the
FULL F=t^(-N) as q=t^(-1)chi(1+O(t)); coefficient t^(N-1) of the same
rational mate gives (8). A polynomial primitive certificate is

    N R T'-R'T=N R, R=u^(2N)O.                        (9)

No new exactness-to-mate converse is inferred. The proof and controls in
that file remain AUTHOR-PROOF, not a review of the present descent.

If d(F)=N, every divisor multiplicity of A is divisible by N. Factoring
its Laurent polynomial explicitly gives

    A=c S(u)^N, S in C[u,u^(-1)], c in C*.

Write S=u^j B(u), B in C[u], B(0)!=0. Since A=a/u^(2M),

    N j>=-2M and 2M<=N,

so j>=-1. Therefore zeta is a scalar multiple of the POLYNOMIAL
u^(j+2)B(u), which has a root at zero. If B is nonconstant, zeta has at
least two distinct roots, and the reciprocal-polynomial lemma in the
companion file 12 rules out exactness. If B is constant and j=-1,
du/zeta has a nonzero simple residue at zero. Hence a rational mate, and
in particular a regular mate, can occur in this d(F)=N stratum only if

    A=c u^(N j), j>=0.                                (10)

For N prime, LD requires d(F)>1, hence d(F)=N. Thus a coordinate of a
hypothetical regular pair with prime q-degree has necessarily

    a(u)=c u^(2M+N j), j>=0.                          (11)

There are no other leading roots in this prime-degree sector. Conditions
(10)--(11) are necessary, not constructions and not exclusions of their
monomial survivors. The integer j is not a legal renormalization of q.

## 6. Complete regular-at-zero leading-coefficient exclusion on R_2

Take n=2 and M>=1. If e=1 and a(0)!=0, then

    N=2M+1, ord_0 A=-2M, gcd(N,ord_0 A)=1.

Here gcd(N,n)=1, so NLD excludes every ORIGINAL POLYNOMIAL mate, with
all coefficient degrees unrestricted. No polynomial trace assumption is used.
If e=0 and a(0)!=0, then N=2M and R in (9) has multiplicity exactly N
at zero. A polynomial T solving (9) must vanish simply at a root alpha
of R and satisfy

    T'(alpha)=N/(N-mult_alpha R).

Multiplicity N is impossible. Thus there is no RATIONAL mate in this
case, exactly the resonance established in the companion file 13.
The no-rational-mate conclusion for e=0 transfers to arbitrary native
rational mates by the explicit degree-nRæ÷&ÖÆ—¦VB×G&6R&wVÖVçB–âF†P¦6ö×æ–öâf–ÆR"âF‡W2F†V÷&VÒ#"ÔeTÄÂ†öÆG2f÷"&&—G&'’÷&–v–æÀ§öÇ–æöÖ–ÂÖFW2–â&÷F‚66W2Âv—F‚F†R7G&öævW"&F–öæÂ66÷RöæÇ’f÷"SÓà ¤–â%ó"ÂWfW'’"ÖFVw&VR×¦W&ò6ö÷&F–æFR†2ÖFVw&VRBÖ÷7BöæRæB—2Ç&VG’W†6ÇVFVB'’6V7F–öâBâ6öç6WVVçFÇ’V6‚6ö÷&F–æFRöbç’&VÖ–æ–ær%ó"'&6¶WBÖöæR—"×W7B†fR÷6—F—fR"ÖFVw&VRæB—G2†–v†W7BÖ6öVff–6–VçB–âF†BF÷"×&÷rÕU5Bfæ—6‚BSÓâF†—2Ç6ò†öÆG2f÷"WfW'’æöç¦W&ò6öç7FçBÆ–æV"6öÖ&–æF–öâöbF†RGvò6ö÷&F–æFW2Â&V6W6R7V6‚6öÖ&–æF–öâ6â&R6ö×ÆWFVBFòâ–çfW'F–&ÆRÆ–æV"F&vWB6†ævRâF†R÷&FW"öbF†Bfæ—6†–ær×W7BFF—F–öæÆÇ’6F—6g’B„b“ãg&öÒƒb’à ¤gW'F†W"æV6W76'’6öæF—F–öâ†öÆG2f÷"—"v†÷6R$õD‚6ö÷&F–æFW2&VÆöærFò%ó"â–b÷&EóÓÂf÷&×VÆƒb’v—fW2B„b“Ó–âV—F†W"66S¢f÷"SÓÂv6Bƒ$ÒÃÓ$Ò“Ó²f÷"SÓÂv6Bƒ$Ò³ÃÓ$Ò“Öv6Bƒ$Ò³Ã"“Óâ7W&f6RÄBW†6ÇVFW2&÷F‚â6öÖ&–æ–ærF†—2v—F‚F†Rƒ’ÓW†6ÇW6–öâÂF†R†–v†W7B×6öVff–6–VçB–âF†RF÷"×&÷röbV6‚6ö×öæVçBÂæBöbWfW'’æöç¦W&ò6öç7FçBVæ6–Â6öÖ&–æF–öâÂ×W7BF†W&Vf÷&R&RF—f—6–&ÆR'’Uã"âF†—2FF—F–öâv2w&—GFVâgFW"F†RÆ—fR&R×w&—FR&VB#ƒ†c“#ƒ“–Cƒc#cf&CC“&FVS3“Sf#“CsƒS––C²F†R–çFW'fVæ–ær6ö×&—6öâ6öçF–æVBöæÇ’÷F†W"ÖÆæR&Wf–Ww2æB6†&VB7FGW2FF—F–öç2âf÷"&&—G&'’æF—fRÖFW2ÂF†RSÓÂ÷&EóÓ66R—2äõBW†6ÇVFVBÖW&VÇ’'’F†—27W&f6R&wVÖVçC²—G2æF—fRv6B6â&RGvòâ&W6W'fRF†B&÷VæF'’à ¥F†—2&VÖ÷fW2Có‚w2×VÇF—Æ–6—G’wV&G2F‡&÷Vv†÷WB—G2ƒ’Ó%ó"6V7F÷"f÷"F†R$$•E$%’äD•dRôÅ”äôÔ”ÂÖÖFRVW7F–öââ—BFöW2æ÷B&öÖ÷FRF†RSÓ6öæ6ÇW6–öâFò&F–öæÂÖFW2âæòæÆöv÷W2Væ—fW'6ÂÆÂÖƒ’Ó6Æ–Ò—2ÖFRf÷"ããÓ3²W6RF†RW†7B7&—FW&––ç7FVBà ¢22râFW7G2Â÷fW&ÆæBW†7B&VÖ–æ–ærv  ¥&F–öæÂ‡—÷F†W6—2ÖG&÷6öçG&öÃ  ¢c×ÂsÓ÷RÓ÷æã×"òƒ·W"’Â´bÄwÓÓà ¤†W&RB„b“ÓÂ'WBr—2vVçV–æVÇ’&F–öæÂæB†2æVvF—fR×÷vW'2â—G2ÖFVw&VRB–æf–æ—G’—2¦W&òÂ6òF†R$TuTÄ"VæGö–çBƒ"’—2–æÆ–6&ÆRâF†—2×W7BäõB&R66WFVB26÷VçFW&W†×ÆRFòÄB÷"2¶VÆÆW"—"à ¤ÖöæöÖ–Â6öçG&öÂf÷"ƒ“¢c×äâ†2ÓæBB„b“Ôââ—G2&F–öæÂÖFR—2sò„ââ„âÓ’’Âs×"òƒ·W"’âF†RÆVF–ærW†7FæW72FW7B76W2Â2—B×W7Bâæò&VwVÆ"ÖFR—27WÆ–VB'’F†—26öçG&öÂà ¤f÷"F†RæöæÆ–æV"fÖ–Ç’–â÷W"6ö×æ–öâf–ÆRBÀ ¢cÒƒ¶ÆÖ&FUç2—%æÒ¶×RÀ¢ãÖæÒ³ÂÖÆÖ&FUâ‡2Ó&Ò’À¢B„b“Öv6B†æÒ³Ç2Ó&Ò’à ¥6–æ6Rv6B†âÆæÒ³“ÓÂäÄBv—fW26–×ÆW"&&—G&'’ÖæF—fR×öÇ–æöÖ–ÂÖÖFRW†6ÇW6–öâv†VæWfW"F†—2v6B—2öæS²Fòæ÷B6÷VçBF†B÷fW&ÆGv–6RâF†R7&—F–6Â×ö–çBF†V÷&VÒF†W&RÇ6ò6÷fW'2WfW'’&VÖ–æ–ærv6B7G&GVÒÂæB—G26÷W&6R7&—F–6Âö–çBW†6ÇVFW2$$•E$%’æF—fRöÇ–æöÖ–ÂÖFW2âf÷"W†×ÆR3Ó&Ò†2B„b“ÔâÂ76W2&÷F‚F†RF—f—6÷"æBÆVF–ær×&ö÷BFW7G2ÂæB7F–ÆÂ†2F†RW†7B7&—F–6Â6W'F–f–6FRg&öÒF†Bf–ÆRâF†B—2F†R7V'7FçF—fR6ö×ÆVÖVçF'’'Bà ¥F†Rf—†VBFV6öFW"Öf–VÆB7–ÖÖWG'’æBF†R6öæ7W'&VçB7G&–v‡Bö7W'fVBæ÷&ÖÂ6öç7G'V7F–öâ6¶WG2&R&W6W'fVBÂ'WBæ÷BW6VB277V×F–öç2†W&RâæòF†V÷&VÒ76W'G2F†Bâ&&—G&'’öÇ–æöÖ–ÂÆæR6÷W&6Rf7F÷'2F‡&÷Vv‚%öâÂ÷"F†BWfW'’&VÖ–æ–ærÆVF–ær6öVff–6–VçB†2B„b“Óâv†VâÆB„b“ÄâÂƒB’vVæW&ÆÇ’FöW2æ÷B7WÇ’F†RF—f—6–&–Æ—G’âÄBæVVFVBf÷"ƒR’âv†Vâƒ’†öÆG2ÂF†R&F–öæÂ6öçG&öÂ6†÷w2F†BF†RÆVF–ærFW7B—26ö×F–&ÆRâF†÷6R&RW†7B7W'f—f–ær66W2Âæ÷BVæ—fW'6Â¤3"&ööbà ¢22‚âf–æ—FRg&W6‚ÔÇVæö&Æ–vF–öç2æBW†V7WF–öâ&V6÷&@ £âFW&—fRƒ"’W6–ærF†RRÖÆö6Æ—¦F–öâæBF†R7GVÂÆ–æRÂÂæB6†V6²F†BF†RFVw&VR×¦W&òVæGö–çB—2W†6ÇVFVBf÷"WfW'’&VwVÆ"rà£"â–æFWVæFVçFÇ’FW&—fRF†RgVÆÂÆVF–ær&÷rƒ2’ÂWfW'’fÇVF–öâ–âƒB’ÂæBF†R&W¦÷WB–×Æ–6F–öâg&öÒv6BöæRâ¶VWãÓæB6öç7FçBà£2â6†V6²F†RF&vWB7V'G&7F–öç2æBÆÂf÷W"–çfW'6R–FVçF—F–W2âfW&–g’F†Bæò6öVff–6–VçB&V6öÖW2æöçöÇ–æöÖ–ÂæBF†BÖFVw&VR&VÆÇ’G&÷2à£Bâ&V6öç7G'V7Bƒb’ÒÒƒr’Âv—F‚F†R6–vç2öbF†RöÆRB¦W&òæBÆÂæöç¦W&ò&ö÷G2âFW7B&÷F‚fÇVW2SÓÃöâ%ó"æB&–ÖRâv—F‚CÔâà£Râ&Wf–WrF†RÆVF–ær×&ö÷BFFW"æB&V6—&ö6ÂÆVÖÖ–æFWVæFVçFÇ’&Vf÷&RW6–ærƒ‚’ÒÒƒ’âFW7Bc×äâæBF†R&W6öæçB¦W&ò×&ö÷BW†6WF–öâà£bâ&V6öç7G'V7BF†RF—&V7BæF—fR†–v†W7B×’6öVff–6–VçBƒv’ÂF†R&Ö–f–VB¦W&òfÇVF–öâæBVç&Ö–f–VBæöç¦W&ò×&ö÷B×VÇF—Æ–6—F–W2–âƒv"’ÂæBF†RæF—fRF&vWBFW66VçBâ6ö×&RB„b’æBFVÇF„b’v†Vâv6B†âÄâ“ãâFòæ÷B&WÆ6RF†—2F—&V7BFFW"'’âVç&÷fVB&VwVÆ&—G’öbG&6W2à£râ6†V6²÷fW&Æv—F‚&–÷"ÆVvÂVæGö–çB7V'G&7F–öç2æBF†RÖöæ–2F†V÷&VÓ²æòæ÷fVÇG’÷"–æFWVæFVçB52föÆÆ÷w2ÖW&VÇ’g&öÒæWrf–ÆRà ¤W†V7WFVC¢w&—GFVâÆvV'&ÂÆ—fRv—D‡V"6ö×&—6öç2÷&VG2ÂæB&W÷6—F÷'’–çFVw&F–öâF‡&÷Vv‚F†RWF†÷&—¦VBv—D‡V"6öææV7F÷"âäõBW†V7WFVC¢ÖF†VÖF–6Â42Â&W÷6—F÷'’vFRÂÆVâÂ÷"–æFWVæFVçB&Wf–WrâÆÂæWr&W7VÇG2&VÖ–âUD„õ"Õ$ôôbà 