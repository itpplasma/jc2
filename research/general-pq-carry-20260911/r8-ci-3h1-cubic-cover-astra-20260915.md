# R8 CI: independent d=3h+1 specialization of the general free cover

**AUTHOR PROOF**, unreviewed, but **NOT A NEW COVER THEOREM**. The inherited
`r8-ci-free-cover-gpt-6-astra-pro-20260916.md`, Theorem 1, already proves a
strictly stronger monic high-coordinate free cover for every d>=4. This note
records an independent simpler specialization to d=3h+1 and an independent
original-row checker. It is retained as a regression/provenance cross-check,
not counted as additional progress toward CI_d.

Branch: `worker/r7-finite-colength-ci-astra-20260915`.
Checker: `check_r8_ci_3h1_cubic_cover_astra.py`.

    TERMINAL CLAIM: J_d=(R_(2d),...,R_(3d-2)) is origin-supported for every
      d>=4 and both roots.
    ESTABLISHED: the general R8 free-cover theorem already gives an actual
      monic CI subideal P_d and a finite FREE algebra over
      K[q_1,...,q_floor(2d/3)].
    CONTENT HERE: at d=3h+1, a short three-stage order rederives precisely
      the same cover with base K[q_1,...,q_(2h)].
    FIRST GAP: unchanged from the general theorem: the remaining raw prefix
      rows must eliminate non-origin support on the retained low-coordinate
      base, equivalently the recursive norm-descent fiber-unit theorem.

## 1. Specialized statement

Let

    d=3h+1,  h>=1,  r=2h,
    R=K[q_1,...,q_(d-2),c],  B=K[q_1,...,q_r].              (1)

Use the ACTUAL prefix rows

    F=R_(2d),
    G_s=R_(3s),                 r+1<=s<=d-2.               (2)

The R5 unit theorem gives `[c^2]F=eta_d in K^*`. The inherited all-index
cubic theorem gives, because `3s>2d`,

    [q_s^3]G_s=gamma_(d,s) in K^*,                         (3)

with, in the w^2=3d convention,

    gamma_(d,s)=81 s^3 (3s+(2w-3)^2)
      / {2(3s-4w^2+6w)^3(3s-2w^2+3w)}.                    (4)

Both root factors are retained.

**Proposition (independent specialization).** After scalar normalization,
(2) is a monic Groebner basis over B with

    in(F,G_s)=(c^2,q_(r+1)^3,...,q_(d-2)^3).               (5)

Hence its quotient is finite FREE over B, with basis

    c^eps product_(s=r+1)^(d-2) q_s^(a_s),
      eps<2, a_s<3,                                         (6)

and rank `2*3^(h-1)`. The displayed rows are a regular sequence.

This is exactly the d=3h+1 instance of the stronger inherited general
free-cover theorem; no new scope is claimed.

## 2. Short independent term-order proof

Treat B as the coefficient ring. On high monomials compare additively by

    (rho,delta,sigma)

where `rho(q_i)=i`, `rho(c)=d`; `delta=-1` on every high variable; and
`sigma(q_i)=-i^2`, `sigma(c)=-d^2`. Refine ties by any monomial order.
Since rho is positive on every high variable this is a well-founded
relative order.

A term containing a base variable has strictly smaller total HIGH natural
weight than the natural weight of its homogeneous row, so it loses already
in rho. In F the high-only candidate c^2 has rho=2d and ordinary high degree
two; every other high-only term has at least three factors, so c^2 wins the
second stage. Thus `LT(F)=eta_d c^2`.

For G_s, a high-only term of degree at most two has natural weight at most
2d, while `3s>2d`; hence every high-only competitor has degree at least
three. The cubic competitors have indices a,b,c0 satisfying
`a+b+c0=3s`. Strict convexity gives

    a^2+b^2+c0^2 >= 3s^2,

with equality only at a=b=c0=s. Therefore q_s^3 is the unique tertiary
leader, and (3) makes it monic. The leaders (5) are pairwise coprime, so
the monic product criterion gives the Groebner basis, the free rectangular
basis (6), and regularity.

No low coordinate was specialized or inverted in this argument.

## 3. Independent replay and provenance correction

`check_r8_ci_3h1_cubic_cover_astra.py` rebuilds the corrected original square
at d=4,7,10,13,16,19, both split finite-field root factors. It checks the
c^2 leader, every q_s^3 leader, and equality with the closed scalar (4).
A separate local replay of the same recurrence through h=6 found no mismatch.
These computations are regressions; Section 2 is the all-d proof.

The first version of this file incorrectly described the d=3h+1 cover as
new. Reading the inherited `r8-ci-free-cover-gpt-6-astra-pro-20260916.md`
afterward showed that its Theorem 1 already contains this case and more.
This revision corrects that provenance explicitly rather than silently
claiming duplicate progress.

## First gap

Exactly the inherited general-free-cover gap remains: in its finite free
algebra over `K[q_1,...,q_floor(2d/3)]`, prove that the remaining raw prefix
rows have no common fiber above a non-origin base point. The recursive
norm-support/norm-descent notes reduce this to nonvanishing of appropriate
homogeneous norm coefficients on normalized low-coordinate fibers. CI_d,
uniform origin support, b-rigidity, B16 and JC2 remain OPEN.