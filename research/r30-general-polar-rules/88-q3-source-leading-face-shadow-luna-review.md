# Fresh Luna review — q=3 source-leading-face shadow

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
untracked source-shaped shadow candidate. The exact finite-depth identities,
support checks, corner checks, degree-drop embedding, and no-Keller warnings
are sound. The candidate does not prove a source bridge or construct a
Keller pair. No `PLAN.md` or `docs/proof-graph.yaml` edit was made.

## Frozen packet

The synchronized base is

~~~text
b0942c1f39b4d01990c5f06533c17db54bb80149
~~~

The reviewed inputs have these SHA-256 digests:

~~~text
f956a4dbee6ce990021545726a821fdc3b6e1dc86573189db9bc35f2a976199a  85-q3-source-leading-face-shadow.md
25047e774de6f22b42e870c449b8757f690fae98ecebf795bb48fc8033609458  check_q3_source_leading_face_shadow.py
665f22c1042f72024984b198541b14880b20f942e4012473ce61ea7118c1623a  79-q3-opposite-face-full-keller-coupling.md
f90c0e75a1e76bb15e5025ce5b75769b6643995f32d059c44300410569262b48  80-q3-source-leading-face-obstruction.md
~~~

Replay:

~~~text
python3 research/r30-general-polar-rules/check_q3_source_leading_face_shadow.py
PASS q=3 source-leading-face shadow controls
finite-depth full-J shadows: [{'N': 0, 'actual_scale': 5, 'actual_beta': '8/15', 'P_weight': -8, 'terminal_defect_order': 6}, {'N': 2, 'actual_scale': 23, 'actual_beta': '262144/1062347', 'P_weight': -8, 'terminal_defect_order': 14}, {'N': 4, 'actual_scale': 41, 'actual_beta': '17179869184/62577182955', 'P_weight': -8, 'terminal_defect_order': 22}]
degree-drop control: {'actual_scale': 5, 'nominal_scale': 7, 'nominal_beta': 0, 'actual_beta_nonzero': True}
first-row lower-band control: {'s': 5, 'P_weight': -10, 'Q_weight': -22, 'full_J1_status': 'only this row; later rows unresolved'}
lower-prefix control: {'prefix': 'Z=1-t^2-t^3+O(t^4)', 'critical_point_certificate': True, 'keller_mate': False}
scope: source-shaped finite shadows; no legal Keller source
~~~

`py_compile` and whitespace checks also pass.

## Exact Jacobian identity

Write `z=x^2*y`, `H=y^2*(z-1)`, `P=H^2+x`, and

~~~text
T_j=c_j sum_l (-1)^l binom(M_j,l) P^(M_j-l) H^(j+2l+1)/(j+2l+1),
M_j=4j+2.
~~~

Differentiating with respect to the formal variable `H` gives

~~~text
partial_H T_j = c_j H^j (P-H^2)^M_j = c_j H^j x^M_j.
~~~

Since `J(P,H)=H_y=y*(3z-2)` and `M_j=4j+2`, this yields

~~~text
J(P,T_j)=c_j z^(2j+1)(3z-2)(z-1)^j
         =c_j F'(z)F(z)^j,
F(z)=z^2(z-1).
~~~

Thus the displayed identity for `Q_N` is an exact identity in the native
polynomial ring, not a truncated differentiation heuristic. The coefficients
`c_j=(-1)^j binom(3j+1,j)` are the coefficients of
`1/F'(z(F))` at `F=0`; consequently `J(P,Q_N)-1` has a zero of exact order
`N+1` at `z=1`, with next coefficient `-c_(N+1) != 0`.

In the chart `x=t Z`, `y=t^(-2)/Z`, the coordinate determinant is `t^(-2)/Z`.
After `Z=1+t^4 W`, the determinant for `(t,W)` is `t^2/Z`. Therefore the
Jacobian defect has order

~~~text
2+4(N+1)=4N+6,
~~~

and its first coefficient is nonzero. The checker’s orders `6,14,22` are
therefore the correct terminal valuations and include the full inhomogeneous
defect, not merely its face row.

## Support, corner, and face audit

For a summand indexed by `j,l`, the coordinate maxima are

~~~text
4(M_j-l)+2(j+2l+1)=2(9j+5),
6(M_j-l)+3(j+2l+1)=3(9j+5).
~~~

