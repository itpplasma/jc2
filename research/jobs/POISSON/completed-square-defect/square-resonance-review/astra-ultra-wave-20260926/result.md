# Independent audit of the nonresonant and square-resonant exclusions

VERDICT: PASS within sections 1–2 of the frozen proposal. The proofs below
make two compressed steps explicit: rational-coefficient formal subtraction
and the nonzero-q condition in the exceptional degree-six branch.
No mathematical status is promoted by this worker report.

Scope: over C, every finite native mate is excluded for

    F = q^(-2) H(w) + q K(w) + q^2 (w-v)^2,
    H = lambda w^3(w-1), lambda != 0, deg K <= 2.

The proof actually excludes nonzero constant bracket, by rescaling the mate.
It has no bound on mate degree. Section 1 is also verified at its stated
generality. The author proof in section 3 and unrestricted JC2 are outside
this verdict. A final appendix independently proves a stronger bottom-row
exclusion that also applies to the exact families proposed in section 4.

## Frozen inputs and native interface

Candidate base: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Proposal path: `research/coord-20260926/replenishment/poisson-proposal.md`.
SHA-256: `d209784b7d5745dd93eeb301cbf77397416de316ace4f27ed58a77b820cf9eab`.
Freeze SHA-256: `ec5a049d583b814e777fa132dba7ff622c6d83656d9f110316ec9538b49df748`.
The supplied worktree patch digest is
`f6af0c714dd2673f01166e0f3bbdf4237e91af7d841215320c51da7ef191079e`.
The proposal file itself was independently hashed before this audit.

Historical interface recovered only with `git show` at immutable archive
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, from
`research/general-pq-carry-20260911/r14/c0-terminal-contract/review-late-constructors.md`,
section 1, following the archived `X2_SURFACE_DECODER` evidence reference.
The referenced X2 status file was also read; the mathematical interface is
in the C0 review, not in that status note.
Archive content SHA-256: C0 review
`35a7f5bef0df8a9331be682414a506d59e535a3b58ef27480d5a6b4c27e5df83`;
X2 status `f6ec9625ee6d3bae5e2b3524f46268ce31db4607cb8af168419e6b035defa522`.

    B2 = C[q,w,r]/(q^2 r - T),  T = w(w-1),
    {q,w}=q^2,  {q,r}=2w-1,  {w,r}=+2qr.

The last sign is positive, forced by bracketing the defining relation with w.
Localization embeds B2 into C[q,q^(-1),w], where
`{F,G}=q^2(F_q G_w-F_w G_q)`. Every native element has a unique finite
Laurent expansion, with coefficient of q^i divisible by
`T^max(0,ceil(-i/2))`. Indeed q^u r^j becomes q^(u-2j) T^j;
for fixed i the least possible j is max(0,ceil(-i/2)), and that least
power is itself represented by a native monomial. In particular every
Laurent coefficient is polynomial in w.

The polynomial decoder is

    D=1+x^2 y,  phi2=(q,w,r)=(xD,D^2,2y+x^2 y^2).

Direct differentiation gives J(q,w)=2q^2, J(q,r)=2(2w-1),
J(w,r)=4qr. Thus J(F∘phi2,G∘phi2)=2{F,G}∘phi2. Its two stated
points (1,0),(-1,-2) both map to (1,1,0).

## 1. Nonresonant top: complete descent

Let F have largest q-weight m>0 and top coefficient L of degree d>=2.
Write the distinct roots of L as z_j, with multiplicities e_j, and assume
gcd(m,e_1,...,e_s)=1. Let a nonzero mate G have top weight n and
top coefficient g. The maximal possible bracket weight is m+n+1.
If n<-m-1, the bracket cannot have constant coefficient 1.
If n>-m-1, its top row must vanish:

    m L g' - n L' g = 0.

The identity of logarithmic derivatives shows that g has no roots away
from L and has order n e_j/m at z_j. Polynomiality forces n>=0,
and integrality of all these orders plus the gcd hypothesis forces m|n.
For n=0, g is constant; otherwise g=c L^(n/m). Subtract c F^(n/m),
or the constant, from G. This preserves its native membership and bracket
and strictly lowers the integer top weight. A finite number of these steps
reaches either a zero remainder, already impossible, or n<=-m-1.

At n=-m-1 the constant row would be

    m L g' + (m+1)L'g = 1.

For nonzero polynomial g of degree s>=0 the left side has degree d+s-1>=1;
its leading coefficient is the nonzero product of the leading coefficients
of L,g and the positive integer ms+(m+1)d. Thus this row is impossible.
This proves section 1 for arbitrary lower coefficients. No support cutoff
or assumption about their centers is used. Repeated-root resonance and
linear or constant L are expressly outside this argument.

## 2a. Formal square root and arbitrary mate degree

