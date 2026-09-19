# BD-4: finite degree-three/four boundary-profile screen

19 September 2026. **EXACT-COMPUTATION-SCOPED; discovery only.** This is the
bounded follow-up requested by packet 08 and the reviewed BD-3 screen. It
tests a finite list of explicit polynomial boundary parametrizations on the
same `Y_a` normalizer contract. It does not classify the remaining
degree-at-least-three profiles and does not construct a finite Keller map.

## Frozen contract and exact question

The packet-08 finite-normalizer contract supplies, for a birational polynomial
boundary parametrization `(A(s),B(s))`,

\[
N=3+C,\qquad C=\deg\gcd(A',B'),\qquad
\min(\deg A,\deg B)\ge N-1,
\]

and the reviewed discriminant-budget consequence gives

\[
\max(\deg A,\deg B)\ge N+1.
\]

The equality `C=deg gcd(A',B')` is used here only as the finite
boundary-profile adapter recorded in SG06. The checker independently verifies
birationality of each displayed parametrization by factoring the exact
resultant `Res_s(A-U,B-V)`: it has one irreducible nonconstant factor with
exponent one.

The first numerical consequences are immediate.

* If `deg A=3`, then `3 >= N-1 = C+2`, while `C>=1`; hence `C=1`, `N=4`,
  and the max-degree inequality forces `deg B>=5`.
* If `deg A=4`, then `C` is either `1` or `2`. For `C=1`, `deg B>=5`; for
  `C=2`, `deg B>=6`. Values `C>=3` already violate the minimum-degree
  inequality.

These are necessary restrictions, not an existence statement.

## Exact finite profiles

The checker tests five non-monomial profiles. Two have equal low degrees and
are excluded by the max-degree inequality; their leading terms also admit an
explicit legal triangular target shear, which lowers one coordinate below the
minimum degree. Three profiles pass all displayed necessary screens:

\[
\begin{array}{c|c|c|c|c}
\text{name} & \deg A & \deg B & C & N\\ \hline
\text{cubic degree-5 survivor} & 3&5&1&4\\
\text{quartic degree-5 survivor} & 4&5&1&4\\
\text{quartic degree-6 }C=2\text{ survivor} & 4&6&2&5
\end{array}
\]

For the first survivor one may take

\[
A=s^3-3s,\qquad B=s^5-\tfrac54s^4.
\]

For the second,

\[
A=s^4-\tfrac43s^3+2s^2-4s,\qquad
B=s^5-\tfrac54s^4+\tfrac52s^2-5s.
\]

For the third,

\[
A=s^4+s^3,\qquad B=s^6-\tfrac32s^5.
\]

Their derivative gcd degrees are respectively `1,1,2`; exact resultant
factorization confirms generic parametrization degree one. Since the degree
pairs `(3,5)`, `(4,5)`, and `(4,6)` have no divisibility allowing a leading
term cancellation by `B-p(A)` or `A-p(B)`, the checker finds no degree-dropping
triangular target shear in these three cases.

As shear controls, the cubic pair

\[
A=s^3-3s,\qquad B=s^3+\tfrac32s^2-6s
\]

has `C=1`, and `B-A=\tfrac32s^2-3s`; the quartic pair

\[
A=s^4-\tfrac43s^3+2s^2-4s,\qquad
B=s^4-\tfrac43s^3+4s^2-8s
\]

has `C=1`, and `B-A=2s^2-4s`. Both are therefore rejected after the legal
shear as well as by `max(deg A,deg B)<N+1`.

The monomial controls `A=s^m`, `B=s^{m+1}` for `m=2,3,4` reproduce the
packet's local contradiction `C=m-1`, `N=m+2`, and `N>deg(A)+1`; they are
calibrations only.

## Result and first gap

The exact result is a bounded screen:

* cubic first degree is possible only at the necessary-profile level with
  `(C,deg B)=(1,\ge5)`;
* quartic first degree has the necessary profiles `(C,deg B)=(1,\ge5)` or
  `(2,\ge6)`;
* the three displayed non-monomial profiles survive all tested degree and
  shear conditions.

Thus the bound is insufficient to exclude non-monomial degree-three/four
profiles. Their survival is not a counterexample: no map from `Y_a` to the
target, no Keller restriction on the open plane, and no finite normalizer are
constructed here.

The first unsupported implication remains

```text
arbitrary JC2 source
    -> finite Y_a normalizer satisfying packet-08 and SG06 hypotheses.
```

Even after that contract is granted, the next open step is a new restriction
on the surviving non-monomial profiles (or a proof that their additional
surface/source constraints are impossible). This task supplies no universal
classification, no degree cap beyond the displayed finite list, and no JC2
conclusion.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/153-bd4-boundary-profiles/check_bd4_boundary_profiles.py
```

The checker writes `bd4-boundary-profiles.json` and reports
`PASS_EXACT_BD4_FINITE_BOUNDARY_PROFILE_SCREEN_WITH_SCOPE`.
