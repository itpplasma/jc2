# Independent Luna audit: E6 source geometry and ZVK applicability

VERDICT: PASS, with the exact Sage/Sirocco/ZVK trust boundary stated below.

The literal graph-dual seed is exactly the exported `e6_cusp45` affine curve
up to an invertible target scaling. It is reduced and irreducible, its affine
normalization is birational, its finite singular ledger is exactly one E6,
one ordinary cusp, and two transverse nodes, and Sage's chosen projection has
no vertical asymptote. The installed Sage 10.9 replay reproduces the pinned
four-generator/five-relator export byte-for-byte. This validates source
applicability conditional on the correctness contract of Sage/Sirocco and the
Zariski--van Kampen theorem; a replay is not a kernel-checked proof of that
external computation. No peripheral claim is reviewed.

## Frozen evidence and environment

- Packet `/tmp/sol-e6-source-geometry.md`:
  `21efd95f5fec33d1b6a4ac975b63450a94ee0bf8ada0a3f27ecc6c5c7f42a29f`
- Replay `/tmp/sol-e6-source-geometry.sage`:
  `b4cb7a1a3dc90bc4e3b7b7d5d54253417abd55cd8e14f68097b7260e597e23ef`
- Replay log:
  `a3e554029cf3de285e566dc0298c35d436a9baf0eaa451d813071993d575dde9`
- Exported ZVK source `G_e6_cusp45_full.g`:
  `ed057fc941b0e532832d4820c036ae3f0fbc58dd9727afc3cf2573bb282e7498`
- Source selector `strata_curves.sage`:
  `bc6d0737c32107cf107918cfc2834951b355785d7c057a3929ea34e590db56a8`
- Installed Sage: `10.9`.
- Relevant installed-source hashes: `affine_curve.py`
  `89fe64d08f269e76d84564273465fed30828f836e6284efe2b74cffab2c0d50f`,
  `zariski_vankampen.py`
  `d1acc5fbbfe1dc58eded355e3def6dd2a67d91e8963f7716377236ea37c7121c`,
  Sirocco extension
  `90a9108175c55489966c2b3838493721132442b3b6877e50f7ccccd9665c2b92`.

## First bad bridge and trust boundary

No invalid bridge occurs in the symbolic source adapter. The first external
input is the correctness of Sage's `Curve(...).fundamental_group` implementation,
its Zariski--van Kampen theorem, and the installed Sirocco continuation
library. The replay demonstrates exact reproducibility, not an independent
proof of those components.

The installed implementation does have the advertised algorithmic contract:
`AffinePlaneCurve_field.fundamental_group(simplified=False)` calls
`braid_monodromy()` and then `fundamental_group_from_braid_mon` with its
default `projective=False`; `braid_monodromy` uses the x-axis when
`has_vertical_asymptote()` is false. Its `followstrand` path uses complex
interval data and Sirocco's `contpath`; the wrapper raises if it cannot
guarantee a step, and the caller retries at higher precision. This is an
imported certified-continuation contract, not a kernel certificate in this
review. The replay had no warning or retry.

## Literal curve identity and reduced birational model

For `f(z)=z^5-(5/3)z^4`, exact differentiation gives

    a(t)=-5t^4+(20/3)t^3,   b(t)=4t^5-5t^4.

The exported normalization uses
`p=t^4/4-t^3/3`, `q=t^5/5-t^4/4`, so `(a,b)=(-20p,20q)`. The exact
elimination polynomial is

    F=p^5/625+p^4/15360+p^3q/19200+p^2q^2/23040
      +pq^3/768-q^4/1024+q^3/19440.

The literal elimination after the scaling is `-512000000000*F`. Sage's
factorization has one irreducible factor with exponent one, hence the affine
curve is reduced and irreducible. Along the parametrization,

    F_p+t F_q=0,
    F_q=-t^8(t-1)^3 P4(t)/32000,
    P4=t^4-2t^3+(4/9)t^2+(10/27)t+25/81.

Since this pullback is nonzero, `t=-F_p/F_q` on a dense open subset. The
displayed normalization is therefore birational; no multiple cover is hidden
in the complement computation.

## Exact finite singular ledger

`disc(P4)=8000/531441` and `gcd(P4,t(t-1))=1`. Because `F_p+tF_q=0`, the
gradient can vanish on the normalization only at `t=0`, `t=1`, or a root of
`P4`; birationality and the resultant parametrization account for all affine
points.

