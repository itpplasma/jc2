# Pencil node-letter certificates

**Status: EXACT-COMPUTATION-SCOPED; common-tube adapter OPEN.**

`frame.g` finds free-group conjugates of recorded local generators. The six
archived certificates cover `A1`, `A2`, `A3`, `F4`, `T34`, and `c295`. After
repairing the multiline `GENS` parser, `check_certificates.py` verifies by
free reduction that each archived list generates every free generator. GAP
regenerated a `freecert` with quotient subgroup index one for each case, and
the independent Python checker accepted the regenerated and archived
certificates. The bounded outputs and a deliberately corrupted-expression
negative control are in `logs/`.

This establishes generation for the displayed presentation words. It does
not certify that the chosen free-group conjugators are paths in a single
genuine normal-circle tube. The stated `GENS` check also does not establish
that geometric interpretation. That is the first gap needed before applying
the reviewed common-tube defect inequality or claiming FF(C).

Conditional finite consequence: if all selected conjugators admit the
required common-tube realization, the certified local subgroups generate
the corresponding six complement presentations. This condition is not
proved here; no new actual-source exclusion follows.
