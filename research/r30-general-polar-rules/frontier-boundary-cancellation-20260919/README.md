# Boundary cancellation: integration and review map

The mathematical note was written against `f5dede1d`. Before integration,
concurrent `632ba020` independently supplied the reviewed Y2 boundary-image
adapter. Preserve that commit and review154: Theorem 1 in the note is an
alternative derivation, NOT an additional new review or a second task.

New author results awaiting fresh Luna review:

1. The complete generic cancellation normal form
   `x=z^-m`, `y=phi(z)+z^(m+e)w`, together with `c_m=0` from exactness.
2. A polynomial-source exclusion when `phi` is removable by `y-H(x)`,
   including the corollary `e=m=1` is impossible for a missing prime.
3. An all-parameter localized Jacobian-one family with an actual finite
   normalizer, nodal nonproper value, retained/missing endpoint and every
   cancellation and primitive identity. It is not an A2 source.

Read `boundary-cancellation-and-endpoint.md`; replay with:

    python3 check_boundary_cancellation.py --json replay-local.json

The committed `replay.json` records the author's actual run, with source
hashes. It is not an independent review or a full-repository gate result.

For the existing endpoint reviewer, the first substantive checks are the
coordinate/root scope of Theorem 2, the residue calculation in Theorem 3,
and the use of GLOBAL polynomiality in Theorem 4. Check the all-order
family's retained curve, not only its determinant.

The next discovery question is about the essential jet coefficients (12)
and their simultaneous realization in the original polynomial source.
Do not repeat the first cancellation row, infer a contradiction from high
cancellation order, assume the generic normal form holds at every special
endpoint, or turn local parameters into polynomial source coordinates.

`graph-additions.yaml` is a proposed canonical integration fragment for the
new results, not a second graph or a proof promotion. After fresh review,
register only the justified nodes, record the primary Stacks imports in the
canonical literature ledger, preserve all prior scopes, and run the actual
repository gate. No existing mathematical node was silently upgraded here.
