# Frozen Q3 independent-oracle plan

The attempted primary computation is Sage's Zariski--van Kampen pipeline split
into `q3_stage1.sage` (critical values and a geometric basis), `q3_fastseg.sage`
(interval-Newton endpoint root enclosures followed by Sage path tracking), and
`q3_assemble.sage` (the intended affine presentation). This pipeline has not
been validated as a certified braid computation and has not produced a group
presentation. The field is defined by the irreducible Q3 polynomial in
`frontier.md`; the selected root is uniquely specified by `(6.48,6.49)`. Its
geometry stage completed, but segment braids and the assembled group are
unfinished.

The proposed independent geometric cross-check is `q3_oracleT.sage`. It does
not form the implicit resultant and does not call sirocco; it tracks the four
roots of `t^4+4t=x`, evaluates `q_a(t)` numerically, and reconstructs segment
braids by adaptive nearest-neighbour continuation. It is exploratory floating
point tracking, is not yet run at Q3, and cannot certify a group result.

The intended independent group check is `q3_groupchk.sage`: from saved braids it
uses the right Artin action on a free group and sends the unsimplified
relations to GAP Todd--Coxeter. The target certificate is index
`[G:<x0>]=1` and abelianization `Z`, which proves `G` is infinite cyclic if
all input braids have first been certified. It has not been run.

The executed independent algebra oracle is `q3_shear_singular.sing`.
Singular constructs the sheared implicit curve directly as a resultant of
the parametrization and computes the discriminant resultant and its gcd with
the derivative in a number field. Sage independently starts from the
unsheared implicit resultant and substitutes the projection. Both give degree
37 and squarefree degree 21 at Q3, versus 23 at `a=2`. This exact check
falsifies the second-projection shortcut; it says nothing about the complement
group.

No SP1/SP3 result is an input. Conditional actual-source transfer uses only
the reviewed abelian-complement consumer for the complete target complement;
the I=1 special-infinity producers are outside scope at `I>=2`.

The `jc2cas` environment on both acluster and scluster provides Singular and
GAP, but neither cluster has Sage on its execution path or in `jc2cas`.
Consequently this Sage pipeline is not runnable as a Slurm array in those
environments. A validated exact segmented braid computation is the first
unresolved bridge to a full group result.