- At `t=0`, `(p,q)=(-t^3/3+O(t^4),-t^4/4+O(t^5))`, giving one unibranch
  `(3,4)` E6 point.
- At `t=1`, with `u=t-1`,
  `p-p(1)=u^2/2+O(u^3)` and
  `q-q(1)-(p-p(1))=u^3(u^2+5u/2+5/3)/5`; the tangent-subtracted orders
  `(2,3)` give one ordinary cusp.
- For an off-diagonal pair `t!=u`, dividing `p(t)-p(u)` and `q(t)-q(u)` by
  `t-u` and writing `s=t+u`, `v=tu` gives symmetric resultant
  `-4(s-2)s^3(9s^2-18s+10)`. The `s=0,2` solutions are diagonal `(0,0)`
  and `(1,1)`. The quadratic gives exactly two unordered pairs, each with
  `p'(t)=t^2(t-1)!=0` and distinct tangent slopes `dq/dp=t` and `u`.
  Thus these are exactly two transverse ordinary nodes; no triple preimage
  occurs.

The degree-five homogenization restricts at infinity to `p^5/625`, so the
projective closure has only `[0:1:0]` on the line at infinity. It contributes
no affine singularity, and the affine ZVK call does not add the projective
relation.

## Projection and exact ZVK replay

`deg_q(F)=4` and the q-leading coefficient is `-1/1024`, so Sage's actual
`has_vertical_asymptote()` returns `False`; its x-axis projection is used. The
exact critical-value resultant is, up to a nonzero rational scalar,

    p^8(12p+1)^3(104976p^2+7128p+125)^2.

The replay command

    cd /home/ert/proj/jc2
    sage /tmp/sol-e6-source-geometry.sage

exited `0` (about 2.6 seconds), produced four generators and five relators,
and asserted both relator-multiset equality and byte-for-byte equality with
the pinned `G_e6_cusp45_full.g`; the raw and frozen SHA-256 were both
`ed057fc941b0e532832d4820c036ae3f0fbc58dd9727afc3cf2573bb282e7498`.
The GAP/free-word decomposition remains a separate algebra audit.

This is stronger than an unpinned rerun because the exact input polynomial,
projection conditions, software contract, output bytes, and hashes are
frozen. It is nevertheless not an independent certification of Sage/Sirocco
or of Zariski--van Kampen itself.

## Literal root epimorphism and Hopfian application

The source adapter supplies the actual discriminant family: after the
invertible `(a,b)=(-20p,20q)` change, a fixed generic `a` line is the family
`f(z)+az+b`. For example the corresponding `p=1` fibre has nonzero q
discriminant
`-2^-36*3^-19*5^-12*13^5*89^2*97^2`, and the critical quartic at `a=-20`
has discriminant `-832000000/3`; hence it has four simple, distinct critical
values. The four small b-meridians map to half-twists along a distinguished
spanning tree on five roots, which generate `B5`. Thus the literal root map is
onto by the generic-fibre argument, independently of any protected-generator
tuple.

Combined with the separately audited abstract presentation `G ~= B5`, the
surjective composite `B5 ->~ G ->> B5` is an endomorphism of the Hopfian group
`B5`, hence an isomorphism; the literal root map is injective. Hopficity and
the spanning-tree braid fact are classical external inputs, not proved by
this source replay.

## Stratum scope and nonclaims

For any degree-five `f` with `f''=kappa(z-A)^2(z-B)`, `A!=B`, put
`lambda=B-A`, `u=(z-A)/lambda`, `s=kappa lambda^5/20`. Exact integration gives
`f(A+lambda u)=s f0(u)+Lu+C`; the induced target map has determinant
`s^2/lambda!=0`. Hence the whole double-plus-simple stratum is affinely
equivalent to this seed. This is an exact algebraic adapter, not an
equisingular continuation proof or a marked-path transport theorem.

NON-CLAIMS: independent reproof of Sage/Sirocco/ZVK correctness, a Lean or
kernel certificate for the computation, protected/root-chain marking
identification, peripheral saturation, or higher-degree/global E6 closure.

REOPEN if the pinned output changes, the reduced/birational or singular-ledger
checks fail, the chosen projection has an unhandled vertical asymptote, or the
actual generic-fibre half-twist tree is not established.
