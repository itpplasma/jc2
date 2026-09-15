# R6-1, continuation C1: the nonzero-m three-location theorem

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.** Assume the FULL corrected normalized polynomial GGV system over C, q monic of degree d>=3, deg A=2d, b=mu2!=0, c=0, m=mu3!=0, q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b. BOTH leading roots are retained. This continuation excludes the three-location pattern with one q-simple contact, one simple-A noncontact and one regular noncontact, with arbitrary noncontact multiplicities. It is not the unrestricted mixed-divisor theorem.

```
TERMINAL CLAIM: exclude the full mixed c=0 sector at every d and both m strata.
ESTABLISHED: the parent proves the specified three-location pattern for m=0;
  this continuation proves that same pattern for m!=0, at every f,g>=1.
FIRST GAP: other contact/type patterns and larger divisors remain unrestricted.
FALSIFIER: a full solution of this pattern or failure of the master identity (4).
FORBIDDEN: assume the locations real; omit t^2<0; invert a zero source factor;
  replace all degrees by a numerical scan; promote this to all (Res_j).
CHECK: check_r6_mixed_moment_duality_c1.py, 173 PASS, 0 FAIL, 4.628 s.
```

Parent: r6-mixed-moment-duality-gpt-6-astra-pro-20260915.md, commit
6b4fe44f61a4c11e6a8837c0eb140688abef7ceb. Same branch and base as the parent.
The rational T, contact principal part and infinity relation are [C2],
section 1; its source order for m!=0 is [R5], section 1 (the parent lists
exact paths). The m!=0 contact coefficients used here are independently
recomputed from the original square equation by the checker. No unreviewed
C3–C5 lemma, rational Groebner basis or fixed-d emptiness certificate is used.

## 1. Statement and exact elimination

**Theorem 2.** There is no solution under the first-paragraph hypotheses with

    q=(y-alpha)(y-beta)^f(y-gamma)^g,  f,g>=1,
    alpha beta gamma (alpha-beta)(alpha-gamma)(beta-gamma)!=0,

where alpha is a contact, A has a simple zero at beta, and A(gamma)!=0.
The q multiplicity at alpha is one; f and g are arbitrary. Together with
Theorem 1 of the parent this excludes this exact pattern in BOTH m strata.

As in the parent, scale beta=1 without translating the source. The only
poles of T are a double pole at alpha and a simple pole of residue one at 1.
It is O(y^2) at zero and theta/y+O(y^-2) at infinity, theta^2=d/3. Therefore

    T=theta*y^2/((y-alpha)^2(y-1)),
    t=alpha-1, theta=t^2, t^4=d/3, d=f+g+1.             (1)

In particular t and alpha are nonzero. The source normalization q'(0)=0
now gives

    gamma=-g*alpha/(1+f*alpha),
    alpha-gamma=alpha*(d+f*t)/(1+f*alpha).              (2)

Neither denominator vanishes: 1+f*alpha=0 would contradict
(1+f*alpha)*gamma=-g*alpha, while d+f*t=0 would collide alpha and gamma.