Set A=w-v, and work temporarily in C(w)((q^(-1))). There is a formal root

    S=Aq [1+K/(A^2 q)+H/(A^2 q^4)]^(1/2),  S^2=F.

Formal differentiation of S^2=F gives {F,S}=0. All individual Laurent
coefficients involve finite sums, so no analytic convergence is invoked.

If a native mate has nonnegative even top weight n, its homogeneous top
row gives g=c A^n. Subtract c F^(n/2). Repeating this either leaves a
positive odd top weight or a negative top weight (or zero, impossible).
For negative n>-3, the homogeneous equation gives g=c A^n, impossible
for nonzero polynomial g. For n=-3, the row is
`2A^2 g'+3(A^2)'g=1`, impossible by its nonzero positive-degree leading
term. For n<-3 no constant bracket row is possible. Hence after legal
subtractions the largest weight n is positive and odd.

Starting with this remainder, subtract c_n S^n, then successively
c_(n-1) S^(n-1),...,c_0. These are formal subtractions, not claimed native
operations. At stage i>=0, the current remainder has rational coefficients,
top coefficient h_i, and still brackets to 1 with F. Since i+3>0 its top
equation is

    2 A^2 h_i' - 2i A h_i = 0.

In C(w) this says (h_i/A^i)'=0, hence h_i=c_i A^i with c_i in C.
After the finite descent through i=0 the residual has strictly negative
weight. Therefore

    [q^0]G = sum_(i=0)^n c_i [q^0]S^i,  c_n != 0.

Any even-index contribution is a coefficient of a native polynomial power
of F, hence polynomial in w. For odd i, the exact coefficient formula is

    [q^0]S^i = sum_(j,h>=0; j+4h=i)
      binom(i/2,j+h) binom(j+h,h) K^j H^h A^(-i+6h).

If K(v)!=0, the h=0 term has a pole of exact order i, with leading
coefficient binom(i/2,i)K(v)^i !=0. Every h>=1 term has pole order
at most i-6. Every smaller nonnegative odd power has pole order at most
its exponent, hence strictly below n. Thus c_n[q^0]S^n has an uncancelled
pole of order n, contradicting the polynomial coefficient [q^0]G.
Consequently A divides K. This proves the extraction for every finite
mate degree; the finite calibrations in certificate.py are not its proof.

## 2b. Critical points after K=A(aw+b)

Let B=aw+b. Native F is lambda r w^2+qAB+q^2 A^2. If v=0 or b=0,
all three ambient first derivatives vanish at (q,w,r)=(0,0,0), which
lies on B2. In particular it is a native critical point, and evaluating
any bracket with F there gives zero. This covers intersections of these
strata too, including a=0. No decoder lift of this point is asserted.

Assume vb!=0. On q!=0 define E=q^3 F_q and N=q^2 F_w. Directly,

    E=-2H+q^3 AB+2q^4 A^2,
    N=H'+q^3(B+aA)+2q^4 A,
    A N-E=C+a q^3 A^2,
    C=A H'+2H=lambda w^2 R,
    R=6w^2-(5+4v)w+3v.

For v=1 and a+b!=0, take w=1 and any q satisfying
q^3=-lambda/(a+b). Then q!=0, F_q=F_w=0. For v=1,a+b=0,
one has a=-b!=0; this case is handled separately below.

Now suppose v!=0,1. The values R(0)=3v, R(1)=1-v,
R(v)=2v(v-1) are nonzero. If a=0, choose either complex root of R;
it lies outside {0,1,v}. At it the equation

    2 A^2 q^4 + A b q^3 - 2H=0

has nonzero leading and constant coefficients, so it has a nonzero root.
It gives E=0 and, because C=0 and A!=0, also N=0.

If a!=0, put

    S0=2a A w(w-1)+B R,
    Z=a S0^3-8lambda A w^2 R^4.

Z has exact degree 11, with leading coefficient -10368lambda. Its constant
coefficient is a(3bv)^3!=0. At any R-root, S0=2a A w(w-1)!=0,
so Z cannot vanish there. If S0 vanishes at a Z-root, then A=0:
the other factors in A w^2 R^4 have already been excluded.
At w=v, Z(v)=a B(v)^3 R(v)^3. Thus w=v is a root only if B(v)=0.
In that case B=aA, so Z has a factor A and

    (Z/A)(v)=-8lambda v^2 R(v)^4 != 0.

It is exactly a simple root. Degree 11 therefore leaves at least ten
roots counting multiplicity away from v; all are also outside w=0 and
R S0=0. Choose any such root and set

    q*=-S0/(2 A R).

This is defined and nonzero. Z=0 gives q*^3=-C/(a A^2).
Moreover B+2q*A=-2a A w(w-1)/R. Substitution gives E=0,
and A N-E=C+a q*^3 A^2=0 then gives N=0. A possible root w=1
is allowed and causes no denominator failure; H need not be nonzero here.

