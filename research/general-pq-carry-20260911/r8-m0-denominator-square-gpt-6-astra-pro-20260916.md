# R8 continuation: denominator-square rigidity in the m=0 global connection

**Hypotheses/status.** Characteristic zero; the FULL corrected normalized scalar
GGV system in the notation of `r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.md`, with
`m=q(0)=0`, `[y^2]A=0`, `b=A'(0) != 0`, both leading roots, arbitrary
complex finite locations and all multiplicities. Let `T=N/P` be reduced with
`P` monic and `P(0)!=0`, and let `V=A/b`. All new statements are **AUTHOR
PROOF**, unreviewed. They do not close the remaining regular-root sector.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Input: R7 global-connection Lemma 1 / Theorem 2, in particular

    V' - 6 y T^2 V = 1 + 3 y T,                           (1)
    R=1-2yT,   F=VR-y=q^2/(4b),                           (2)

and `P | V`, with the reviewed pole dictionary: a contact of q of
multiplicity e gives a T-pole of order 2e; any noncontact finite T-pole is
the simple-A type. No local reality assumption is used.

    TERMINAL CLAIM: exclude the complete m=0 mixed sector.
    NEW CHECKPOINT: the entire reduced denominator P divides q^2; hence
      every finite pole is a contact and P is a square H^2. A second
      differential identity gives an exact contact-mass inequality.
    FIRST GAP: regular q-roots can remain while T is regular there.
    FALSIFIER: a full m=0 solution with a noncontact T-pole, or failure of
      the exact identities below.
    FORBIDDEN: P|V alone implies P|q^2; count finite examples as all-d;
      call a regular q-root a contact; infer m!=0 from this m=0 argument.
    CHECK: `check_r8_m0_denominator_square.py`, 10 PASS in <0.1 s.

## 1. A differential square identity

Define the T-only rational function

    B_T = 2y T' + T + 2y T^2.                              (3)

**Lemma 1.** Every full solution under the hypotheses satisfies

    F' + T(1-6yT)F + V B_T = 0,                           (4)

and therefore

    B_T = - q/(4A) * ( 2q' + q T(1-6yT) ).                (5)

Proof. Differentiate `F=V(1-2yT)-y`, substitute (1), and collect terms:

    F' = (1+3yT+6yT^2V)(1-2yT)
         +V(-2T-2yT')-1.

Direct expansion gives (4). From `F=q^2/(4b)` and `V=A/b` one has
`F'=qq'/(2b)`; multiplying (4) by `b/A` gives (5). No division by q is
used, so the identity remains valid at every q-zero. QED.

This identity is global: it uses the full connection (1), not a principal-
part condition. At a regular nonzero q-zero of multiplicity f, A and T are
regular and A is nonzero; the bracket in (5) has exact order f-1 because
its leading term is 2q'. Hence B_T has exact zero order 2f-1 there.

## 2. The denominator divides the square

Write

    V=P Z.                                                  (6)

This is polynomial by the R7 connection lemma. Multiplying (1) by P after
substituting `T=N/P` gives the polynomial identity

    P^2 Z' + P P' Z - 6y N^2 Z = P + 3yN.                 (7)

Because `gcd(N,P)=1` and every finite pole is away from y=0, both y and N
are units in K[y]/(P). Reducing (7) modulo P yields

    2 N Z + 1 = 0  mod P.                                  (8)

On the other hand (2),(6) give

    F = Z(P-2yN)-y.                                        (9)

Equation (8) inserted into (9) proves immediately

    P | F,   hence  P | q^2.                              (10)

**Theorem 2 (denominator-square rigidity).** The simple-A noncontact factor
of the reduced denominator is absent. Equivalently, in the reviewed
factorization

    P=H^2 S

with H carrying all contact multiplicities and S the squarefree noncontact
pole factor, one has

    S=1,  P=H^2.                                           (11)

Proof. A root of S is, by definition of the pole dictionary, not a root of
q. But (10) makes every root of P a root of q. Thus S has no root over the
algebraic closure, so S is constant; monicity gives S=1. Contact roots of
multiplicity e are consistent with (10), because H^2 contributes exponent
2e and q^2 has exponent 2e. QED.

This is stronger than the previous contact square-class test: before asking
whether a contact unit is a square in its Artin algebra, every noncontact
finite pole is already impossible. It does not remove regular q-roots, where
T has no pole.

## 3. A global zero-count bound for the remaining regular roots

Write after Theorem 2

    q = y^k H J,                                           (12)

where k>=2 is the origin multiplicity and J contains the nonzero q-roots
where T is regular. Put h=deg H, j=deg J and let n be the number of distinct
roots of J. Then `d=k+h+j`.

Set

    D_T = P^2 B_T
        = 2y(N'P-NP') + NP + 2yN^2.                       (13)

At infinity `T=theta/y+O(y^-2)` with `theta^2=d/3`, so

    B_T = theta(2theta-1)/y + O(y^-2).

The coefficient is nonzero for d>=3. Since P is monic of degree 2h,

    deg D_T = 4h-1.                                       (14)

At the origin, if `T=tau*y^(2k-2)+...`, tau!=0, (3) has exact order
2k-2 and leading coefficient `(4k-3)tau`. At each root alpha of J of
multiplicity f, Lemma 1 gives exact order 2f-1. These supports are disjoint.
Consequently

    2k-2 + sum_(alpha|J)(2 f_alpha-1) <= 4h-1,

or, equivalently,

    2d - n - 1 <= 6h.                                    (15)

Since n<=j=d-k-h, a root-count-free consequence is

    5h >= d+k-1 >= d+1.                                  (16)

Thus every surviving m=0 mixed solution must devote at least `(d+1)/5`
of q's degree to contact multiplicity. The inequality is necessary, not a
claim of existence or an exclusion of high-contact configurations.

## First gap

The m=0 sector is reduced to **contact poles plus regular q-roots**; simple-A
noncontact poles are gone uniformly. The remaining task is to exclude J!=1.
The existing all-contact theorem handles J=1, while earlier two-/three-location
results handle several small J-support patterns. Equation (15) is a new global
budget for the arbitrary regular-root sector but is not by itself contradictory.
No m!=0, B16, or unrestricted JC2 promotion is made.

## Controls

The proof never assumes roots real, never localizes at q or a free coefficient,
and retains repeated contacts through congruence (8) in the nonreduced algebra
K[y]/(P). The rational calibration `T=-1/(2(y-1)), V=y-1` satisfies the
inhomogeneous connection and has F=y-1, so P|F is replayed even outside the
marked full-lift hypotheses; it is not misclassified as a GGV solution.
The d=3 exceptional family and all m!=0 controls are outside the theorem.
Completion, finite-row, near-Keller, extreme-row, Abhyankar, automorphism and
composition controls remain upstream because no chart coverage, truncation or
perfect-power inference is introduced.
