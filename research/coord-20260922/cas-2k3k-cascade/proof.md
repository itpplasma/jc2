# CAS pattern search: (2k,3k) u-degree pairs with J(A,B)=cx, c!=0

23 September 2026. EXACT-COMPUTATION-SCOPED note, not a proof of the
row 8c(b2) G44 lemma. Bounded CAS exploration only; no theorem is claimed.

## 1. Source constraints and how they were scaled

Grep hits: `research/final-assembly-20260921/20-coverage-refresh-20260923-loopB2.md`
row "G44 edges + polynomial reduction" (line 18/69/126), and the two frozen
packets it cites: `research/autonomous-20260923/row8c-g44-original-frame-low/proof.md`
and `.../row8c-g44-polynomial-consumer-low/proof.md`.

At d=22, G=44 the polynomial reduction gives A,B in C[x,y], u-degrees
(22,33), top forms `A_top=y^6(y-alpha x)^16`, `B_top=y^9(y-alpha x)^24`,
J(A,B)=-kappa x with kappa the nonzero original bracket constant. Writing
S=y^3(y-alpha x)^8 (deg 11), A_top=S^2, B_top=S^3: J(S^2,S^3)=6S^3(S_xS_y-S_yS_x)=0
identically, for ANY S, which is exactly why the reduction lands on a
*low*-degree bracket. The original-frame packet fixes the auxiliary weight
p=3 (Corollary 7.4, "p=3,q=11") while q=11 is the row's own census
parameter (corner (11,33) with G0=4q). d14/d16/d18 in the SAME document
are the q=7,8,9 members of this family, already excluded there by other
means; q=11 (d22,G44) is the open one.

**Scaling used**: set q=k-3 (p=3 held fixed, since it is tied to the fixed
eta=(-1,4)/omega=(1,-3) chart direction, not to the census corner), giving
S=y^3(y-alpha x)^(k-3), A_top=S^2 (deg 2k), B_top=S^3 (deg 3k). This
requires k>=3; **k=1,2 do not scale** (q=k-3<0, the packet's p=3 has no
valid edge) and are reported as infeasible, not run.

**Constraint not carried over**: the packet's own derivation of alpha, of
the "k=8" lattice step, and of A1=(19/4,8) is a one-off census/chain
lookup (section 1 of the original-frame packet) that does not have a
closed form in q; it is not reproduced. Only the resulting *algebraic*
constraint (top-form shape + target bracket) is scaled.

## 2. Method

For each k, build A=A_top+(unknown terms of every degree 0..2k-1),
B=B_top+(unknown terms of every degree 0..3k-1) and require J(A,B)=x
(kappa fixed to 1 WLOG by rescaling B — this excludes the trivial c=0
branch). Solve degree by degree from the top (where J(A_top,B_top)=0
automatically) down to degree 0, over GF(p): each step introduces one new
homogeneous layer of A and one of B; the first new equation is linear,
the second (pairing the two brand-new layers) is handled by taking the
canonical/minimal (zero) particular solution for any leftover freedom
before evaluating it, so every layer reduces to ordinary linear algebra.
Code: `cascade.py` (driver), `gfp.py` (mod-p homogeneous polynomial
Jacobian + Gaussian elimination). All runs `timeout 120`.

Robustness checks performed (not a full existence/uniqueness proof):
- two additional primes (1000003, 7919) reproduce the same failing layer
  and, where computed, the same residual value mod each prime;
- for k=3, randomizing the *last* pre-failure round's free parameters
  (5-dim, seeds 0-5) leaves the failing residual bit-for-bit identical
  ([0,-1] mod p every time) — that freedom provably does not touch the
  target coefficient;
- randomizing any *earlier* round's freedom instead breaks THAT round's
  own consistency first (documented in `run_log.txt`), so it supplies no
  alternative branch to explore;
- for k=4,5 the failing layer's coefficient matrix is the literal zero
  matrix (verified by tracing `gfp.rref_solve`): the only unknowns left
  at degree 1 are the constant terms A_0,B_0, whose derivatives vanish
  identically, so they cannot affect J(A,B) at any degree — this part is
  a general fact, not a computed coincidence.

Control: fixing the RHS to 0 instead of x (kappa=0) is consistent at
every k tried (A=A_top,B=B_top exactly, the degenerate/automorphism-type
control) — expected, since J(A_top,B_top)=0 always. Fixing the RHS to a
nonzero constant (L=0 layer instead of L=1) was also tried for k=3 and
fails the same way (residual forced to 0, same zero-coefficient-matrix
structure) — a second, independent target that the method does not
trivially pass, arguing against a bug that just always reports failure.

## 3. Results

| k | inconsistent layer | failing identity | method |
|---|---|---|---|
| 1 | n/a | packet's p=3 edge undefined for k=1 (q=k-3=-2) | scope note, not run |
| 2 | n/a | packet's p=3 edge undefined for k=2 (q=k-3=-1) | scope note, not run |
| 3 | L=1 (bottom, degree-1 layer) | coeff of x^1 in J(A,B), under the canonical completion of A=S^2+..,B=S^3+.., is exactly 0, not 1 | GF(p), p=2000003 and 1000003 and 7919 (residual = -1 mod each prime => exactly -1 by CRT over ~7.9e9 range); random-vs-zero fill cross-check on last free round |
| 4 | L=1 | same layer; coefficient MATRIX of the surviving unknowns (A_0,B_0) is the zero matrix, so the fixed part alone must equal the target and does not | GF(p), 3 primes |
| 5 | L=1 | same as k=4 | GF(p), 3 primes |
| 6 | L=1 | same as k=4/5 (spot check, single prime) | GF(p), p=2000003 |

Full transcript: `run_log.txt`.

## 4. Conjectured uniform pattern

For every tested k>=3, the descent down the Newton polygon of
J(A,B_top-power-family) never obstructs until the very last (degree-1)
layer: all higher layers admit a canonical completion. At degree 1 the
surviving unknowns are exactly the constant terms of A and B, which are
invisible to J (derivative of a constant), so the degree-1 coefficient of
J(A,B) is *entirely fixed* by the rigid part of the completion — and that
fixed value comes out to 0 for every k tried, forcing kappa=0. Conjecture:

> For the family A_top=S^2, B_top=S^3, S=y^3(y-alpha x)^(k-3) (k>=3),
> u-degrees (2k,3k), the canonical polynomial completion forces
> J(A,B)=0 identically; no completion with J(A,B)=(nonzero)*x exists.

This is the toy-scale analogue of "no pair with u-degrees (2k,3k) and
J(A,B)=cx" for this specific p=3 sub-family (not the general row 8c(b2)
question, which allows other top-form splits and does not fix p=3 a
priori). **Not established**: whether some non-canonical completion
(exploiting an earlier round's freedom in a way that also survives that
round's own quadratic check — we only certified k=3's first such check by
finite-difference reconstruction, not every round) could still reach
kappa!=0; k=11 (the actual G44 case) was not run (system too large for
this budget: dA=22, dB=33, ~19 lockstep rounds of growing linear systems).

## 5. Scope

This does not exclude or admit d=22,G=44. It is a bounded, reproducible
CAS pattern search on the *scaled toy family* extracted from the frozen
G44 polynomial-reduction packet, offered as input to whoever attempts the
"first actual missing implication" the polynomial-consumer packet leaves
open (its section 4). No claim is made about the disputed four-corner
consumer, about H5-std, or about the unrestricted target.
