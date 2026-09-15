# R8-3: the minimal-pole-mass one-contact sector is empty

**Hypotheses.** Work over C in the FULL corrected normalized scalar GGV
system, m=c=0, b!=0, q monic of degree d>=4, deg A=2d,
q(0)=q'(0)=A(0)=0, A'(0)=b, [y^2]A=0. Put k=ord_0(q)>=2.
There is exactly one nonzero contact, of q-multiplicity one (h=1).
Let S be the squarefree product of the simple-A noncontact locations and
s=deg S. This note proves emptiness when s=2k-3, without assumptions on
the locations or the other q-multiplicities, for EVERY k and BOTH leading
roots. Status: **AUTHOR PROOF**, not independently reviewed. It does not
exclude m!=0, h>=2, or h=1 with s>2k-3; the full R8-3 target stays OPEN.

    TERMINAL: arbitrary mixed c=0 exclusion, both m strata and roots.
    ESTABLISHED: C1 reconstruction, C2 principal parts, R6 full-residual
      degree/divisibility bound; those inputs keep their reviewed scope.
    FIRST GAP: unbounded excess pole mass and the m!=0 mixed sector.
    FALSIFIER: a full solution in the stated sector, a failed contact
      formula, or use of reality before coefficient-field descent.
    FORBIDDEN: nonzero polynomial => nowhere zero; CRT/prefix => full E;
      discard repeated simple-A roots, a leading root, or a zero stratum.
    CHECK: check_r8_mixed_minimal_pole_mass.py, original-square identities
      and exact symbolic eliminations; finite regressions are not the proof.

Branch: worker/r8-mixed-full-residual-publication-astra-20260916.
Continuation of 72162a8799efa6c0869e85c3eba7acf98b888398. Main reread at
4a7add6104d021c2f2f3b0e903f66d15096b56c9. Paths below are relative to
research/general-pq-carry-20260911/.
[C1] r3-resj-uniform-astra-c1-20260914.md, Theorem 3.1, (4)-(9).
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1.
[R5] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md, Lemma 1.
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, Lemma 1.
[B] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, Theorem 3.
[Review] controller-uniform/reviews/r6-mixed-moment-astra-opus.md,
CONDITIONAL-PASS at the inherited corrected-system hypotheses.
The global-connection handoff was read; its rational A/b descent and
square-class theorem are NOT used. The coefficient descent below follows
from a different finite recurrence for S, proved here. The parallel R8-3
branch at 3bae858 supplies the earlier CRT/first-mismatch results; none
is reproved here. No controller dashboard or evidence status is changed.

## 1. Full-equation input and the three possible degree families

Use the original square, not just its local principal parts:

    B0=-by/6,
    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2=0,
    T=(1-(q^2+4by)/(4A))/(2y)=N/P,
    P=H^2 S, H monic, deg H=h,
    theta=[y^(2h+s-1)]N, theta^2=d/3,
    W=2y(N'P-NP')+NP+2yN^2.                           (1)

The full reconstruction in [C1,C2] makes gcd(N,P)=1, P(0)!=0 and
ord_0(T)=2k-2, including a nonzero first coefficient [R5]. Write
q=y^k HJ with every noncontact multiplicity retained, S|J. If
j=deg J and u=deg rad J, [B] proves from ALL of E that

    G=W/S is polynomial, deg G=4h+s-1,
    y^(2k-2) J^2/(rad(J) S) divides G,
    2d<=6h+u+2s+1, hence d<=5h+2s-k+1.                (2)

These are cited inputs, not extrapolations or identities being sold as
new exclusions. In particular the CRT relaxations need not satisfy (2).

Here h=1, s=2k-3. Multiplicative rescaling sends the unique contact to 1:
q(y)->alpha^(-d)q(alpha y), A(y)->alpha^(-2d)A(alpha y),
b->alpha^(1-2d)b, T(y)->alpha T(alpha y). It preserves E, all marked
conditions, monicity and theta. There is no translation of y.
Thus H=y-1, q=y^k H S V with V monic, S(0)V(0)S(1)V(1)!=0.
We do NOT assume gcd(S,V)=1. Set v=deg V. Then

    d=3k-2+v,   0<=v<=2.                              (3)

The upper bound uses (2). Moreover deg P=2k-1 and ord_0 N=2k-2 force

    N=theta y^(2k-2)=theta y^(s+1).                    (4)

