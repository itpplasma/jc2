# Focused follow-up: repair patch `fc1ad94d...`

22 September 2026.  This review audits exactly the coordinator's repair
patch, not the prior author bytes.

## Freeze

```text
base HEAD:   ad70616814b4d1a973de60d1b6eea7956c3c2313
patch scope: PLAN.md, SI-stein-trace/README.md, SI-stein-trace/02-result.md
patch SHA256 (git diff --binary over those paths):
  fc1ad94d55f185bd838cef00e22e2c9defa324da6e02592dea5219df28c85e9d
```
The current modified-file SHA-256 values are:

```text
PLAN.md:       c033d68a445bb3f6ce1de58bcba703af33533720e1fa53defde283a8c12467de
README.md:     1db031d7aa93ac05ec00f32b6f3673c6f2f95f8e0343dfc53ac38bf772927e62
02-result.md:  9708e5b298fbd0f9900e2271ce707024bf4941525fc4bc38525224d7484a8b1c
```

`git diff --check` passes.  I did not edit these files or any authoritative
file; this artifact is the only follow-up addition.

## Verdict

**VERDICT: REPAIR (conditional; no promotion).**

The first two repairs are mathematically adequate at the previously reviewed
one-prime source scope.  The good-neighbourhood bridge is now named and
honestly marked as an import, but it is not yet source-verified in the exact
relative, framed form needed by `T1`.  The scope narrowing is present in the
new `SCOPE`/`NON-CLAIMS` text and the README handoff, but stale broad claims
remain in `02-result.md`; those must be removed before the patch can be
treated as a clean scoped candidate.

## Four requested checks

### 1. Arbitrary-degree `beta`: repaired

The replacement

```text
h = max({q} union {k-N_c : b_k != 0})
```

is the right radial exponent.  Since `h>=q>=1`, the leading coefficient of
`||(t^q,Y(t))||^2` is strictly positive, including the tied case
`h=q`; the radial derivative is eventually uniformly positive in the angular
parameter.  For sufficiently large `R`, strand differences have their
nonzero leading term, so the polydisc face is embedded.  If two points on it
were on one positive radial ray, equal `|x|` would force the ray factor to be
one, hence equal `x`, and separatedness then gives equal `y`.  Radial
projection therefore supplies the required large-round-sphere link isotopy.

This fixes the false `|t|^(2q)` explanation, including high-degree terms.
The remaining routine details are to say explicitly “choose `R` beyond all
strand zeros” and to carry the same radial flow on the two parallel
`c_0,c_1` disks used for the framing.

### 2. Legendrian-to-transverse `tau` adapter: repaired conditionally

The patch now states the correct chain:

```text
tb(L)+|r(L)| <= 2 tau(K)-1,
sl(T)=tb(L)-r(L),
sl(T) <= 2 tau(K)-1.
```

The first inequality is exactly Plamenevskaya's Legendrian Theorem 1 (the
[primary PDF](https://msp.org/agt/2004/4-1/agt-v4-n1-p20-s.pdf), p. 399),
not a direct transverse theorem.  The positive transverse
push-off/Legendrian-approximation fact is correctly identified as the missing
adapter.  Its orientation convention is compatible with the standard
`sl=tb-r` convention, and it yields `T3` with slack two.

For literature promotion, the adapter still needs a precise primary source
entry; the patch itself correctly records that outstanding requirement.

### 3. Good-neighbourhood/plumbing-sphere identification: isolated but not
fully discharged

The new paragraph correctly identifies the missing map: the braid on the
large round sphere must be the *same marked attaching knot*, with the same
orientation and normal framing, on the rounded SNC/plumbing sphere used by
Theorem S.  Naming Durfee's algebraic-neighbourhood theory and Neumann's
link-at-infinity work is directionally appropriate.  The relevant
bibliographic records are [Durfee 1983](https://doi.org/10.1090/S0002-9947-1983-0688959-3)
and [Neumann 1989](https://doi.org/10.1007/BF01393832).

However, the patch explicitly leaves this as an “imported hypothesis” and
gives no theorem/page or relative source-to-cap adapter.  A knot isotopy alone
does not automatically preserve the integer framing `lk(K,K')`; the needed
statement must transport the marked normal disk (or the parallel pair
`c_0,c_1`) through the good-neighbourhood isotopy.  Thus this is the first
remaining unsupported bridge for promotion:

```text
large-round-sphere braid + marked parallel push-off
    -> same framed attaching pair on Theorem-S plumbing sphere.
```

The local identity `T1--T2` survives conditionally on that relative framed
adapter; no special-infinity Seifert transfer is being smuggled in.

### 4. Scope restriction: partially repaired, stale overclaims remain

The new §5 scope and README handoff correctly restrict the conclusion to an
actual smooth residue-one one-prime Keller normalization with the reviewed
marked source/cap contract, and leave Bridge B, special infinity, higher
residue degree, singular normalizations, and arbitrary several-prime sources
open.  This is the correct promoted scope.

But the same patch leaves these contradictory statements in `02-result.md`:

```text
lines 10--12: the target is “REFUTED ... for every m'>=1” and T holds for
              every smooth sphere-like Y;
§3.1:         “The exact target is refuted ... for every m'”;
§5 CONSUMER:  “the Stein-trace route is retired as a mechanism” without the
              new one-prime chart-side qualifier.
```

The heading also still says “cannot fail at special infinity (or anywhere)”.
These are not merely cosmetic: they contradict the new `SCOPE` and
`NON-CLAIMS`, which explicitly retain Bridge B.  Before promotion, rewrite
them to say only that chart-side MPV failure is excluded at the reviewed
one-prime scope; do not say that Statement 4 is refuted for every `m'`.
The separate §3.3 several-prime sentence should likewise be labelled only a
conditional per-prime observation, not part of Theorem T's promoted scope.

## Surviving result and residual

Under the reviewed source/cap hypotheses, with the two explicit literature
adapters supplied, the framing identity and the transverse inequality remain:

```text
n = w(beta_M)-q-e,
|<c_1,Sigma>| = e-1,
n+|<c_1,Sigma>| = sl(beta_M)-1 <= 2 tau(K_cap)-2.
```

The coprime Theorem-S contradiction is still correctly read as end arithmetic
versus chart data.  Special/nonprimitive infinity is not excluded.  Bridge B
remains the computation of `n+e` and the framed branched-cover/monodromy
adapter over the cable/iterated-torus end.

```text
VERDICT: REPAIR
REVIEWED SCOPE: exact coordinator repair patch at base ad706168, restricted
                to the reviewed smooth residue-one one-prime source/cap
                contract
FIRST BAD BRIDGE: the relative framed good-neighbourhood import remains
                  unverified; stale all-m' prose also blocks clean scope
                  promotion
EVIDENCE: exact patch digest; corrected h-exponent argument; correct
          Legendrian-to-transverse chain; explicit residual and non-claims
REPLACEMENT ARGUMENT: source-verified relative good-neighbourhood theorem
                       transporting the marked parallel pair, plus deletion
                       of stale broad claims
CONDITIONAL SUFFIX THAT SURVIVES: T1--T3 and the coprime end/chart mismatch
NON-CLAIMS: no special-infinity exclusion and no universal route retirement
REOPENING CONDITION: exact primary/source adapter for the framed plumbing-
                     sphere identification and a clean scoped text
```
