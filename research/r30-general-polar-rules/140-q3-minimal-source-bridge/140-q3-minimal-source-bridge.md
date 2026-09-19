# q=3 minimal-source bridge: scoped H1/H2 lemma and chart adapter gap

19 September 2026. **DISCOVER / PASS WITH SCOPE.** This note attacks the
source/passport bridge itself, not another packet-13 multiplicity partition.
The frozen base is `0ca03b08843e412bdc70a41ecd61c859d347e06f`.

## Frontier packet

The packet-13 consumer needs H1--H3. The relevant question here is whether
the independently audited unrestricted minimal-source front end supplies any
of them for a *genuine* globally minimal Keller source.

The front end is frozen at
`900daedb078161b766e7014f38c28cc8196322b81c947abf4a6e624c20d21637`.
Packet 13 is frozen at
`1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4`.

## Exact scoped lemma

Use `s` for the front end's mate exponent, to distinguish it from the
passport label `q=3`. Assume:

1. a genuine nonautomorphic Keller counterexample has been chosen globally
   minimal for ordinary degree sum;
2. the audited minimal-source front end applies; and
3. its actual parameters match

   ```text
   (alpha,beta,p_source)=(2,3,2),  s_source>p_source,
   p_source does not divide s_source.
   ```

The front end then gives, literally in its normalized source coordinates,

```text
top(P) = (x^2 y^3)^2 = x^4 y^6,
supp(P) subset [0,4] x [0,6],
[x^4 y^6]P = 1,

top(Q) = beta_Q (x^2 y^3)^s,  beta_Q != 0,
supp(Q) subset [0,2s] x [0,3s].
```

Since `p_source=2` and `2 does not divide s`, `s` is odd. Thus this matched
minimal-source chart supplies H1 (attained normalized P corner) and H2
(actual Q rectangle, nonzero corner, odd actual scale), with no fixed
opposite-face partition or finite computation involved.

The proof is just the front end's exact output plus
`deg(P)=5*p_source`, `deg(Q)=5*s`, so ordinary degree divisibility is
equivalent to `p_source | s`; global minimality supplies the latter's failure.
The nonzero Q corner is part of the front-end top-form conclusion, not an
inference from an advertised upper box.

## The adapter gap is real and exact

The matched-parameter lemma does not identify the packet-13 local chart with
the front-end chart. Packet 13 uses

```text
x=T Z,  y=T^(-2) Z^(-1),  wt_T(x^i y^j)=i-2j,
Delta_packet = 2*3-2 = 4.
```

At the normalized `[0,4] x [0,6]` P box, its weight `-8` face is exactly

```text
(i,j) = (0,4), (2,5), (4,6),
```

as packet 13's `C_P(Z)=p0 Z^(-4)+p1 Z^(-3)+Z^(-2)` records. By contrast, the
minimal-source front end has its own signed-strip parameter

```text
Delta_front = beta-alpha = 1,
j-i <= p_source*Delta_front = 2.
```

The packet face terms `(0,4)` and `(2,5)` violate that front-end strip, while
`(4,6)` is on its boundary. Therefore the front-end theorem cannot be
silently consumed as a packet-13 toric face theorem. A source-coordinate
identification (or a proof that the packet's `Delta=4` chart is reached by a
legal operation from the front-end chart) is still required.

This is not a counterexample to either theorem: it is a precise warning that
the two uses of “q=3 source” are not yet source-faithfully identified. If the
parameter/chart adapter is supplied, the lemma above closes H1/H2. Without
it, the passport label alone does not.

## First open bridge and surviving suffix

The first unsupported implication is now split cleanly:

```text
literal q=3 passport/source
  => matched globally minimal front-end parameters (alpha,beta,p)=(2,3,2)
     in the same source coordinates as packet 13.
```

After that implication, H1/H2 follow exactly from the lemma. The packet-13
H3 data remain separate: its leading-face inequalities, finite nonzero face
root, direct `lambda != 0`, constant/removable prefix, affine submersion,
reduced fibers, contacts, and 24-unit budget are not derived here.

## Reproducibility and nonclaims

Run:

```text
python3 research/r30-general-polar-rules/140-q3-minimal-source-bridge/check_q3_minimal_source_bridge.py
```

The JSON receipt reports `PASS_SCOPED_H1_H2_WITH_ADAPTER_GAP`; checker SHA-256
and all frozen input hashes are recorded there. The checker verifies the
rectangle/corner arithmetic for sample odd scales `s=3,5,7,9` and the exact
face/strip mismatch; the all-scale oddness is the elementary divisibility
argument above, not a finite-loop claim.

No universal passport-to-front-end identification, H3 derivation, fixed
partition closure, Keller counterexample, or JC2 conclusion is claimed. No
PLAN, proof-graph, or route-ledger file was edited.
