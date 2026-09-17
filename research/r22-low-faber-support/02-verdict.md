# Verdict: scalar-Faber/native-support associated graded layer

17 September 2026. **EXACT-COMPUTATION-SCOPED; OPEN.** The direct checker
and independent Fraction oracle pass. Results are in `results.json` and
`oracle-results.json`.

The first scalar-Faber/native-support layer has a clean arithmetic answer.
For a split `g=u+v`, put `h=g/gcd(u,v)` and `c=min(su,sv)`. The leading
degree of `Phi_m(P)` is supported inside the native rectangle exactly when
`m<=c` or `h|m`. Thus every nonintegral mode with `m>c` is forced to zero.
This applies equally to the resonant `(2,3)` and nonresonant `(3,5)` probes;
nonresonance changes the legal target-shear story but not this associated-
graded support arithmetic.

At every ordered unequal `g=16` split, the result is a substantial finite
filter. For `(2,3)` the first-layer surviving count is 7, 13, 13, 22, 19,
23, or 24 according to the unordered split class. For `(3,5)` it is 11, 20,
21, 36, 30, 38, or 39. These are upper bounds for the full intersection,
not dimensions of a proved solution variety.

The first unsupported implication remains the lower-layer support problem for
the surviving modes, followed by `C_0=κ,C_1=...=C_(r-1)=0`. No support
contradiction or decreasing invariant has been obtained. The next hard step
is therefore a symbolic lower-layer calculation for the finite arithmetic
survivors, beginning with the `h=16` split `(1,15)` and then the `h=8` split
`(2,14)`. A full exact elimination would be premature until that pattern is
understood.