At alpha write q_alpha=(alpha-1)^f*(alpha-gamma)^g. The contact principal
part is

    PP_alpha T=PP_alpha[-2b/(3q^2)+m/(yq)-2q'/q].

The double coefficient is alpha^2*t=-2b/(3q_alpha^2). The residue of T is
t^2-1. Consequently

    m/(alpha*q_alpha)
      = t^2+1+2f*alpha^2+2g*alpha*t*(1+f*alpha)/(d+f*t).

On the other hand m=q(0), so (2) gives exactly

    m/(alpha*q_alpha)=-(-1/t)^f*(g/(d+f*t))^g.         (3)

Define the integer-coefficient polynomial

    Q(t)=(t^2+1+2f*(1+t)^2)*(d+f*t)
                        +2g*(1+t)*t*(1+f*(1+t)).

Clearing the explicitly nonzero denominators in (3) gives the master identity

    (-1)^(f+1) g^g = t^f (d+f*t)^(g-1) Q(t).           (4)

It involves t alone over Q, with the fixed integers f,g,d. No coefficient
of q other than its prescribed roots or normalization has been divided out.

## 2. The positive embedding and the remaining arithmetic stratum

A positive real t is impossible already in (3): the modulus of the left
side is less than one, since t=(d/3)^(1/4)>=1 and
0<g/(d+f*t)<1. The right side of (3) is strictly greater than two.

If d/3 is not a rational square, X^4-d/3 is irreducible over Q by the
quadratic-factor argument in the parent's section 1.2. Thus a Q-embedding
of Q(t) sends t to the positive real fourth root and preserves (3). This is
a contradiction. Hence d=3r^2 with r a positive integer. This conclusion
retains t^2=r AND t^2=-r; no imaginary branch has been suppressed.

We next exclude every r>=2 simultaneously, using a valuation rather than
an assumption that the root locations themselves are real.

## 3. A uniform valuation contradiction

Choose a rational prime p dividing r and a p-adic embedding of Q(t).
Normalize its extended valuation by v(p)=1. Since t^4=r^2, t is an algebraic
integer and

    v(t)=R/2>0,  R=v_p(r)>=1.

All polynomial expressions in (4) are integral at this valuation. Its
right side has the positive contribution f*v(t), so p divides g. Put
u=v_p(g)>=1. Since d=f+g+1 and p divides d, reduction at this valuation gives
f=-1. Also

    d+f*t=t*(3t^3+f),

whose parenthesized factor reduces to -1. Thus v(d+f*t)=v(t).

The same exact substitutions g=d-f-1 and d=3t^4 in Q give

    Q(t)=t*N(t),  N(t) in Z[t],  N(0)=-3f-2.

For transparency, the full polynomial is

    N=6f*t^6+18f*t^5+18f*t^4+6f*t^3-f*t^2-6f*t-3f
                        +9t^5+6t^4+3t^3-2t-2.

After reduction f=-1, N is one. Hence v(Q)=v(t), with no cancellation or
unexamined zero stratum. Taking valuations in (4) now yields

    2g*u=(d-1)*R.                                      (5)

Because g<d-1, equation (5) gives R<2u. But p does not divide d-1. Taking
the ORDINARY rational p-valuation of the integer identity (5) gives

    v_p(R)=u+v_p(2u),
    R >= p^(u+v_p(2u)) >= 2u,

a contradiction. The last inequality is elementary and uniform: for p=2
use 2^(u+1)>=2u; for p>=3 use p^u>=3^u>2u, with u>=1. Thus no r>=2 is
possible, including both real and imaginary t branches.

The valuation argument uses no integrality assumption on the original
coefficients of q. It is applied only after (2)–(4) have put the necessary
identity into the algebraic number field Q(t).

## 4. The remaining degree-three boundary

If r=1 then d=3 and f=g=1. The root t=1 is covered by the positive-real
contradiction. The root t=-1 has alpha=0 and violates the stated nonzero
location condition. For t^2=-1, the exact defect of (4), written as
`t*Q(t)-1`, reduces modulo t^2+1 to

    -10t-15.

This is coprime to t^2+1, so neither t=i nor t=-i survives. This completes
the proof of Theorem 2 for every d and both leading roots. QED.

## 5. Checker and predictions

The checker predicts zero for every displayed identity, a nonzero coprime
d=3 imaginary defect, and preservation of the hostile controls. It derives
the m!=0 contact jet from the original square, evaluates the rational
principal parts independently, clears the source equation, and expands Q
from its definition before checking its valuation-unit coefficient. The
p-adic contradiction is proved in section 3; the small integer checks of its
last inequality are regressions, not a substitute for that proof.

The first expanded run returned 173 PASS, 0 FAIL in 4.628 seconds. No result
differed from these predictions. The checker prints a PASS/FAIL line per
check and uses no Groebner basis. No repository-wide gate or independent
referee run is claimed.

## First gap

The specified three-location pattern is now excluded in both m strata at
AUTHOR PROOF scope. The unrestricted mixed c=0 target remains OPEN: there
is no proof here that every mixed divisor has exactly these root types,
that its contact is simple in q, or that it has only three locations. The
bc!=0 sector and all-(Res_j) assertion are not changed.

## Controls

The m=0 and m!=0 b=0 degree-three families verified by the parent are
outside b!=0 and remain untouched. The d=3 imaginary calculation here is
performed only under b!=0 and the specified contact pattern. The Abhyankar
pair C=X^2Y(Y+1)^3, D=XY(Y+1) has bracket C, checked directly; it is not the
normalized GGV bracket. A triangular automorphism has bracket one, and
Jacobian-zero compositions have bracket zero; the checker verifies these,
and neither is fed into a theorem whose full-system hypothesis it fails.
No inference about a generic leading coefficient being a perfect power is
made. Finite-row, completion and high-row-only controls cannot enter (4)
without the full principal parts and source normalization; their partial
conditions are not treated as equivalent to E=0.