Finally let v=1,a+b=0, so a!=0. Then

    Z=(w-1)^5 Q,
    Q=a^4(w-1)(8w-3)^3-648lambda w^2(2w-1)^4.

Q has exact degree six. Q(0)=27a^4, Q(1)=-648lambda,
Q(1/2)=-a^4/2 are all nonzero. At a root of Q, A and
R=3(w-1)(2w-1) are therefore nonzero. Also
S0=a(w-1)^2(8w-3) cannot vanish: its remaining possible zero 3/8
does not annul Q, since the second term there is nonzero. Any root of Q
therefore gives a defined nonzero q* by the same reconstruction.

These cases exhaust all v,a,b. Every constructed q!=0 critical point has
w!=0. It lifts under phi2: choose D with D^2=w, set x=q/D and
y=(D-1)/x^2. Then all three decoder coordinates equal the point.
By the chain rule, the decoded F has a plane critical point there and thus
has no arbitrary plane polynomial mate with nonzero constant Jacobian.
For the boundary-origin and K(v)!=0 branches, this stronger plane-mate
conclusion is not supplied by this proof.

## Evidence, first gap, and strategic scope

The independent certificate differentiates literal expressions, verifies
the eliminant and reconstruction identities, checks the bad-root derivative
and exceptional factorization, and checks three exact critical points in
different strata. A noncritical point and deliberate sign mutations are
rejected. Decoder generator Jacobians and the collision are checked directly.
Coefficient field is Q(lambda,v,a,b) with polynomial variable w; localization
uses exactly the nonzero factors explicitly retained above. No root finding,
floating arithmetic, saturation heuristic, or mate-support search is used.
See `certificate-output.json` for execution and script hash.

FIRST GAP: none within the two reviewed exclusions. The only substantive
clarifications are the rational-coefficient formal descent and explicit
S0!=0 proof for the v=1 degree-six branch. These require no added hypothesis.

NON-CLAIMS: the independent zero row in proposal 4A changes the square-root
coefficient calculation, so sections 1–2 alone do not exclude that family.
They admit no critical-free parameter, construct no mate, and do not prove
unrestricted JC2. The stronger appendix below changes which next test is
useful: higher-row modifications with this exact bottom cannot admit a mate.

Conditional strategic note requested by the controller: for this native F,
F∘phi2(0,y)=2lambda y. Thus any decoded native bracket-one pair is injective
on the line x=0 through its first coordinate alone. If the separately audited
Gwozdziewicz theorem applies to give automorphy from that injectivity and
constant nonzero Jacobian, the common native collision supplies another
no-native-mate proof. That external theorem is not an input to this audit.
An arbitrary plane mate need not share the native collision, so that
conditional shortcut alone does not exclude arbitrary plane mates.

## Stronger bottom-row exclusion: independent reconstruction of lead hint

The lead supplied this new mechanism during the audit. The following is
an independent complete reconstruction, with no external theorem input.

Claim: let F be ANY finite element of C[w][q,q^(-1)] with exact least
q-weight -2 and coefficient H=lambda w^3(w-1), lambda!=0. Then no finite
G in that Laurent polynomial ring satisfies {F,G}=1 for the bracket
q^2(F_q G_w-F_w G_q). In particular no native mate exists.

Proof: take a nonzero putative G with least weight n and coefficient g.
The least possible bracket weight is n-1, with coefficient

    -2H g' - n H'g.

If n>1, every bracket weight is positive, so a constant bracket is
impossible. If n<1, this coefficient must be zero. At the simple root
w=1 of H, comparison of logarithmic residues gives
ord_(w=1)(g)=-n/2. This is a nonnegative integer, so n is even and n<=0.
The full homogeneous equation then implies g=cH^(-n/2), c in C:
the derivative of g/H^(-n/2) is zero. Subtract cF^(-n/2) from G,
including subtraction of a constant when n=0. This is a finite Laurent
polynomial and strictly raises its least weight while preserving the bracket.
Repeat. The least integer weight can rise only finitely many times before
reaching 1; zero remainder or a larger least weight is already impossible.
Growth of the greatest weight does not affect this finite integer descent.

At n=1, the constant bracket coefficient must be

    -2H g' - H'g = 1.

Both H and H'=lambda w^2(4w-3) are divisible by w^2, so this is
impossible in C[w]. This finishes the proof at arbitrary mate degree.

Scope consequence: the exact square family reviewed above, the completed
square with any independent zero row, and the displayed cubic family all
have this same least row. They therefore admit no finite native mate,
regardless of their higher coefficients. This does not assert that all
their members have critical points, nor exclude arbitrary plane mates that
do not belong to the decoder image. Fresh independent review and controller
promotion are still required. The next distinct admission test must alter
the negative endpoint or its root-multiplicity resonance; changing only
positive rows or a zero row cannot defeat this obstruction.
