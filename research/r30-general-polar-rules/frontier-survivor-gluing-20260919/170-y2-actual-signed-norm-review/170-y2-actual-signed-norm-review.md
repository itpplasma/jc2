# Independent Luna Max review: Y2 actual signed-norm control

20 September 2026. **PASS WITH SCOPE.** The checker
`check_y2_actual_signed_norm_control.py` replays as
`PASS_EXACT_ACTUAL_SIGNED_NORM_CONTROL_WITH_SCOPE`.

## Replayed claims

The literal source is

\[
 F=(x,y+xy^2),\qquad J(F)=1+2xy\ne1,
\]

and the normalization relation is

\[
 W^2+W-UV=0,
 \qquad W'=-W-1.
\]

The review independently checks the missing and retained primes

\[
 E=(U,W+1),\qquad R=(U,W),
\]

and the target factorization

\[
 V=y(1+xy).
\]

At the generic boundary points it confirms the exact rows

\[
 E:(-1,+1),\qquad R:(0,0),
\]

with zero weighted row sums for \(h=V\). It also verifies

\[
 \operatorname{Norm}(y)=-V/U,
 \qquad
 \operatorname{Norm}(1+xy)=-UV,
 \qquad
 \operatorname{Norm}(y)\operatorname{Norm}(1+xy)=V^2.
\]

The checker derives the identities modulo the normalization relation and
rejects both a mutated valuation row and a mutated source identity. The
packet is tied to the sibling Y1 source record at base `400859db`.

## Scope decision

The source is explicitly non-Keller. Therefore this is a source-faithful
negative control, not a contradiction for a Keller pair. The first unsupported
bridge is correctly stated as

\[
 \text{signed norm/class identities for an actual source}
 \Longrightarrow
 \text{an effective sign, retained-ideal, or }J=1\text{ exclusion}.
\]

No arbitrary Keller-source adapter, retained-ideal theorem, or JC2 conclusion
follows. No repair was needed.

## Frozen inputs

* note: `a88cdb5ea141e02de8c51fc4ff106e3484f4b89ae3de6f672fe57b33a00e16b8`
* checker: `ae99a221cd4cf92f3c04d8e4c60169c2cce8d80a8c748db674c43613dd9a2d60`
* input record: `aa4b50bef1a4bd2723745c88d3af6f4a4136272299d167aba888c2bcbab5c224`
* receipt: `25be13c4a14ba0833d5144f0211b385d9efbe0da2067bcba5694c06ca2039b75`
