# Independent audit — marked collar repair and one-cap consumer

Date: 2026-09-21. Fresh independent proof audit.

## Frozen input

The audit is pinned to `main` at `37ac1c6d1638849b4f448baf1b64ec70f98a3a72`
(`origin/main` at review time). The worktree already contained unrelated
changes in `scripts/README.md`, `scripts/gate.py`, and
`research/r24-common-prefix/global-prefix-verification.json`; none were used
or modified.

The candidate and the exact earlier failure are:

* `03-marked-collar-repair.md`, Git blob
  `ede7b99522f4ee20147e012191178d9a9b0d212e`, SHA-256
  `a57fa3609be733b4d903531ffd3f0f8904423e336dc96212188136d9a97f082b`.
* Prior review `boundary-retained-f08caaf8/review-luna-79b4c117/review.md`,
  Git blob `8f7b6076b9ab66ce5d34dbe9b58b4e302a3a77cf`, SHA-256
  `37bf5de00bb8e4ca31a00c6df373e487965e01e945417039bf9c08f69a1de004`.
* Parent cap contract `one-smooth-prime-cap.md`, Git blob
  `d0e458e2b18374ae5333b21acf825d74c21951d4`, SHA-256
  `682b653b8dc8e793ce60ec3dcfae37f0582b6d7aa9be573c5fb49ef85058197a`.
* New consumer `02-filling-obstruction.md`, Git blob
  `c27438c61320a1734117b29ab6bb1c38c0a7493f`, SHA-256
  `498da9cef5418e9093d206fe4220bdd623ad430eb1018e52d576139cb8872c87`.

The previous audit's local algebra/corner algebra is treated only at its
recorded scope. The parent equality, actual local-normalizer, source-line,
and actual-node interfaces remain dependencies; they are not re-promoted by
this audit.

## Verdict

**VERDICT: REPAIR**

**REVIEWED SCOPE:** Under SP1--SP4 and the parent compactification hypotheses
explicitly retained in Section 0 of the candidate, Sections 1--3 now give a
source-faithful marked collar, a level-set ambient isotopy, and a relative
normal-disk cap with the claimed boundary slope. The result is still only
`PASS-WITH-SCOPE` in mathematical scope: it is not an unrestricted R1
producer and does not independently establish any parent equality or
source-to-normalizer premise.

The repair addresses the exact two bridges rejected in the earlier audit. It
does not rely on an abstract filling determinant or on a new source.

## Audit in dependency order

### 1. Marked target collar

The moving-disk construction is valid on the inner target tube. For fixed
`Q=u^{-s}`, the coprimality of `r,s` separates the `s` centres, and the
weighted disk coordinate

```text
eta = P u^r - A_t(u)
```

is single-valued on each disjoint disk. The real vector field (2) is tangent
to the level `f=|Q|^2`, vanishes near the outer disk boundary, and fixes `Q`
and `eta` on the inner disk. ODE uniqueness therefore gives the literal
identity (3), not merely an isotopy of the core. At `t=1`, the weighted
circle action has `u` as its negative orbit coordinate and fixes `eta`; the
positive eta-circle is consequently the original complex normal meridian.

This supplies the missing marked-fibre comparison from the earlier review.
The argument is symmetric in the unordered roots, so it does not introduce
an independent rewhiskering.

### 2. Relative source collar

The logarithmic comparison is also source-native. Since the resolved map is a
morphism and `pi_bar^{-1}(A^2)=Y`, every infinity-boundary component occurs
with positive order in the pulled-back target infinity section. Hence
`h=log(f composed with pi)` and the plumbing exhaustion `h0` have the same
logarithmic principal part. Product norms at SNC crossings make the
interpolation `h0+t(h-h0)` transverse to the boundary. The vector field (5)
then satisfies

```text
d/dt (h0+t(h-h0)) = 0
```

along its flow. It is zero wherever the two exhaustions agree, and tangent
to the separated marked ends. Thus it is an ambient level-set isotopy of the
actual source compactification, not a deformation through unrelated maps.

One local detail is implicit but forced by the stated morphism hypothesis:
from (0), projective regularity at the crossing gives
`k+s-r >= 0`; otherwise clearing the negative `u`-power in
`[P:Q:1]` produces a base point at `(u,w)=(0,0)`. After this observation,
shrinking the product corner makes `|P/Q|` lie in the zero region of `chi`,
so `f=|Q|^2` and the chosen metric can indeed make `q=0` on the required
corner. Equivalently, one may state the construction only on the compact
torus-relative collar selected below. This is a clarification of the
candidate, not a new geometric hypothesis.

