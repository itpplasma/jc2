# Independent Luna audit: R6 prime actual-source bridge

23 September 2026. Fresh review of the frozen Astra Max repair.

## Freeze and verdict

The candidate is pinned to base `ab7c900d49af031a96a600557ce0d3b48d78a8e6`,
with `candidate.patch` SHA-256
`8f918149e2c5de7fd2ade0b1810654549fc346dbfa115bf220b052924e645162`.
The candidate and source-input patch hashes match `freeze.json`; all 18
dependency file hashes in `inputs.json` match. The prior signed-consumer
packet is included with its exact reviewed proof and review bytes.

**VERDICT: PASS**
**STATUS: INDEPENDENT-PASS-WITH-SCOPE**

**REVIEWED SCOPE:** Theorem A's source-to-marked-cap entrance for an actual
plane Keller map with complete irreducible nonproper divisor, birational
normalization degrees `(4,2s)`, finite branch excess `I=1`, and odd prime
`s>=5`, under the displayed literal-index hypothesis `1<=j<4s`. I also
reviewed the composition in Corollary C for `j=2s+1` and `j=2s+5`, including
the `(4,14)` levels `j=15,19`, at every normal index `e>=2`.

**FIRST BAD BRIDGE:** none in that scope.

## 1. The actual I=1 source supplies the CAP-SI entrance

Split on whether the complete divisor has a finite multibranch point. If it
has none, the reviewed node-free exclusion applies to precisely an actual
Keller source with complete irreducible divisor and birational `A1`
normalization; it is degree-frame-free. Otherwise the reviewed SP producer
applies at `I=1` without a coprime-degree or infinity-type restriction. It
gives the same finite normalizer `Y`, smooth `Y`, one omitted component
`M=A1`, residue degree one, normal index `e>=2`, and `mu=2e`, with
`Y-M=X=A2`. It also rules out isolated omitted points. These are exactly
SP1/SP3, not merely numerical consequences of them. The source equality and
branch-separation inputs in the producer are the actual plane-source
results, so this composition does not substitute a curve model for the
Keller source.

For this source, `M=A1` has one place at infinity. Resolve the graph of the
finite normalizer only over target infinity and resolve the reduced boundary
and its marked ends. This gives a smooth projective `V` with
`bar_pi^{-1}(A2_target)=Y`, boundary `B_infty=V-Y`, and closure
`Mbar=P1` meeting `B_infty` at its unique end. Thus `D=V-X=B_infty union
Mbar` is the full boundary of the original open plane. Since the
compactifications are identical over `X`, a common smooth resolution with
`P2_source` uses point blowups supported on the boundary. The cited Stacks
Project Lemmas 54.17.1--2 do give this factorization for proper birational
morphisms of regular surfaces; their hypotheses are met here. Including the
full reduced boundary at each blowup leaves the outer plumbing boundary
unchanged: locally the blowup replaces a ball inside the boundary
neighborhood by its blowup and preserves its outer boundary. Consequently
the plumbing boundary of this same `D` is the actual oriented `S3` from the
source line at infinity. This is the source-specific input needed by
Bridge B.

The local CAP-SI corner applies to the same `Y` and `Mbar`. With
`n1=4,n2=2s`, it has

```text
Q=u^(-2s),   P=u^(-4)(A0(u)+u^k w^e),
k=eb+4+2s-1=eb+2s+3,   Mbar^2=-b.
```

These are the reviewed Keller two-form and adjunction identities; the
projective morphism also forces `k+2s-4>=0`, so `P/Q` is regular on the
whole crossing chart. No coprime chart is being inferred.

## 2. The marked collar, all ends, and the source cap

The literal index is the least exponent `j` in `A0(u)` not divisible by 2.
Birationality supplies such an exponent, and it is odd. For roots
`u'=zeta u`, `zeta^(2s)=1`, the target tube centers separate uniformly:
if `zeta` is not in `mu_2`, their nonzero constant terms separate; for the
only other root in `mu_2`, namely `-1`, the first separation term is
`2 a_j u^j`. The CAP-SI moving-disk isotopy therefore applies, keeping both
`Q` and the labelled normal coordinate `eta` fixed. It identifies the
actual end with the two-pair cable model because `gcd(2,j)=1`; its cable
coefficient is `a=4s-j`.

