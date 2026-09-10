# The search space has collapsed to one degree pair: (72,108)

10 September 2026. CONTROLLER COMPUTATION. Elementary arithmetic over the
recorded constraints; the constraints themselves are quoted or author proofs.
Not a construction and not a claim that a counterexample exists.

## 1. Result

Impose simultaneously, on a two-line sector with top forms (x^alpha y^beta)^p
and (x^alpha y^beta)^q:

- 0<alpha<beta, gcd(alpha,beta)=1 (the repository's normalization);
- p,q nondividing (minimal-counterexample sector);
- Moskowicz as recorded in PLAN.md: gcd(p,q)>=3, neither p nor q equal to
  1, 4 or prime;
- Heitmann: gcd of total degrees (alpha+beta)gcd(p,q)>=16 and not twice a
  prime;
- Moh, and Guccione-Guccione-Horruitiner-Valqui arXiv:2204.14178: maximal
  total degree at least 108.

Scanning alpha+beta<60, p<40, q<60, the minimal surviving total-degree pair is

    (deg P, deg Q) = (72,108),   gcd = 36,

and the next two are (81,108) and (90,108).

## 2. Why this is worth recording

(72,108) is EXACTLY the unique pair that arXiv:2204.14178 could not exclude
below 125. That paper reaches it by Newton-polygon case analysis on total
degrees. This repository reaches it from a completely different direction: its
own two-line normal form, its nondividing-sector reduction and its arithmetic
intake. The two routes converge on the same pair without sharing a step.

This is a consistency check on the repository's reductions, and it turns the
counterexample question from "search all Keller pairs" into "decide one degree
pair".

## 3. Exactly eight parameter tuples realise it

    (alpha,beta,p,q):
      (1, 2,24,36)   n=48, m=72
      (1, 3,18,27)   n=54, m=81
      (1, 5,12,18)   n=60, m=90
      (1, 8, 8,12)   n=64, m=96
      (1,11, 6, 9)   n=66, m=99
      (2, 7, 8,12)   n=56, m=84
      (4, 5, 8,12)   n=40, m=60
      (5, 7, 6, 9)   n=42, m=63

with n=beta*p, m=beta*q the vertical degrees in the ramified chart. The
computationally cheapest entry point is (alpha,beta,p,q)=(4,5,8,12), with
n=40 and m=60; the next is (5,7,6,9) with n=42, m=63.

## 4. Why a search is now feasible in principle

A naive search over coefficients of a degree-72 and a degree-108 polynomial is
hopeless. The repository's own machinery replaces it by a much smaller object.
In the chart x=z^beta, t=z^alpha y+k(z), a candidate is determined by Laurent
data k(z), u_2(z),...,u_n(z) and constants nu_i with nu_i=0 unless beta|i,
subject to the tail equations T_1=...=T_(n-2)=0, T_(n-1)=eta z^L. Those
equations are TRIANGULAR: the recurrence of research/magnus-adapter-20260910/
recurrence.md determines each layer from strictly earlier ones, dividing only
by fixed nonzero rationals. The additional necessary conditions already proved
here prune further: the signed strip j-i<=(beta-alpha)p, the descent
divisibilities, k=kappa z^(-(beta-alpha)), the marked initial root
D0=(w-kappa)^((beta-alpha)gcd(p,q)) E with deg E=alpha*gcd(p,q), and
proper-power degeneration at both ends.

## 5. The best available template is a near miss

research/cx-20260910/two-ended-falsify/jet-controls/two-ended-arbitrary-jets.md
gives, for every K, an explicit polynomial pair satisfying the rectangles, the
signed strip, original polynomial descent, BOTH nontrivial proper-power ends,
and the exact marked rows P(x,0)=x, Q(x,0)=0, with [P,Q](x,0)=1 and
[P,Q]=1 modulo x^K. Verified here at K=1,2. It fails on the single coefficient

    [x^K y^2]([P,Q]-1) = 3*binomial(K+1/2,K) != 0,

nonzero precisely because of the half-integer binomial. That family is a
construction template that misses by one coefficient at arbitrarily high jet
order. Whether the construction can be modified to annihilate that coefficient,
while retaining every other condition, is a concrete and previously unasked
question. Its degrees do not lie in the sector above, so it is a template, not
a candidate.

## 6. Honest limits

The constraints in Section 1 are quoted from the literature or are author
proofs in this repository, none independently reviewed here; the arithmetic
scan is elementary but inherits their status. A surviving sector is NOT
evidence that a counterexample exists there. The tail system for n=40 is still
large, and no bound is claimed on the search. Conversely, deciding (72,108)
negatively would raise the published degree bound, which is a publishable
result independent of JC2.