At each S-root, the residue of T is 1 [C2]. Since S is squarefree,
S divides N-H^2 S'. Degree comparison therefore gives the exact identity

    H^2 S'+L S=theta y^(s+1),
    L=(theta-s)(y-1)+delta,
    delta=L(1)=theta/S(1)!=0.                         (5)

All roots of S may still be complex.

## 2. A negative-conjugate obstruction and the contact equation

**Lemma 1 (finite coefficient descent).** Every polynomial S satisfying
(5) has its coefficients in Q(theta,delta). Indeed, put z=y-1 and
S(1+z)=sum a_n z^n. Coefficient comparison in (5) gives

    delta a_n+(theta-s+n-1)a_(n-1)=theta binom(s+1,n),  (6)

with a_(-1)=0. Division ONLY by delta determines a_0,...,a_s.
Consequently real theta,delta force real coefficients. The top row and
monicity are retained: a_s=1. This is a finite algebraic descent, not a
rational-solution theorem for the connection in the other worker lane.

**Lemma 2 (negative real theta is impossible after descent).** Suppose
S is monic of ODD degree s, has real coefficients, S(0)S(1)!=0, and
satisfies (5) with real theta<0. Its largest real root r exists. Equation
(5) there gives

    (r-1)^2 S'(r)=theta r^(s+1)<0.                    (7)

Thus r is simple and S'(r)<0. But a monic real polynomial is positive
immediately to the right of its largest simple real root, so S'(r)>0.
Contradiction. This does not assert that ALL roots of S are real. QED.

Define a=2k-1-theta, M=6k-4. Since theta^2=d/3<=k and k>=2,
a!=0 at either root. At y=1 write f=S'(1)/S(1), g=V'(1)/V(1).
The complete principal part of [C2] at the simple contact is

    t2=theta/S(1)=delta,
    t1=delta(s+1-f)=-delta q''(1)/q'(1)-2,
    q''(1)/q'(1)=2k+2f+2g.                            (8)

Differentiating the polynomial identity (5) before evaluating at 1
also gives f=s+1-(theta-s)/delta. Substitution in (8) proves

    delta(M+2g)+a=0.                                  (9)

No contact jet or zero coefficient other than the explicit units is
silently divided away.

The small polynomial recording the full-residual noncontact data is

    K(y)=(2theta-1)y^2+2(delta-theta-2k+2)y+(4k-3).

Direct use of (4),(5) in the DEFINITION of W gives

    W=N S K,   G=theta y^(2k-2) K.                    (10)

For example, W/N=(2s+3)P-2yP'+2yN, and substituting (5) proves (10).
Every root of V is a root of K by (2): an ordinary noncontact of q-
multiplicity f contributes order 2f-1, while an S-root of multiplicity
f>=2 contributes order 2f-2. The latter zero stratum is essential.

## 3. Family v=0: no solutions for any k

Now V=1, d=3k-2, and (9) gives delta=-a/M in Q(theta). The number
theta^2=k-2/3 is not a rational square: its reduced denominator is 3.
Thus Q(theta) has the automorphism theta->-theta. By (6), S is defined
over this field. Apply the embedding with negative theta. It preserves
(5), monicity, odd degree, and S(0)S(1)!=0; delta becomes a nonzero real
number. Lemma 2 is a contradiction. This covers both leading roots.

## 4. Family v=1: repeated simple-A locations are included

Write V=y-r, with r!=0,1. It is permitted that S(r)=0. Since K(r)=0,
(9) gives, with D_r=(3k-2)r-(3k-1),

    delta=-a(r-1)/(2D_r),
    Q(r)=0,
    Q(X)=(3k-2)(2theta-1)X^2
          -3(2k-1)(2(k-1)+theta)X+(3k-1)(4k-3).       (11)

The denominator D_r cannot vanish: the undivided contact equation would
then force a(r-1)=0. The exact elimination identity is

    D_r K(r)=(r-1)Q(r)

after the displayed substitution for delta. Thus no resultant or generic
root choice is hidden in (11).

Here theta^2=k-1/3 is again a quadratic irrational. Under the embedding
with negative theta, Q has real leading coefficient A<0 and constant
coefficient C>0. Its discriminant B^2-4AC is STRICTLY positive, so both
of its roots are real. Extend this embedding to Q(theta,r); the image
of r must be one of those real roots. All coefficients of S then become
real by (6), since delta in (11) also becomes real. Its required units
remain nonzero by injectivity. Equation (5) with negative theta now
contradicts Lemma 2. The argument used only K(r)=0, so it covers BOTH a
new regular root and a repetition at a simple-A location. QED.

