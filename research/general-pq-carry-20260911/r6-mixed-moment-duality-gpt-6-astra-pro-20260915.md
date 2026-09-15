# R6-1: source-jet duality and a uniform three-location exclusion

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.** Throughout, a FULL corrected normalized polynomial GGV solution over C is assumed: q monic of degree d>=3, deg A=2d, b=mu2!=0, c=[y^2]A=0, q(0)=m=mu3, q'(0)=0, A(0)=-m^2/4, A'(0)=b. Both leading roots are retained. The theorem below additionally assumes m=0 and the explicitly specified THREE-location divisor; it does not exclude other divisors or the m!=0 stratum.

```
TERMINAL: exclude every mixed c=0 divisor, every d, both m strata/leading roots.
ESTABLISHED HERE: the three-location pattern consisting of one SIMPLE q-contact,
  one simple-A noncontact of arbitrary q multiplicity f, and one regular
  noncontact of arbitrary q multiplicity g, is empty for ALL f,g>=1 over C.
FIRST GAP: other three-location types, repeated q-contacts, >=4 locations,
  and m!=0 are not excluded by this theorem. Full R6-1 and (Res_j) remain OPEN.
FALSIFIER: a full normalized solution of this pattern, or failure of (6) below.
FORBIDDEN: assume root locations real; drop the negative theta root; replace
  the nonzero source coefficient by T(0)=T'(0)=0; extrapolate finite tests;
  turn the c=0 theorem into a bc!=0 or all-(Res_j) claim.
CHECK: check_r6_mixed_moment_duality.py; 54 PASS, 0 FAIL, 2.675 s locally.
```

## 0. Provenance and notation

Base: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. Own branch:
worker/r6-mixed-moment-duality-gpt-6-astra-pro-20260915. The originally named
r6-mixed-moment branch already existed; it is not overwritten. AGENTS.md,
packets/preamble.md, docs/target.md and the requested parent/C1/C2 notes and
available reviews were read through the GitHub connector. No main/max file
or another worker's branch is changed.

Inputs in this directory:
[P] r3-resj-uniform-astra-20260914.md, sections 1 and 3;
[C1] r3-resj-uniform-astra-c1-20260914.md, section 3;
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1;
[R5] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md, sections 0–2;
[CAS] t9-route-b-sector-cas-20260914.md.
The parent/C1 and original C2 review files are respectively
controller-uniform/reviews/r3-resj-uniform-astra-b-opus.md and
controller-uniform/reviews/r3-resj-uniform-astra-b-c2-opus.md.
The user reports the R5 theorem reviewed and merged; its exact review filename
was not resolved in this run, so the short source-jet calculation consumed here
is also derived and checked independently below. No pending C3–C5 assertion is
needed. The advertised t9-mixed-three-location-20260915.md was not present when
queried; no result is attributed to that not-yet-read file.

For m=c=0 the original square equation is

    E=6(A-q^2/4-by/6)^2-4yAA'-6(by/6)^2+byq^2=0.       (1)

The reviewed rational object is

    T=(1-(q^2+4by)/(4A))/(2y),
    T=theta/y+O(y^-2),   theta^2=d/3.                  (2)

