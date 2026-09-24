# Independent Luna Max review — Q3 source filter

Date: 2026-09-24.

## Freeze

- Review base commit: `34bcc9b821a7d32c841985598dece3a11e68dde3`.
- Tracked worktree patch at freeze: empty; SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- The three untracked candidate files are frozen as
  `review-luna-max/candidate.patch`, SHA-256
  `bcafbe353c0b817370fa2c1ead27a90b166ff084abd3c5aa2310f2b8cc8250b4`.
- Candidate SHA-256: `proof.md` `9ea9b9e837df83a0480b4b940d54be086a77f79e08273f483aff67fe85e39e07`;
  `check.sage` `02dc25ad92f805e19582161a89e9ff49e72afb10111080114fb139250cd80eeb`;
  `check_resultant.sage` `fde0e8b6a1c237e491a79611232b9c22458b3cb9804487581f3d73c8c6bede08`.
- Reviewed source-count proof/review hashes:
  `ca90540eeb06e7a79f251338f9952810d76b6ee07ce74061942814002c136d67` /
  `bb1ad6d15becc40f0cae446bb643c17c94bec46728e60222182f712b97381da3`.
- Closest hostile control is the prior I=2 scalar ledger and its Q3 packet
  review: proof `d7e27be6a31ea10380abd19ef53b9ecb9ddae770a0bbb9e090f47024427ca1bc`;
  review `ebe4e44aea010932416033e785bbf3e4b6207b2a659cad64c8d494e52583409a`.

## Verdict

**VERDICT: PASS-WITH-SCOPE.**

**REVIEWED SCOPE:** The exact Q3 parametrization over all six embeddings of
`Phi6`, its finite ordinary triple point, its normalization and intrinsic
excess `I=2`, and the exclusion of this curve as a complete irreducible
nonproper divisor of an original-plane Keller pair under the reviewed source
identities.

**FIRST BAD BRIDGE:** None within the stated theorem. The proof does not claim
that the Q3 curve is itself a Keller source or that all R6 `I>=2` carriers are
excluded.

## Evidence

1. The degree-six `Phi6` is irreducible modulo 11 (the reduction retains
   degree six), hence irreducible over `Q`. Characteristic zero makes it
   separable, so its six complex roots are the six embeddings of one field
   certificate `K`. Every displayed identity and nonvanishing established in
   `K` transports through each embedding; no numerical-root sampling is used.

2. Reducing `q_a` modulo the monic quartic `p(t)-x` gives the stated
   `A+Bt+Ct^2+Dt^3`. The exact `K[x]` gcd of
   `H1=BD-C^2` and `H2=C^4+4CD^3-xD^4` is linear and yields the printed `X`.
   At that `X`, `D!=0`; with `r=C(X)/D(X)`, `H1=0` gives `B=D r^2` and
   `H2=0` gives `X=r^4+4r`. Setting `Y=A(X)-D(r^3+4)` therefore gives
   `q_a-Y mod (p-X)=D(t^3+rt^2+r^2t+r^3+4)=D(p-X)/(t-r)`.
   The quartic `p-X` is separable. Its three roots other than `r` are distinct
   and map to `(X,Y)`; the fourth does not, since `q(r)-Y=D p'(r)!=0`.

3. The three branches are smooth because `p'` is nonzero at each root of the
   separable `p-X`. The pairwise tangent determinant is
   `p'(u)q'(v)-p'(v)q'(u)`. The supplied elimination checks its nonvanishing
   for every pair. I also independently formed the cubic resultant whose
   roots are the three slopes `q'(u)/p'(u)`; its discriminant is nonzero.
   Thus the triple point is ordinary, not merely a three-preimage coincidence.

4. The divided-difference resultant is nonzero in `K[u]`, so the polynomial
   parametrization is generically one-to-one. It is finite because `t`
   satisfies the monic equation `t^4+4t-p=0`; hence `K[t]` is the finite
   birational normalization of the image. Also
   `gcd(p',q')=t^2-t+1`. At its two distinct roots, `p''=12t^2!=0`, so each
   normalization branch has multiplicity exactly two. All other
   normalization branches are immersions, including the three smooth branches
   at the triple point. With the reviewed definition
   `I=sum_beta(mult(beta)-1)`, this gives `I=2`; the triple point itself adds
   zero to `I`.

5. Exact replay passed in Sage 10.9: `check.sage` verifies the field gcd,
   tangent elimination, and divided-difference resultant; the separately
   formulated `check_resultant.sage` factors the direct fibre resultant into
   one simple and one triple linear factor and checks fibre separability.
   PARI/GP independently confirms irreducibility, the `H1,H2` identities at
   `X`, `D(X)!=0`, `p(r)=X`, and the nonzero quartic discriminant. A fresh
   slope-resultant check gives a squarefree cubic. Logs and the latter check
   are in this directory: `check.log`, `check_resultant.log`,
   `pari_oracle.log`, `check_slopes.sage`, and `check_slopes.log`.

6. The reviewed actual-source identities apply to a complete irreducible
   nonproper divisor of an original plane Keller pair, with its actual missing
   primes, `e=sum a_j f_j>0`, `c=sum f_j>=1`, `J=e-c`, and `L>=0`:

   ```text
   mu-1 = e + I*J - L,
   n_y  = mu - b_y*e - Delta_y >= 0.
   ```

   At a point whose branches are all smooth, every local loss is zero and
   `Delta_y=0`. For this carrier `I=2` and the ordinary triple point has
   `b_y=3`. Substitution gives `mu=1+3e-2c-L` and hence
   `n_y=1-2c-L<=-1`, a contradiction. For the proposed ledger this is
   `mu=9`, `n_y=9-3*4=-3`. This uses the reviewed plane-source count and
   retains all actual missing-prime data; it assumes no chosen permutation
   labels, one-prime reduction, cap adapter, or generic-infinity condition.

## Hostile control, surviving suffix, and scope boundary

The closest hostile control is the reviewed I=2 ledger with two isolated
cusps and otherwise smooth double points: `e=4,c=2,J=2,L=0,mu=9` satisfies
the scalar counts when no point has three branches. It confirms the new
argument's decisive input is the Q3 finite triple point. Other I=2 carriers
with at most two branches at every finite point are not excluded here. The
three-dimensional smooth-normalization control has no plane-curve branch
ledger or this intrinsic `I`; this review gives no dimension-free
invertibility conclusion.

The prior cable arithmetic and Reidemeister--Schreier recipe survive only as
conditional calculations for a different source-admitted carrier and a
valid cap contract. This theorem does not supply a global cover or decide the
Q3 complement group. It excludes the selected Q3 orbit from the actual-source
R6 contract, repairing that orbit's source-admission gap; it does not close
R6 `I>=2` or JC2.

**REPLACEMENT ARGUMENT:** The finite triple point and the reviewed plane
source count exclude this carrier before the cap-filling step.

**UNNECESSARY DEPENDENCIES:** Complement-group computations, cable fillings,
and protected-rigid end admission are not used.

**REOPENING CONDITION:** A different complete irreducible `I>=2` carrier with
no finite point of three smooth branches, or a concrete defect in the reviewed
source-count hypotheses, is needed to reopen the broader route.
