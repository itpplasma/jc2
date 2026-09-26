# Bounded local Q3 full-group attempt

Command: `timeout 120 sage q3_full_zvk.sage Q3 12416000000/17739 -24217600000/53217 2166400000/17739 -307424000/17739 73045600/53217 -113480/1971 1`

Exit status: 124 (`timeout` reached the local 120-second limit). Before
timeout, Sage constructed the exact degree-six number field at the real
embedding near `6.48359861020500` and reported the exact x-discriminant
factor-degree pattern `[(1,1),(1,6),(2,3),(7,2)]`. The call then stalled in
the all-at-once `braid_monodromy(F)` computation. No complement-group verdict
is obtained from this attempt.

The exact geometry stage `q3_stage1.sage` completed in 107.5 seconds and
returned 11 critical values and 34 segments. It saved `st1_Q3.sobj`.

The frozen segmented pipeline needs Sage. The `jc2cas` environment on both
acluster and scluster has Singular and GAP but no Sage executable, so no Slurm
array was submitted. A new exact monodromy engine or a Sage-enabled worker is
needed to continue the group computation. The number-field input and
independent Singular squarefree-degree certificate are `q3_field_check.sage`,
`q3_shear_singular.sing`, and `generic_shear_singular.sing`.
