# Independent review: full coupled-Phi finite monic key algebra

2 October 2026. Reviewer distinct from the author of general-n-algebra.md.
VERDICT: ACCEPT the exact scoped algebra theorem and valuation floor.
No promotion by this reviewer. No first invalid bridge found in the frozen
candidate. Controller owns promotion and source/global application.

Exact reviewed author SHA256:
06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0.
The author file, full HEAD patch, source inputs and independent controls are
frozen below; this review is bound to those bytes, not a later revision.

## Scope and precise before/after

For ONE actual polynomial Keller source with the reviewed FULL two-infinity
coupled gap, d=rg,e=sg, coprime 1<r<s, g>=1, coprime p>q>=2,
M=x^p*y^q, Phi=sum_(j=1-d)^e c_j*T^j, c_e!=0, the theorem constructs
finite ACTUAL target keys in R=C[P,Q]. Thus the requested g>=3 and arbitrary
canonical N>1 subclass is included. The q=1/resonant complement is not
covered by the input adapter. No new source completeness is inferred.

Before: primitive N=1 had a finite monic initial algebra; general Phi did not.
After, with h=gcd(d,{j:c_j!=0}), the author proves

    gr R=C[M^d,M^nu_1,...,M^nu_m,xy*M^B],
    Frac(gr R)=C(M^h,xy),
    B=sum_i(n_i-1)*nu_i-d>0, h divides B,
    e0*f0=h*(p-q), mu>=h*(p-q).

This is a genuinely uniform finite algebra producer for every permitted
finite Phi, retaining h>1, resonances and both original outputs. It gives
NO mu upper bound, N/h decrease, target coordinate, legal Keller replacement,
properness, missing-extension exclusion or original polynomial inverse.

## 1. Independent conductor and resonance reconstruction

Set h0=d, nu1=e, h1=g, n1=r. At each later characteristic exponent j_i,
all retained exponents above it are divisible by h_(i-1), and j_i is the
largest exponent breaking that divisibility. Thus its truncation stabilizer
is exactly mu_(h_(i-1)), including all noncharacteristic/resonant terms.
Since h strictly decreases by a divisor at each step, the chain terminates
for every input, regardless of source degrees or coefficients.

Let S_i=sum_(l<=i)(n_l-1)*nu_l. Initially the coprime semigroup generated
by r,s has conductor (r-1)(s-1), so the unnormalized conductor is
c1=S1-d+g>=2g. Assuming c_prev=S_prev-d+h_prev and c_prev>=2h_prev,
the source cutoff j_i>=1-d gives

    nu_i=S_prev+j_i>=c_prev-h_prev+1>h_prev.

Its multiple n_i*nu_i is divisible by h_prev. Since n_i>=2,

    n_i*nu_i>=2(c_prev-h_prev+1)>c_prev.

It therefore has a NONNEGATIVE representation in the preceding semigroup.
Reducing powers of the last generator using this relation, then proceeding
downward through earlier generators, gives finite nonnegative digit
representations. No higher generator is reintroduced, so reduction terminates.

Digit sums are pairwise distinct modulo d: last-digit comparison modulo
h_prev forces n_i to divide the digit difference, hence it is zero in the
specified digit range. Induction fixes every digit. Every residue modulo d
in h_i Z occurs because the number of digits is d/h_i. Nonnegative power
reductions preserve nonnegative d coefficients, so these digit sums are the
MINIMAL Apéry representatives, not merely a free residue labeling. Their
maximum S_i gives conductor S_i-d+h_i. All normalized generators exceed1,
so conductor>=2, closing the induction. This independently supplies the
positivity/cutoff justification; no generic semigroup freeness is assumed.

## 2. Independent monic key construction and negative-power bound

For the finite truncated Laurent Phi, form the product over DISTINCT cyclic
conjugates. It is monic in Q of degree q_i=d/h_prev. Its coefficients are
finite Laurent polynomials in P: finite Laurent expressions in T fixed by
mu_d have exponents divisible by d. This proves finite support exactly.

The largest exponent separating each nonidentity conjugate determines its
leading difference. Summing those exponents gives S_prev. Under a gcd drop
by n, old separated conjugates have n copies and the n-1 newly separated
conjugates first differ at j, so the sum becomes

    n*S_old+(n-1)*j=S_old+(n-1)*(S_old+j).

This is the asserted S recurrence. Resonant terms do not change the leading
separation, but remain in the finite Laurent coefficients throughout.
The identity factor at the next scalar transition contributes exponent j_i,
so the Laurent relation evaluated at Phi has scalar leading exponent nu_i.
The delta error lies below every retained scalar exponent by at least D-2>0.
Thus actual Q gives the same nonzero scalar top.

The already produced keys are monic with mixed-radix Q-degrees. Their digit
products have degrees exactly 0 through q_i-1, giving a unit-triangular
basis over C[P], and also after localizing P. Consequently the Laurent
relation admits EXACT expansion

    Q^q_i + sum_b a_b(P)*B_b,

with each a_b a finite Laurent polynomial and deg_Q B_b<q_i. Discarding
negative P coefficients changes neither monicity nor Q-degree. Each removed
term has source degree at most (sum b_l*nu_l-d)*D <=(S_prev-d)*D,
using the inductively produced actual key tops. The same induction gives
that bound in abstract evaluation at Phi. The next scalar top is at least
(S_prev-d+1)*D, so it survives with its exact nonzero coefficient.

