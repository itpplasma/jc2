# Independent audit of the bounded Euler residue theorem

VERDICT: PASS

REVIEWED SCOPE: For every unchanged pair satisfying the candidate's literal
two-chart membership, constant nonzero Jacobian, common leading forms and
delta-one degree hypothesis, its operator has
`N != 0` and `deg N <= deg a + 1 <= 7`. The quantifier covers every allowed
`d,h,k,r` within this specified chart and profile. It assumes neither the
existence of an affine zero nor admission of this chart for arbitrary sources.

FIRST BAD BRIDGE: none. No repaired scope or extra hypothesis is needed.

## Frozen evidence

The base is `8d79d4c75b1371c08145689836c485408e20c8ab`.
All three SHA-256 values in `lead-euler-residue-freeze.json` match: the
candidate and both exact input `result.md` files. Both inputs also equal
their contents at that base. The saved patch has SHA-256
`0f5b65363858f3e9cec696ce495e5b7ab4d575268bfeb1db9d425e352818da9a`;
its added-file payload reconstructs the candidate byte for byte. The
uncommitted candidate is reproducibly frozen.

## Independent reconstruction

1. With `J=P_s Q_t-P_t Q_s`, the cofactor formula gives exactly
   `E(P)=hP`, `E(Q)=kQ`, and `div E=H=h+k`.
   Write `M=p+q-1` to avoid confusing the Wronskian input's index with the
   present polynomial `N`. That input gives
   `E(s)=t^(M-D) Xi(s,1/t)/kappa`, where `M-D=1`, `deg_z Xi<=1`, and
   `Xi(s,0)=-D A_0 gamma/B_0^(h-1) != 0` in `C(s)`.
   Thus `E(s)=at+b` with polynomial `a != 0`; divergence gives (1).
   The coefficient of `t^(p+1)` in `E(P)=hP` gives
   `a A_0'-(p/2)a' A_0=0`, hence `a'/a=2r'/(dr)`.
   This rational identity does not discard any root of `r`.

2. The exact inverse chart has determinant `-u`, so
   `J_(u,v)(P,Q)=-kappa*u`. Literal membership and the same cofactor
   equations give polynomial `uE(u),uE(v)`. Direct differentiation confirms
   every displayed chart coefficient, including all signs. Their negative
   powers give precisely `deg a<=6`, `deg b<=4`, `b_4=a_6`, and
   `c=-a_6 s+a_5/2-b_3`. Substitution proves the stated pole-bound converse
   and cancels the coefficients of `s^13,s^12,s^11` in `N`.

3. At a zero of `E`, differentiating its two eigenfunction equations gives
   `d(P,Q)dE=diag(h,k)d(P,Q)`. Invertibility of `d(P,Q)` gives determinant
   `hk != 0`; no zero is presumed to exist. If `N` vanished identically,
   the graph `t=-b/a` over `a!=0` would instead be a curve of zeros.
   Thus `N != 0`. On this graph direct differentiation gives the stronger
   identity `det dE=-N'/a+2Na'/a^2`. At its zeros this is `-N'/a=hk`.
   Consequently the off-`a` roots are simple, their residues are `-1/(hk)`,
   and the asserted saturated divisibility holds.

4. At a root of `a` of multiplicity `m`, if `b!=0`, then
   `ord N=m-1` (including `ord N=0` when `m=1`), so `a/N` is regular.
   If `a=b=0` and `m=1`, the quadratic fibre has either a repeated root
   with determinant zero, or two distinct roots whose first eigenvalues
   sum to `2H`. Neither is compatible with each eigenvalue lying in
   `{h,k}` and `h,k>0`.

   For a common root with `m>=2`, the fibre equation is
   `(H-beta)t+c(s0)`, with `beta=b'(s0)`. A fibre zero forces
   `beta in {h,k}`. The other permitted case is exactly
   `beta=H, c(s0)!=0`, with no zero; `beta=H, c(s0)=0` is a forbidden
   zero line. In either permitted case `b` has order one. Writing
   `a=A x^m+O(x^(m+1))`, `b=beta x+O(x^2)`, one obtains
   `N=A beta((1-m/2)beta-H)x^(m+1)+O(x^(m+2))`.
   Thus `a/N ds` has a simple pole with residue
   `1/[beta((1-m/2)beta-H)]<0`. For the zero-free case this is
   exactly `-2/(m H^2)`. The `a^2 c` term has higher order even for `m=2`.

5. These are all finite poles, and every residue is strictly negative.
   If `deg N>=deg a+2`, cancellation of their gcd preserves this degree
   difference; the reduced denominator is nonconstant and therefore has
   a finite root. There is consequently at least one finite pole.
   Meanwhile `a/N=O(s^-2)` makes the residue at infinity zero.
   The residue theorem contradicts the nonempty sum of negative residues.
   This proves `deg N<=deg a+1`, and the chart bound supplies `<=7`.

## Explicit controls and dependencies

For `h=2,k=3`, the bounded fields with `a=1,s^2,s^3,s^4`, `b=2s`, `c=0`
have only the zero `(0,0)`, determinant `6`, and respectively
`N=-6s,-10s^3,-12s^4,-14s^5`. They attain `deg N=deg a+1`.
The bounded field `a=b=1,c=0` has no zeros and `N=-5`; finite poles are
forced only in the degree-contradiction argument, not unconditionally.
The bounded control `a=s^2,b=5s+s^3,c=-1` retains a zero-free common-root
fibre with residue `-1/25`, but fails the required spectrum elsewhere.
Removing the spectrum condition permits `a=s^2,b=5s,c=1`, with
`N=s^3(s-25)`, residues `-1/25,+1/25`, and off-fibre determinant `-25`.
This last control is also outside the chart bounds and is not a source.

Exact symbolic cross-checks of these controls, chart transport, cancellations,
the determinant identity, and both endpoints of the eigenfunction recurrence
passed. Mutations of `b_4=a_6` and the formula for `c` restore forbidden
high-degree terms. The script and its output are confined to
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-7/euler-review-scratch/`.
These are corroborating calculations; the argument above supplies the proof.

UNNECESSARY DEPENDENCIES: The residue lemma itself needs only polynomial
`a!=0,b,c`, `H=h+k` with positive real `h,k`, and determinant `hk` at
every zero of (1). It needs neither coprimality nor eigenpolynomials nor
the preliminary `deg N<=10` calculation. The source hypotheses transport
to this lemma; `deg a<=6` supplies its numerical bound.

REPLACEMENT ARGUMENT: none required; step 5 simplifies the existing argument.

CONDITIONAL SUFFIX THAT SURVIVES: The full-array recurrence is exact, including
`j=0,m+1`. The Jacobian identity `E(J)=(h+k-div E)J=0` is correct and
does not imply that every invariant is constant.

NON-CLAIMS: No full-profile exclusion, local finiteness, completeness,
eigenpolynomial existence, source admission, other-chart transport,
literal-ring integrality, or JC2 conclusion follows.

REOPENING CONDITION: Further progress needs the same-source eigenpolynomial
existence or obstruction step with all membership and Jacobian rows retained.
That is the candidate's stated next gap, not a gap in the theorem reviewed.
