# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine plane Keller counterexample has been obtained.

## Terminal contract and evidence boundary

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, terminal success means either polynomial `A,B` with

```text
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
```

or an explicit characteristic-zero polynomial Keller counterexample with an independently checkable noninvertibility certificate.

Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` separate. A fixed-degree certificate is never unrestricted JC2.

Primary graph: `docs/proof-graph-r26.yaml`.

Current R26 notes:

```text
research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md
research/r26-degree125-frontier/01-f2-toric-recurrence-crosswalk.md
research/r26-degree125-frontier/02-f2-primary-attachment-k5-k7.md
research/r26-degree125-frontier/03-f2-k6-deep-elimination-robust-normal-form.md
research/r26-degree125-frontier/04-f2-second-q18-hermite.md
research/r26-degree125-frontier/05-f2-contactfree-q17.md
```

Scoped exact checkers:

```text
research/r26-degree125-frontier/check_frontier_reset.py
research/r26-degree125-frontier/check_f2_first_resonance_crosswalk.py
research/r26-degree125-frontier/check_f2_actual_k5_k7_frontier.py
research/r26-degree125-frontier/check_f2_k6_robust_normal_form.py
research/r26-degree125-frontier/check_f2_second_q18_hermite.py
research/r26-degree125-frontier/check_f2_contactfree_q17.py
```

## Conditional degree reset

GGHV's published complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`. Its remaining `(8,28)` case is reduced to two Laurent/Newton systems. A 2026 exact-certificate artifact excludes both transcribed systems and has an independent public replay/audit.

Repository status:

```text
GGHV reduction / Proposition 4.3        QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
degree (72,108) impossible             CONDITIONAL on GGHV exhaustiveness
```

The degree-125 strategy is therefore conditional on those imported interfaces. Do not promote them to `PROVED HERE`, but do not spend the primary frontier budget rebuilding the retired `g=36` source trees.

## Global first fixed-degree frontier: `(75,125)` Family F2

Conditional on the published classification plus the audited `(72,108)` closure, the first maximum-degree-125 candidate is

```text
(deg P,deg Q)=(75,125),
gcd=25,
(m,n)=(3,5),
Family F2, j=1,
A0=(5,20), A0'=(1,0), A1=(7/5,2).
```

GGHV Theorem 2.20 item (8) gives the type-II.b root formula used here. For `(rho,sigma)=(5,-1), l0=1, m=3, A1=(7/5,2)`, it gives `m_lambda=6`, `k0=3`; because the first P-edge is `[x r(xy^5)]^3`, the selected nonzero root of the quartic `r` has multiplicity exactly two.

## Literal F2 recurrence and established reductions

Use

```text
w=x y^5,
t=y,
x=w t^-5,
p=t^15 P,
q=t^25 Q.
```

Then

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36,
E_36=-kappa.
```

The primitive first-edge factor is

```text
R0=x r(w), deg r=4, r(0)!=0,
p0=lambda_P (w r)^3,
q0=lambda_Q (w r)^5.
```

The corrected literal rows imply K1--K4 and the depth-five quotient modulo `span(r^4)`. The first resonance scalar is genuine and is not killed by polynomiality.

The actual-pair K5/K7 analysis and the corrected K6 calculation give:

```text
- tuned double-root branch impossible at Q18;
- deep double-root branch impossible at Q19;
- every double root robust;
- r^2 | P14 and r | P13.
```

Write

```text
P14=r^2 h,   deg h<=3,
P13=r s,     deg s<=7.
```

Only root partitions `S22=[2,2]` and `S211=[2,1,1]` remain.

## Robust cusp normal form

Define

```text
U = 3 lambda_P s - h^2,
V = 27 lambda_P^2 P12 - h^3,
W = V - 3 h U,
sigma = rad(r).
```

The corrected `Q19` and first `Q18` residues are

```text
F6 = W^2 - 3 U^3,
F7 = h F6 + 3 U^2 W.
```

Their common zero is only `U=V=W=0`, so every actual F2 survivor satisfies

```text
sigma | U,
sigma | V,
sigma | W.
```

## Second Q18 Hermite layer

Write

```text
d   = product of double roots,
tau = product of simple roots,
sigma=d tau,
r=d^2 tau,
gcd(d,tau)=1,
U=d tau u,
W=d tau v.
```

The full corrected `Q18` numerator has

```text
I7 = 5 w F7 + r G7,
G7 mod r = -810 lambda_P^3 w P11 W.
```

The second polynomiality layer is exactly

```text
d^2 | B - 162 lambda_P^3 d P11 v,
```

where

```text
B = h(v^2-3 d tau u^3)+3 d tau u^2 v.
```

At a double root `alpha`:

```text
h(alpha)!=0  =>  u(alpha)=v(alpha)=0.
```

If `h(alpha)=0`, either `v(alpha)=0`, or

```text
162 lambda_P^3 d'(alpha) P11(alpha)
 = h'(alpha)v(alpha)
   +3 d'(alpha)tau(alpha)u(alpha)^2.
