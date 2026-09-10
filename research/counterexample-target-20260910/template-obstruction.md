# The near-miss template is a truncated binomial series, and its miss is irreparable

10 September 2026. CONTROLLER PROOF with exact verification (nine cases,
SymPy 1.14.0). This CLOSES the repair question raised in TARGET.md Section 5.
No JC2 claim.

## 1. What the family actually is

The arbitrary-jets family of
research/cx-20260910/two-ended-falsify/jet-controls/two-ended-arbitrary-jets.md
is the truncated binomial series for a fractional power. Writing u=H^6,

    sum_(r=0)^K binom(nu,r) x^r H^(6nu-6r)
      = H^(6nu) sum_r binom(nu,r)(x/u)^r
      -> H^(6nu)(1+x/u)^nu = (H^6+x)^nu = P^nu   as K -> infinity.

So Q is y plus the x-truncation at order K of the non-polynomial P^nu, with
nu=K+1/2 in the published instance. The x-dependence of H is a separate
device that produces the high-y-degree part of the obstruction; the essential
part survives without it.

## 2. Theorem (telescoping boundary term)

Let H=H(y) be any polynomial, nu any rational, K>=1, and

    P=H^6+x,     Q=y+sum_(r=0)^K binom(nu,r) x^r H^(6nu-6r).

Then, identically,

    [P,Q]-1 = 6(nu-K) binom(nu,K) x^K H^(6nu-6K-1) H'(y).      (T)

Proof. With P_x=1 and P_y=6H^5H', expand
[P,Q]-1 = Q_y-1-6H^5H'Q_x and reindex the second sum by r->r+1. The
coefficient of x^r H^(6nu-6r-1) H' is (6nu-6r)binom(nu,r)-6(r+1)binom(nu,r+1).
Since binom(nu,r+1)=binom(nu,r)(nu-r)/(r+1), that is
(6nu-6r)binom(nu,r)-6(nu-r)binom(nu,r)=0 for every r<K. At r=K the term
binom(nu,K+1) is absent from the truncated sum, leaving (6nu-6K)binom(nu,K).
QED

Verified exactly for K=1,2,3 and H=y, y^2+1, y^3+y: nine cases, all matching
(T). With nu=K+1/2 it gives 3 binom(K+1/2,K) x^K H^2 H', which reproduces the
published coefficient 3 binom(K+1/2,K) at H=y.

## 3. The miss cannot be repaired

(T) vanishes exactly when one of the following holds.

- nu=K, or binom(nu,K)=0, i.e. nu is a nonnegative integer and the series
  TERMINATES. Then Q=y+P^nu and the pair is
  (x+g(y), y+P^nu), a triangular polynomial AUTOMORPHISM. Verified for
  nu=1,2,3. So termination buys nothing.
- H'=0, i.e. H constant, so P=x+const. Degenerate.

No polynomial correction of the natural shape repairs it either. Seeking
C with [P,C]=-6(nu-K)binom(nu,K)x^K H^(6nu-6K-1)H' and C=x^(K+1)D(y) gives
C_y-6H^5H'C_x=x^(K+1)D'-6(K+1)x^K H^5 H' D. Matching x^K forces
D proportional to H^(6nu-6K-6), which for nu=K+1/2 is H^(-3), not a polynomial
unless H is constant; and the leftover x^(K+1)D' then forces D constant, hence
H constant again.

CONCLUSION. The family misses by exactly the boundary term of a telescoping
sum. Truncating a non-terminating binomial series ALWAYS leaves that term, and
removing it forces termination, which forces an automorphism. The template
therefore cannot be modified into a counterexample, and TARGET.md Section 5's
repair question is answered NO for this construction.

## 4. Why this matters beyond the template

The same shape governs the general Magnus setup. There Q=S_+ is the
positive part of sum_i nu_i C^(m-i), and the prescribed last tail
T_(n-1)=c/[p(beta-alpha)] z^(beta-alpha) is precisely the boundary term left by
that truncation, the scalar row. The template is the simplest instance of the
general mechanism, and (T) is its closed form. What (T) shows is that within a
SINGLE truncated fractional-power layer the boundary term is rigid: its value
is forced by the exponent and the truncation order alone, independently of H.

For a counterexample search this is a genuine pruning result. Any candidate
built as one truncated fractional power of a single layer is excluded, at every
degree and every truncation order. A counterexample must use the full coupled
system with several interacting layers and nonzero lower Magnus constants,
which is exactly where the repository's remaining obligations sit. It is not
evidence that no counterexample exists.

NON-CLAIMS: no statement about the (72,108) sector, no exclusion of any degree,
no independent review of this note.