Hence each `T_j` lies in the stated rectangle, and the rectangles are nested
as `j` increases. At the northeast monomial of `T_j`, the coefficient is

~~~text
c_j sum_l (-1)^l binom(M_j,l)/(j+2l+1)
= c_j integral_0^1 t^j(1-t^2)^M_j dt,
~~~

which is nonzero. Only `T_N` can reach the northeast corner of `Q_N`, so the
reported `beta_N != 0` is not a finite-range accident. The toric substitution
also gives `t^4 H=(Z-1)/Z^2`; hence the minimum faces are
`(Z-1)^2/Z^4` for `P` and
`beta_N (Z-1)^(s_N)/Z^(2s_N)` for `Q_N`, with weights `-8` and `-4s_N`.
These calculations support the candidate’s exact face and support claims for
all `N`; the checker samples `N=0,2,4`.

This is a source-shaped family, not an RNS residual theorem: strictness of
every residual rectangle, the full passport, and `J=1` are not asserted.

## Degree drop and prefix controls

Embedding `Q_0` of actual scale five into the nominal scale-seven rectangle
correctly gives a zero nominal northeast coefficient while retaining a lower
actual corner. It is a valid beta-zero/degree-drop control, but it is not a
Keller pair and cannot by itself refute a theorem whose hypotheses require the
advertised scale to be attained.

The lower-prefix control has the exact identity
`t^4 K=(Z-1)/Z^2+t^2/Z+t^3`, so the selected K-level face root has the stated
nonconstant initial prefix. The checker does not claim an integral full root
branch for `t^8 P_ctrl` (the P-face is double and the lower terms can produce a
Puiseux correction); this control is used only for the native prefix/face
compatibility statement. The checker’s Groebner test is a valid no-mate certificate:
the critical ideal is proper and zero-dimensional, hence `P_ctrl` has an
affine critical point and no `Q` can satisfy `J(P_ctrl,Q)=1`. The analogous
shadow polynomial `P=H^2+x` also has, independently,

~~~text
<P_x,P_y> = <9*x-8*y^4, 32*y^9-27>
~~~

as a Groebner basis up to nonzero scalar normalization, so the main shadow is
likewise explicitly non-Keller. The prefix control demonstrates compatibility
of native support with a nonconstant lower prefix; it does not supply a legal
source-to-chart operation or a formal polynomial root branch for a Keller
pair.

Finally, the `s=5` lower-band specialization checks one complete high-y row
and kills it with `p_1=1`, `q_1=(s/2) beta x^(2s-4)`. Its weights `-10,-22`
are below the desired bounds, but later rows and the constant equation are
explicitly unresolved. This is correctly labeled a first-row control only.

## First unsupported bridge and scope qualification

**FIRST BAD BRIDGE:** the full literal q=3 RNS passport together with
`J(P,Q)=1` has not been shown to force the two leading-weight inequalities,
an attained/nonzero Q northeast band, a finite nonzero P-face root, or the
required prefix behavior. The shadow family does not repair that bridge: its
Jacobian defect is nonzero, although it can vanish to arbitrarily high order
in the selected terminal filtration.

The sentence that this “refutes their derivation from any bounded number of
full native rows” is valid only in the displayed `z-1` terminal-row sense.
The note does not prove that every possible finite set of native monomial
coefficient rows is equivalent to that filtration; a proof using a different
row basis could still use information not tested by these shadows. Read in
that narrower, explicitly replayed sense, the finite-depth obstruction is
sound.

## Verdict

~~~text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact finite-depth native shadow identity; terminal defect
  valuation; support, corner, weight, and toric-face formulas; beta-zero
  embedding; lower-prefix and first-row controls; no-Keller boundaries.
FIRST BAD BRIDGE: full J=1 plus the q=3 passport => the desired source-side
  leading-face/corner/root/prefix conclusions.
CONDITIONAL SUFFIX: if the actual Q scale, nonzero corner, and finite-root
  hypotheses are separately supplied, the reviewed opposite-face coupling
  applies; this candidate supplies none of them for a legal source.
NON-CLAIMS: no Keller pair, no universal native-row impossibility theorem,
  no source-to-chart bridge, no prefix removal, and no JC2 conclusion.
REOPENING CONDITION: a proof that uses the complete inhomogeneous equation
  (or a justified row filtration) to close the first bad bridge.
~~~