The collar comparison also uses this actual compactification. On every
SNC boundary chart the logarithm of the chosen target exhaustion has
principal part `-2 sum a_i log|u_i|`, with each `a_i>0` because
`bar_pi^{-1}(A2)=Y`. Product norms give the plumbing exhaustion with the
same principal part. On the full `Mbar` corner both can be chosen equal to
`log|Q|^2=-4s log|u|`, since `P/Q` is uniformly small there. Interpolating
the two exhaustions and integrating the relative collar field fixes the
entire `(u,w)` corner pointwise and preserves the separated retained ends.
The level is compact by finiteness of `Y->A2_target`; it is smooth away
from `M` by etaleness on `X`, and along `M` the radial derivative of
`Q=u^(-2s)` is nonzero. Thus the actual pulled-back level and the full
plumbing boundary are compared on one carrier, with no extra twist.

For the missing tube, choose an integer `m` with `k+em>j`, put
`rho=epsilon^m`, and set its target radius to
`delta=epsilon^(k+em)`, which is below the actual branch separation for
sufficiently small `epsilon`. The local equation
`eta=u^k w^e` then identifies the missing component as
`|u|=epsilon, |w|<=rho`, of degree `e`. All retained components and
longitude orbits stay present; no retained multi-sheet orbit is split into
fictional degree-one pieces. The cap is the normal disk bundle over
`Delta=Mbar` minus its infinity disk, a closed disk. Restoring the retained
tubes and replacing the missing end tube by this bundle is the prescribed
meridian filling on the actual source boundary `S3`.

The framing sign is consistent. The finite-disk normal frame has transition
`w_f=u^b w` up to a unit of zero winding. Holding `w_f` fixed around the
boundary gives

```text
lambda=d0-b h0,   pi_*(h0)=e m1,   pi_*(d0)=-h_eta+k m1.
```

Hence `pi_*(lambda)=-h_eta+(2s+3)m1`. The literal target braid gives
`h_eta=ell1+(w_Q+4)m1`, and the reviewed two-pair writhe identity is
`c_inf=w_Q-2s+1=a+2s-3`. Therefore
`pi_*(lambda)=-ell1-c_inf m1`, with the sign and preferred longitude
exactly as required by Bridge B. The relation `k-j=eb+B`, with
`B=2a-c_inf`, gives the same primitive lifted fibre
`h_*=(B/G)m_M-(e/G)lambda`, `G=gcd(e,B)`. Bridge B's actual-source tree
argument then applies with all companion covers, edge maps, and retained
fillings retained. No step infers the decomposition from degree counts
alone.

## 3. Composition with the reviewed conditional cap theorem

Theorem P has a fresh scoped pass for the same literal marked-cap contract,
the same signed longitude, the full actual-source star, and prime companion
`s>=5`. The current repair supplies that contract and the two-pair cable
input. The hypotheses therefore compose without using the failed Theorem C
bridge from the older packet.

For `j=2s+1`,

```text
a=2s-1,  c_inf=4s-4,  B=+2.
```

For `j=2s+5`,

```text
a=2s-5,  c_inf=4s-8,  B=-2.
```

Both `a` values are positive odd for every odd prime `s>=5`, and `B` is
nonzero with `gcd(e,B)<=2` for every `e>=2`. Thus Theorem P applies at every
normal index. In the requested `(4,14)` specialization `s=7`, `j=15`
gives `(a,c_inf,B)=(13,24,+2)` and `j=19` gives `(9,20,-2)`; the cap
orders are respectively signed `+2` and `-2` before division by `G`, so
the regular `+/-1` cases and the order-two cases are both covered by P.

## Conditional suffix and non-claims

The conditional cable/companion contradiction in Theorem P is unchanged
and composes under the exact adapter proved here. This review excludes only
the two stated `j` levels for these actual `I=1`, `(4,2s)` sources. It does
not exclude other `j`, other degree profiles, `I>=2`, reducible divisors, or
unrestricted JC2. The polynomial-curve controls are consistent with the
result because they are not actual Keller sources.

## Primary surface-factorization source

I read the cited primary Stacks Project statements and proofs on 23
September 2026: [Section 54.17](https://stacks.math.columbia.edu/tag/0C5Q),
Lemmas 54.17.1--2. The first factors a proper birational morphism of regular
integral surfaces into point blowups; the second gives the common point
blowup diagram for proper regular surfaces birational over the same base.
The application above is confined to the common open source plane, so the
blowup centers lie on its boundary.