```

If `e=d/gcd(d,h)`, then `e|u,v`. In particular the contact-free class `gcd(d,h)=1` satisfies

```text
r|U,
r|V,
r|W.
```

## New exact producer: contact-free Q17

In the contact-free class write

```text
U=r u,
W=r v.
```

Then

```text
s=(h^2+r u)/(3 lambda_P),
P12=[h^3+r(v+3hu)]/(27 lambda_P^2).
```

The depth-five logarithmic resonance has the exact zero-row transport solution

```text
L = eta t^5/(c Ahat^(1/3)),
c=w r,
```

so, until the next independent resonance at depth ten,

```text
Bhat=Ahat^(5/3)-eta/(3c)t^5 Ahat^(4/3)+O(t^10).
```

This makes the literal depth-eight `Q17` row exact without guessing later resonance coefficients. After contact-free substitution,

```text
Q17=N17/(59049 lambda_P^8 r),
```

with

```text
N17
 =5 lambda_Q w (h v-81 lambda_P^3 P11)^2
  +r R17.
```

Hence actual polynomiality forces the new original-source congruence

```text
boxed:
sigma | h v-81 lambda_P^3 P11.
```

The depth-five resonance parameter lies only in the `r R17` term and cannot alter this root residue. This is a genuine gain: `P11` values at every distinct root of `r` are fixed by lower source data.

## Primary open producer: contact-free Q16 derivative layer

Put

```text
E=h v-81 lambda_P^3 P11,
E=sigma z.
```

The next literal row is depth nine (`Q16`). Exact expansion shows its denominator is `r^2`; before using `E=sigma z`, its first raw residue is proportional to

```text
h E^2.
```

Because `sigma^2` supplies only the first two orders at a double root while `r^2` requires four, the decisive information is now the double-root derivative/Hermite layer. Compute it in the reduced variables

```text
d,tau,h,u,v,z
```

rather than returning to unreduced band polynomials.

The desired next result is either

```text
d | z,
```

which upgrades the Q17 congruence from `sigma|E` to `r|E`, or an explicit surviving derivative relation at each h-free double root. Once this contact-free class is closed or further reduced, return to the four h-contact classes using the exact `P11` Hermite values from the second-Q18 theorem.

## Remaining h-contact classes

The contact divisor `g=gcd(d,h)` leaves only:

```text
S22 : deg g=1,2,
S211: deg g=1,
```

plus the contact-free classes already under Q16 attack. At contact roots use the exact second-Q18 `P11` value before forming any resultant/cokernel.

## `(r,s)=(2,3)` fallback

Under the audited `(72,108)` chain, the next `(2,3)` gcd is `g=42`. The narrowest packet is `(u,v,e)=(10,32,53)`, `106<=mu<=116`; at `mu=116` the unique generic-infinity packet is `(e,f,a,k)=(116,1,117,118)`. Use this only after a proved F2 structural dead end.

## Branch audit, stop list, and ranked tactics

The four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping commit and is far behind current `main`; its mathematical evidence was already consumed. No merge is justified.

Do not repeat: `g=36` source trees as primary work; raw full `St(75,125)` Groebner before reduced Hermite systems; unsupported later-band endpoints; the false raw normalization dropping the `w` factor; or any claim that the depth-five resonance vanishes by polynomiality.

Ranked tactics:

1. **Primary:** compute the contact-free `Q16` double-root derivative layer after `E=sigma z` and test whether `d|z`.
2. **Then:** close the three remaining h-contact degree classes using the exact second-Q18 `P11` jets.
3. **Review:** hostile-review notes 03--05 and replay their scoped exact checkers before promoting beyond `AUTHOR-PROOF`.
4. **External dependency:** independently audit the `(72,108)` chain if promotion of the conditional degree reset becomes necessary.
5. **Fallback:** continue the `g=42` `(2,3)` packet only after a proved F2 structural dead end.
6. **Constructive symmetry:** reconstruct every exact survivor rather than dismissing it.

## Stop condition

Stop only for an explicit polynomial inverse with all four identities, or an explicit characteristic-zero Keller pair with exact nonzero Jacobian and rigorous independently checkable noninvertibility.