At a contact alpha of q multiplicity e, T has a pole of order 2e and

    PP_alpha T=PP_alpha(-2b/(3q^2)-2q'/q).

At a simple-A noncontact it has residue 1 and only a simple pole; at a regular
noncontact it has no pole. It has no other finite pole. For q=y^k h,
k>=2, eta=h(0)!=0, the exact source coefficient is

    T=-k eta^2 y^(2k-2)/(2b(4k-3))+O(y^(2k-1)).         (3)

This coefficient, not just its order, is load-bearing in the proof.

## 1. The three-location theorem

**Theorem 1 (AUTHOR PROOF).** There is no full solution satisfying the first
paragraph with m=0 and

    q=y^k (y-alpha)(y-beta)^f(y-gamma)^g,
    k>=2, f,g>=1,
    alpha beta gamma (alpha-beta)(alpha-gamma)(beta-gamma)!=0,

where alpha is a contact, beta is a simple zero of A, and A(gamma)!=0.
The q multiplicities f,g are unrestricted. In particular this is a
three-distinct-nonzero-location exclusion at arbitrarily high d, not a
fixed-degree computation. The contact multiplicity is exactly ONE.

### 1.1 The source and two principal parts give a rational identity

A multiplicative rescaling y=beta*z, followed by q -> beta^(-d)q(beta*z)
and A -> beta^(-2d)A(beta*z), permits beta=1; b rescales by beta^(1-2d).
It preserves (1), all zero/nonzero conditions, and theta. It is not a
translation of the marked source.

The reduced denominator of T is (y-alpha)^2(y-1), of degree three. Its
numerator has degree two by (2), while (3) gives order 2k-2 at zero. Thus
k=2, d=f+g+3, and

    T=theta y^2/((y-alpha)^2(y-1)).

The residue at 1 is one. Put t=alpha-1; then

    theta=t^2,   t^4=d/3,   alpha=1+t.                 (4)

No reality assumption has been made: t may be real or imaginary, and both
signs of theta remain in (4).

The double-pole coefficient at alpha is alpha^2*t. Since
q_alpha=alpha^2*t^f*(alpha-gamma)^g is the leading local coefficient of q,
the contact formula gives

    b=-(3/2) alpha^6 t^(2f+1)(alpha-gamma)^(2g).

The coefficient of y^2 in T at the source is -t^2/alpha^2. Here
eta^2=alpha^2 gamma^(2g). Applying (3) with k=2 gives, independently,

    b=alpha^4 gamma^(2g)/(5t^2).

For completeness, the source coefficient follows directly from (1): write
A=yU, q=eta*y^2+O(y^3), U=b+u2*y^2+u3*y^3+O(y^4), using c=0. After dividing
(1) by y^2 its y^2 row is -6bu2=0 and its y^3 row is
-10bu3-(3/2)b eta^2=0. Hence u2=0, u3=-3eta^2/20. Substitution in (2)
gives precisely -eta^2/(5b) as the coefficient of y^2.

The simple-pole coefficient of the displayed T at alpha is t^2-1. Equating
it with the FULL contact principal part, including -2q'/q, gives

    D0 + 2g alpha^2 t/(alpha-gamma)=0,
    D0=(2f+5)alpha^2-6alpha+2.

In particular D0!=0; otherwise g*alpha*t!=0 gives a contradiction. Solving
this equation, and writing R=gamma/(alpha-gamma), gives

    R=-[(2d-1)alpha^2-(2g+6)alpha+2]/(2g alpha t)
     =-(1+W/g),
    W=f+5/2+(f-1/2)/t+1/(t(1+t)).                      (5)

Equating the two nonzero expressions for b proves the necessary identity

    R^(2g)=-(15/2)(1+t)^2 t^(2f+3),
    R in Q(t),   t^4=(f+g+3)/3.                        (6)

All divisions above are by explicitly nonzero quantities. In particular the
regular location gamma has not been discarded; its multiplicity g occurs
both in (5) and in the exponent of (6).

### 1.2 Positive embeddings remove the generic algebraic degrees

If t is positive real, (5) makes R real, whereas (6) has a nonnegative left
side and a strictly negative right side. This is impossible.

For a positive rational D that is not a rational square, X^4-D is
irreducible over Q. Here is an elementary verification. A linear factor
would make D a fourth power. A factorization into monic quadratics can be
written (X^2+uX+v)(X^2-uX+w). Its coefficient equations give
u(w-v)=0, v+w=u^2, vw=-D. If u=0 then w=-v and D=v^2. Otherwise w=v,
2v=u^2 and v^2=-D, impossible for rational u,v and D>0.

Consequently, if d/3 is not a rational square, the field Q(t) has an
embedding sending t to the positive real fourth root of d/3. Apply it to
(6) and use the preceding contradiction. Thus d=3r^2 for some positive
integer r: rational r with 3r^2 integral must be integral, since the square
of its reduced denominator would divide 3.

Now t^2 is r or -r. If t^2=r and r is not a rational square, the quadratic
field again has a positive-t embedding. If r=s^2, then t=+s is directly
impossible. The only real case still to inspect is t=-s, s>=2 an integer.
The imaginary case is addressed separately below; it is not dropped by the
real embedding argument.

### 1.3 The remaining real case is impossible by a uniform growth bound

Let t=-s. Equation (6), after removing the rational square (1-s)^2, implies
that 30s is a rational square. Since 30 is squarefree and s is a positive
integer, s=30n^2 for an integer n>=1. In particular s>=30.

By (5), W is real and

    W=f+5/2-(f-1/2)/s+1/(s(s-1)),   0<W<f+3.

The upper bound follows, for every f>=1 and s>=2, from

    f+3-W=(f-1)/s+(s-1)/(2s)+(s-2)/(s(s-1))>0.

Using (1+x/g)^g<exp(x) for x>0 and exp(1)<3 gives

    |R|^(2g)<exp(2f+6)<3^(2f+6).

But the absolute value of the right side of (6) is

    (15/2)(s-1)^2 s^(2f+3)
       >=30*3^(2f+3)>3^(2f+6),

already for s>=3. This contradiction treats every f,g, not a bounded list.
The elementary estimate exp(1)<3 follows, for example, from its factorial
series and n!>=2^(n-1), with strict inequality for n>=3.

### 1.4 The imaginary case also reduces to an impossible growth bound

Let t^2=-r, r a positive integer, and put V=R^g/(1+t) in Q(t). Equation (6)
becomes

    V^2=-(15/2)(-r)^(f+1)t.

Write V=u+v*t with u,v rational. Comparison of the rational and t parts gives
u^2-rv^2=0 and uv!=0. Hence r is a rational square, r=s^2 with s an integer.
Thus t=+is or -is and Q(t)=Q(i). Writing V=x+iz with x,z rational, its square
is a nonzero purely imaginary number. Therefore x=+z or x=-z. Taking the
absolute value of its imaginary coefficient gives

    x^2=(15/4)s^(2f+3).

It follows that 15s is a rational square. As 15 is squarefree, s=15n^2 and
s>=15. This also treats r that was initially not a square: that case has
already been contradicted by u^2=rv^2.

For t=+is or -is, (5) and the triangle inequality give

    |W| <= f+5/2+(f-1/2)/s+1/(s*sqrt(1+s^2)) < 2f+3.

The last inequality holds even for s>=1, since its right-hand bound before
comparison is at most 2f+2+1/sqrt(2). Hence

    |R|^(2g) <= (1+|W|/g)^(2g) < exp(4f+6) < 3^(4f+6).

The modulus required by (6), however, is

    (15/2)(1+s^2)s^(2f+3)>9^(2f+3)=3^(4f+6)

for s>=15. This is the final contradiction. Both signs of t and both signs
of theta have now been treated. QED.

## 2. Checker, predictions, and hostile controls

The companion checker starts with the original square equation for the source
and simple-contact jets. It then independently computes the two rational
principal parts, eliminates gamma, verifies (5), and checks the b-elimination.
The field coefficient comparisons and the identities behind the growth bounds
are verified symbolically. Small positive f,g tests are regressions, not the
proof of their universal quantifiers. No rational or other Groebner basis is
computed. Its first run returned 54 PASS, 0 FAIL in 2.675 seconds.

A deliberate hostile control at f=g=1, t^4=5/3 has the prescribed rational
T, source vanishing T(0)=T'(0)=0, both pole types, and the infinity relation,
but does NOT satisfy the nonzero source coefficient (3). Its defect is a
nonzero exact remainder modulo 3t^4-5. Thus using the source order alone
would miss the contradiction. This is not a full polynomial solution and
is not promoted as one.

Genuine b=0 controls survive: q=y^3, A=y^6/12 or -y^6/4, and the nonzero-m
family q=y^3+m, A=-q^2/4. The checker also retains q=0,A=by as a solution
outside the degree hypothesis. Neither a coefficient-zero stratum nor the
negative leading root is removed in the proof. Contact multiplicity >1,
both-noncontacts-regular, both-noncontacts-simple-A, other location counts,
and m!=0 lie outside Theorem 1 rather than being silently assumed absent.

No repository-wide test suite was run because only the delivered lane files
are locally mounted. No independent model review is claimed.

## 3. Exact boundary and controller use

Theorem 1 closes the profile k=2, one contact of multiplicity 1, one
simple-A noncontact of multiplicity f>=1, and one regular noncontact of
multiplicity g>=1, for arbitrary complex locations and both leading roots.
It is stronger than a finite-d decision and uses no heavy CAS. It is NOT a
proof that every remaining mixed divisor has this form.

The general R6-1 target remains open in this delivery. In particular the
m!=0 stratum is still retained as an unresolved stratum, not transferred
from the m=0 proof. The full normalized-system presentation in [C1], (9)
plus its residual Z=0, remains the exact controller system for the other
profiles. No status promotion of (Res_j) or B16 follows from this note.
