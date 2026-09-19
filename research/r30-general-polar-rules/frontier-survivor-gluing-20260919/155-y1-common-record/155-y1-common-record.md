# Y1 same-source missing-divisor record interface

19 September 2026. **EXACT-COMPUTATION-SCOPED; interface control.** This
packet fixes the record that the global yellow lanes must share. It validates
identity and provenance across finite algebra, retained/missing divisors,
normalization, filling, Hurwitz transport, discriminant data,
trace/codifferent data, and source cohomology. It does not manufacture a
source-faithful record for a hypothetical Keller pair.

## Exact obligation

The common object required by Y1 is one record

```text
(E,R,q,p; e_i,d_i; v_E(x),v_E(y); Gamma,H,H_fill;
 finite algebra; normalization graph; retained/missing primes;
 based meridians; infinity relations; Hurwitz data; discriminant data;
 trace/codifferent; source cohomology)
```

Every component must carry the same immutable `source_id`, source-pair
digest, and frozen base commit. A graph copied from one model, a permutation
action copied from another, or an anonymous retained meridian is rejected by
the validator. The validator also requires explicit retained and missing
labels, rather than inferring them from a drawing or from a target-only
permutation record.

## Frozen control

The JSON input is deliberately a synthetic interface fixture. It has a
symbolic Jacobian-one pair as a harmless source identity and records formal
retained/missing labels in order to exercise the cross-lane schema. The field
`source_bridge_status=MISSING` and `realized_source=false` are mandatory, so
the fixture cannot be consumed as a Keller-source witness. The finite
presentation, Hurwitz matrix, discriminant summary, trace/codifferent block,
and cohomology block all repeat the same source identity.

The checker verifies:

* the required blocks and nonempty retained/missing divisor lists;
* common source identity, source-pair digest, and base commit in every block
  and every nested source-labelled component;
* unique labels for retained and missing primes and explicit target
  components, valuations, normalization vertices, and based meridians;
* normalization vertices and graph edges are source-labelled;
* filling, Hurwitz, discriminant, trace/codifferent, and cohomology blocks
  are present and source-consistent;
* independent mutations of a nested `source_id`, `base_commit`, and
  `source_pair_sha256` are rejected, demonstrating that the checker detects
  cross-source assembly rather than merely accepting a well-shaped JSON
  object.

## First unsupported bridge

The first open implication is the construction of this record from an actual
hypothetical nonproper Keller map:

```text
actual Keller source
  -> complete source-labelled finite normalization, graph, meridians,
     infinity relations, Hurwitz data, trace/codifferent and H^2 data.
```

Y2 may supply an endpoint geometry, but it must be attached to this same
record. Y3 and Y4 controls consume the filling and transport blocks only
after their source labels are supplied. The checker therefore records a
schema/control result, not a same-source contradiction or a JC2 theorem.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/155-y1-common-record/check_y1_common_record.py
```

Expected output:

```text
PASS_EXACT_Y1_COMMON_RECORD_INTERFACE_WITH_SCOPE
```