## 5. Family v=2: the full-degree equality and its rational resonance

Here d=3k, and equality holds in the weaker bound of (2). The stronger
bound in (2) forces u=j, so J=S V is squarefree. Thus V has two distinct
regular roots, disjoint from S. Both are roots of the quadratic K, hence

    V=K/(2theta-1),   K(1)=2delta,
    g=K'(1)/K(1)=1-a/delta.

Equation (9) becomes delta(M+2)=a. Consequently

    delta=(2k-1-theta)/(6k-2)>0,   theta^2=k.           (12)

If k is not a square, (6) and the negative embedding of Q(theta) again
contradict Lemma 2. A negative leading root is excluded directly by the
same lemma. It remains to handle k=r^2, theta=r an integer >=2. This is
not discarded as a resonance of the conjugacy argument.

Put z=y-1 and Sbar(z)=S(1+z). Equation (5) gives the formal Laurent
identity at infinity

    (Sbar z^(r-s) exp(-delta/z))'
       =r(1+z)^(s+1) z^(r-s-2) exp(-delta/z).           (13)

The derivative on the left has zero z^(-1) coefficient. On the right
that coefficient is exactly

    r sum_(l=0)^r (-1)^l A_l,
    A_l=binom(s+1,r-l) delta^l/l!,
    s=2r^2-3, delta=(s+2-r)/(6r^2-2).                 (14)

Every A_l is positive, and for 0<=l<r

    A_(l+1)/A_l
      =delta(r-l)/((l+1)(s+2-r+l))
      <=r/(6r^2-2)<1.

Pair successive terms of the alternating sum, starting with A_0-A_1.
Each pair is strictly positive, and any unpaired last term is positive.
Thus (14) is nonzero, contradicting (13). This proves the integer case
for every r, not merely the values replayed in the checker. QED.

**Theorem.** No full corrected normalized solution in the hypotheses of
this note has h=1 and s=2k-3, for any k>=2 and any degree, at either
leading root. All three exhaustive degree families (3) have been excluded.
Together with the pole budget s>=2k-3, a remaining one-simple-contact
m=0 solution must have

    s>=2k-2.

This new necessary condition is uniform and uses the COMPLETE residual
through (2). It is not a claim that the first additional origin row is
nowhere zero. No fixed-degree certificate is used anywhere in the proof.

## 6. Verification and scope

The frozen symbolic predictions are (9), (10), the quadratic (11), its
opposite-sign leading/constant coefficients under negative conjugation,
and the residue (14). The checker computes the square syzygy and the
full-residual differentiated identity with independent jets, reconstructs
W from its definition, and derives the contact and elimination formulas.
Its finite integer-residue tests are regressions of the all-r proof above.
The standalone checker returned 62 PASS, 0 FAIL in 2.676 seconds.
No rational Groebner basis or large CAS calculation is used. No independent
review, repository-wide gate, B16 closure, or status promotion is claimed.

## First gap

For h=1 at m=0, excess pole mass s>=2k-2 is not excluded. Its numerator
N/y^(2k-2) is nonconstant, so (5),(6) acquire additional parameters and
the negative-conjugate argument does not automatically apply. Arbitrary
h>=2 and m!=0 also remain outside this theorem. This is the exact gap
between the proved sector and the full R8-3 target.

## Controls

The negative-root argument REQUIRES proved coefficient descent. A complex
linear S with theta=-2, beta=(1+sqrt(-2))/3, S=y-beta satisfies (5) with
complex delta; it is retained as a relaxation and not falsely excluded.
The odd-degree hypothesis is also essential: S=(y-1)^2+1/3, theta=-1/4
satisfies (5) at s=2 with no real roots. Neither is a full scalar solution.
The degree-48 CRT profile has k=2,s=1 but violates the full-system bound
(2); arbitrarily long origin prefixes do not qualify it for this proof.
The b=0 homogeneous solutions at both leading roots survive, as does the
degree-zero arbitrary-b control outside d>=4. Repeated roots at S are
explicitly kept in section 4 and excluded in section 5 only by u=j.
The completion f+alpha w, finite-row family, (32,48) near-Keller and
extreme-row controls carry no new chart-to-scalar map here; no truncation
or descent inference is made for them. The checker records the Abhyankar,
triangular-automorphism and Jacobian-zero brackets as out-of-class controls;
no leading-perfect-power or JC2 conclusion is drawn from them.