The existence of tangent fields at the other marked ends uses the stated
separation and transverse-end setup: in local coordinates with the marked
end a coordinate axis, the inward radial field in the boundary coordinate is
tangent to the marked axis; a partition of unity preserves positivity.

### 3. Actual component and cap attachment

For the selected small `epsilon` and `rho`, the local equation
`eta=u^k w^e` gives the actual missing component

```text
|u|=epsilon, |w|<=rho, eta=u^k w^e,
```

and its boundary torus is exactly `T_M`. Properness and compact-core
separation keep the retained degree-one components distinct. The source
level-set flow is pointwise fixed on this local collar, so it identifies this
torus with the corresponding M-end torus of the plumbing, including its
coordinates rather than only its slope up to a twist.

Because the one-ended `M=A^1` closes to `Mbar=P^1`, the part outside the
infinity disk is a closed disk. Its normal disk bundle is a genuine
`D^2 x D^2` over that disk, and the boundary decomposition is the standard
replacement

```text
S^1 x D^2  ->  D^2 x S^1
```

on the same `T_M`. The finite `E intersect M` points lie on the zero section
inside the compact cap and are not removed by this boundary replacement.
The full reduced boundary of the original open source is `B union Mbar`;
the cited surface factorization identifies its outer plumbing boundary with
the source `S^3`. This is an actual source-carrier argument, not a filling
chosen from homology.

### 4. Slope and orientation

On `T_M`, the fixed-eta fibre and positive circles give

```text
h = (k/e) h0 - d0,
lambda = d0 - b h0.
```

The already-scoped trivial fibre monodromy forces the one-turn lift to close,
so `e` divides `k`. With `h0=m_M` and `k=e b+r+s-1`, this gives

```text
lambda = ((r+s-1)/e) m_M - h.
```

The coefficient of `d0` is one, so the cap slope is primitive. The blowup
covariance check is consistent with this sign and does not replace the
relative construction.

## First remaining limitation

The repair is not a universal theorem. Its exact scope is SP1--SP4, smooth
`Y`, one reduced `M=A^1`, one residue-one missing prime, a coprime
`(r,s)` frame, and the actual compactification/marked-end hypotheses carried
from the parent packet. The source equality/local-normalizer and source-line
interfaces are conditional inputs. It does not cover singular `Y`, several
missing primes, reducible support, special/nonprimitive infinity, or arbitrary
R1.

No behavioral oracle can certify the ambient isotopy or disk surgery; the
finite algebraic receipt in the parent packet is not used as evidence for
these topological claims.

## Separate consumer audit: `02-filling-obstruction.md`

**CONSUMER VERDICT: REPAIR-WITH-SCOPE, conditional on an independently
accepted 03 cap and on 01/source-equality interfaces.**

The transfer relation, orbifold Euler identity, Seifert determinant, the
`a>1` elimination, the two-cone reduction, and the two cone-placement
contradictions are algebraically consistent. If 03 passes at its stated
scope, the cap is genuinely the missing premise needed for this consumer.

There is one exact but harmless logical misstatement in Section 3. From the
cycle-count equations and (7), reduction modulo `A` gives only

```text
u(v+1) = 0 (mod A),
```

not `v=-1 (mod A)` unless an extra coprimality condition on `u` is supplied;
the analogous issue occurs modulo `B`. The required congruences do follow
immediately from the already-assumed degree equation

```text
r+s = A u+B v = 2 A B-A-B
```

and `gcd(A,B)=1`:

```text
B(v+1)=0 (mod A),   A(u+1)=0 (mod B),
```

so `v=-1 (mod A)` and `u=-1 (mod B)`. Replacing the stated sentence by this
two-line argument repairs the consumer without changing Sections 2--4.
The consumer therefore remains conditional/author-level, not independently
promoted.

## Conditional suffix that survives

After the two repairs above, the arithmetic filling obstruction survives for
the stated `mu=2e` source package. The `I<=1` composition still additionally
depends on the unreviewed source-extension paper 01 and on the parent
source-equality/local-normalizer interfaces. No conclusion for unrestricted
JC2 follows.

## Reopening condition

Promote this cap only after a fresh integration review checks the exact
compactification and marked-end hypotheses together with the parent
source-to-normalizer packet. If those hypotheses are weakened, explicitly
replace the full-corner equality by a torus-relative collar and recheck the
component-separation and cap-boundary map. Reopen the consumer after the
Section 3 congruence sentence is corrected.