For the final relation use FULL Phi. Its identity factor is -delta; every
other difference has higher degree. Thus its leading term is the actual
transverse xy*M^(S_m-d). A second delta factor lowers degree, since every
difference exponent is >=1-d and D>2. Removal of negative P coefficients
changes degree only through (S_m-d)*D, strictly below transverse degree
(S_m-d)*D+2. Hence the final ACTUAL polynomial Z is monic of degree d/h
and has exactly the claimed initial form. No branch series evaluation,
root membership in L, finite-prefix inference or monicity assumption occurs.

## 3. Canonical algebra, equal-degree sums and valuation floor

Monic division by Z makes C[P,Q] free over C[P,Z] with basis Q^j, j<d/h.
Monic digit products are an invertible triangular basis change, so the
canonical finite expansion exists uniquely. Their source top monomials are
M^(d*k+sum b_i*nu_i+B*l)*(xy)^l. Equality of two source exponent vectors
first fixes l because p!=q; modulo the successive gcds it then fixes every
digit, and finally k. Distinct tops cannot cancel, even when ordinary degrees
tie. This proves the EXACT embedded initial ring rather than just inclusion.

Bezout on scalar exponents gives M^h in its fraction field. Since h divides
B, the transverse generator gives xy there; the reverse inclusion follows
from all displayed generators. Its degree-zero fraction field is generated
by (M^h)^(2/G)/(xy)^(hD/G), G=gcd(hD,2), whose ordinary-infinity residue is
(x/y)^(h*(p-q)/G). Hence e0=G and f0=h*(p-q)/G exactly. This fixes ONE
summand of the valuation extension degree. The reviewer rejects any transfer
of this equality to mu=e0*f0 or to h=1 without a new source theorem.

## 4. Independent controls and surviving first global gap

An exact resultant at d=6, Phi=T^9+T^-5 gives, in the key U=Q^2-P^3,

    A_fin=U^3-8P^2-6U/P-P^-5.

Dropping negative powers in the KEY basis gives Z=U^3-8P^2. For formal
Q=T^9+T^-5-W*T^-6, P=T^6, its transverse top is -24W*T^11. Dropping
negative raw-Q coefficients instead gives U^3-2P^2 with unwanted top6*T^12.
Thus the deliberately mutated raw-basis rule fails an independent oracle.
A separate conjugate count at d=12, support {18,12,-8}, retains a resonant
coefficient and h=2, and gives S=38, B=26. Seven exact controls passed;
none is asserted to realize an actual polynomial Keller source. The universal
proof above supplies the theorem; controls test vulnerable bridges only.

No invalid bridge remains inside the frozen algebra theorem. The first
UNSUPPORTED GLOBAL bridge is promoting one ordinary-infinity summand or a
finite monic target algebra to missing-sheet control or a strictly decreasing
legal Keller source. Those producers remain open for general N. All four
original inverse identities remain unproved; q=1 requires its own adapter.

## Frozen review inputs

```json
{
  "base": "1c31b4fefc97e258b4545d3ac71fca91ccdaab61",
  "captured_utc": "2026-10-02T16:32:52.758360+00:00",
  "author_sha256": "06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0",
  "author_frozen_copy": "/tmp/jc2-general-n-algebra-review-gqpiema4/author-candidate.md",
  "patch_path": "/tmp/jc2-general-n-algebra-review-gqpiema4/tracked-worktree.patch",
  "patch_sha256": "1d120da2256dd2c087f9a77fca474ad3854b910be0fb753e24b7d65da1c19d3d",
  "inputs": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-algebra.md": "06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/general-hamiltonian.md": "3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/coupled-gap-primitive-root-20261002/two-infinity-gap.md": "ef3e8842dc56f4fa86f1ac02497413e3a9dc2093ff262fba4bf76d1a6f52e522",
    "/tmp/jc2-sol-general-n-algebra-20261002/freeze.json": "0f14cea5eb3f03857ba01b7f8084c576f97c069e2fb782cd3e198f410e1d1be2",
    "/tmp/jc2-sol-general-n-algebra-20261002/candidate.patch": "f2a42032ec6ed20682170a801e6112726bc932eb4001e30098000dc11c124030"
  },
  "untracked_read_inputs": [
    "research/jobs/B0/sol-global-descent-20261002/sol-20261002-general-n-algebra.md"
  ],
  "external_uncommitted_inputs": [
    "/tmp/jc2-sol-general-n-algebra-20261002/freeze.json",
    "/tmp/jc2-sol-general-n-algebra-20261002/candidate.patch"
  ],
  "independent_evidence_sha256": {
    "/tmp/jc2-general-n-algebra-review-gqpiema4/controls.py": "3758640f372c1c7bcefeb13badcccda6531f73838e5bbb680ac40f854cec5e2f",
    "/tmp/jc2-general-n-algebra-review-gqpiema4/controls.out": "6ab7a6d2e1dd93ec3f7fb1b8f2cd44692e75e85174d137286274beed7b19ceba"
  }
}
```
