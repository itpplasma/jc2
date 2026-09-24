# Independent audit of the projection generators

Subtask assigned to `row8c_projection_group`; no repository edits were made
by that worker.

For the full divisor, every nonvertical component is finite over `X=P` when
its normalization is `A1` and `P` is nonconstant. Its equation is monic in
`Y=Q`. A generic fibre meridian system for all such components, together
with one lifted base lasso for each vertical line `{X=a}`, generates the
full affine complement. Base lassos around finite branch values of the
monic equation die after restoring those fibres: all roots stay bounded on
a compact disk, so a sufficiently large constant `Y` gives a section. The
vertical lassos cannot be dropped from the full group in general: for
`D=V(Y^2-X^3) union V(X)`, the map `X` to `C*` detects the vertical lasso,
while every meridian in a generic vertical fibre has zero `X`-winding.
This is a topological control, not a Keller source.

The row-8c degree gate guarantees only the active components are nonvertical;
actual-source finiteness supplies finite projection for any other
nonvertical divisor component. In the actual monodromy representation,
vertical components are inactive and their meridians act trivially. The
audit also confirms the frame boundary: a fibre arc can be selected as one
component's tube stem for one chosen point, but no theorem aligns the whole
fibre generating frame with all separately chosen component tubes. The
multi-active fixed-core review explicitly leaves generation after such
separate transport open.

This audit establishes the projection generating lemma and its scope only;
it does not evaluate any Keller-source connector correction or the G18
cycle-budget inequality.
