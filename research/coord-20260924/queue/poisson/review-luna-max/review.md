# Independent Luna Max review: affine positive profile on B2

## Freeze and verdict

The exact input pins and hashes are recorded in `freeze.json`. The candidate
names `c059980ccebd4c56385a883ba0ee5628e7b0a032` as its package base. During
this review the checkout advanced to `4b1bdcf1f5c95e14fe54e33b8bdc119e0ba376c6`,
a descendant of that base; the tracked package/crosswalk paths have no diff
between those commits. The two uncommitted candidate files are frozen by
SHA-256. The cited controls are read at their stated immutable commits.

```text
VERDICT: PASS WITH SCOPE
REVIEW STATUS: INDEPENDENT-PASS-WITH-SCOPE
REVIEWED SCOPE: every F=r^2+r+q(alpha*w+beta) in B2 over C with
  (alpha,beta) != (0,0); absence of a polynomial B2 mate with nonzero
  constant Poisson bracket; and absence of a polynomial Keller mate for
  P=F(phi_2)/2 under the specified native decoder.
FIRST BAD BRIDGE: none
REPLACEMENT ARGUMENT: none
```

## Mathematical audit

On `q != 0`, the surface is the chart with coordinates `(q,w)` and
`r=T/q^2`, where `T=w(w-1)`. Writing `K=alpha*w+beta` and `X=2T+q^2`,
direct differentiation gives exactly

```text
q^5 F_q = -2*T*X + q^5*K,
q^4 F_w = X*(2*w-1) + alpha*q^5.
```

Put `e1=-2*T*X+q^5*K` and `e2=X*(2*w-1)+alpha*q^5`. If `alpha != 0`,
the displayed identity
`alpha*e1-K*e2+X*(2*alpha*T+(2*w-1)*K)=0` is correct. At a common zero,
`X=0` would force `alpha*q^5=0`, impossible on this chart. The quadratic
`s=2*alpha*T+(2*w-1)*K` therefore must vanish. It has a complex root. The
packet's explicit choices when `beta=0` or `beta=-alpha` are roots away from
`0,1,1/2`; in all other cases neither endpoint is a root, and `s(1/2)=-alpha/2`
also excludes `1/2`. Thus a root `z` with `T(z)*(2z-1) != 0` exists. The
degree-five equation obtained from `e2=0` has nonzero constant term, so it
has a complex nonzero root `q0`. The elimination identity then gives `e1=0`.

If `alpha=0`, then `beta != 0`. At `z=1/2`, `e2=0` identically and
`e1=beta*q^5+q^2/2-1/4`. This is nonconstant and has nonzero constant term,
so the fundamental theorem of algebra supplies a nonzero root. These are
actual chart points; setting `r=T(z)/q0^2` satisfies the surface equation.
The chart is smooth because `q0 != 0`, and the two chart derivatives vanishing
mean `dF=0` on the surface.

At such a critical point every polynomial `G` has `{F,G}=0`; hence no
nonzero constant Poisson bracket is possible. This proves the B2 claim without
a mate-degree or support bound.

For the plane conclusion, the stated `phi_2` is the reviewed specialization
of the native map: `D=1+x^2*y`, `q=xD`, `w=D^2`, `r=2y+x^2*y^2`.
Its defining relation holds, and `J(q,w)=2q^2`. For either chosen `z`, take
`d0^2=z`, `x0=q0/d0`, and `y0=(d0-1)d0^2/q0^2`. Since `z` is not `0` or
`1`, these are finite and direct substitution gives
`phi_2(x0,y0)=(q0,z,T(z)/q0^2)`. Thus `d(F o phi_2)=0` and
`dP=0` for `P=(F o phi_2)/2`. Consequently `J(P,Q)(x0,y0)=0` for every
polynomial `Q`, ruling out every polynomial Keller mate, including ones that
do not descend from B2.

The displayed expansion of `2P` agrees with direct expansion of `r^2+r+qK`.
The factor `1/2` is also consistent with the reviewed generator identities:
`J(f o phi_2,g o phi_2)=2*{f,g} o phi_2`.

## Checker and evidence limits

`python3 research/coord-20260924/queue/poisson/check_affine_profile.py`
exits 0. It replays the monic `w^2=w+q^2*r` normal form, the three surface
brackets, the decoder relation and generator Jacobians, a sample bracket/chain
rule instance, and the symbolic derivative/elimination identities. It also
checks one specialization (`alpha=1,beta=0`). This is useful identity replay,
not the proof that the degree-five polynomials have roots for every parameter;
that universal step is supplied by the written case split and the fundamental
theorem of algebra. The script does not assert the printed expansion of `2P`
or execute the source-lift proof. Its rational-only rejection control catches
any `Exception`, so it checks rejection but not a particular exception class.
None of these checker limits is a gap in the written proof.

## Source scope and novelty

The decoder/source chain rule is a specific `phi_2` attachment. It supplies no
adapter for arbitrary Keller sources. The reviewed D0 two-layer theorem and
balanced three-layer theorem do not contain this pattern: here the nonzero
weights are `-4,-2,+1`, while the balanced theorem has one negative, one zero,
and one positive layer; D0 explicitly leaves two-negative/one-positive forms
outside that theorem. The X1 halfspace, fixed-q and affine-r scopes do not
cover this mixed profile. HC2's sheared `a*r^m+q^k` family cannot match the
linear `r` term and `q*(alpha*w+beta)` profile simultaneously. U1's affine-r
and cubic controls do not apply to its `r`-degree two, chart-degree-four form. The LND
condition is only necessary for a hypothetical pair; the stated classification
does imply that this `F`, which is not in `C[q]`, cannot itself have an LND
Hamiltonian, and says nothing about the absent mate's whole pencil.

The D0 coprime-root descent requires `gcd(a,h)=1` for bottom depth `a` and
root multiplicity `h`; here depth four and endpoint multiplicity two fail it.
X3's coprime-negative-depth theorem constrains a proposed mate only when its
negative depth is coprime to four, and its prime-depth corollary does not cover
four. R17 requires an actual `(-4,-6)` pair with common bottom `h^2,h^3` and
a multiplicity-four zero of `h`. Here the F-side bottom is `T^2`, so its
square-root profile is `h=T`, with simple endpoint roots; even a hypothetical
depth-`-6` mate would not meet R17's multiplicity condition with this common
`h`. The package's conclusion is right, though its *coefficient* `T^2` of
multiplicity two should be kept distinct from R17's `h`, whose multiplicity
here is one.

Among these exact cited controls, this is a family they leave open, matching
D0's recorded two-negative/one-positive boundary. This supports source
relevance; it is not an absolute novelty search or a controller integration
decision. One provenance phrase in the candidate should be corrected: at the
c63 pin, `10-cubic-native-fibre-obstruction.md` labels itself AUTHOR-PROOF,
independent review pending. Its degree-three family boundary is a useful
structural comparison, but it is not an independently reviewed exclusion at
that pin. This does not affect the present proof, and D0's independent review
itself explicitly leaves two-negative/one-positive forms outside its theorem.
The proof does not exclude rational mates that may have poles at the critical
points, does not produce a polynomial Keller counterexample, and implies no
unrestricted JC2 conclusion.

## Audit fields

```text
CONDITIONAL SUFFIX THAT SURVIVES: none needed; the full stated family and its
  specified source lift are proved.
UNNECESSARY DEPENDENCIES: the prior no-go controls delimit overlap and novelty,
  but the critical-point argument is self-contained. The crosswalk/X2 decoder
  review is relevant to the source interpretation.
NON-CLAIMS: rational mates; arbitrary source adapters; a Keller counterexample;
  or unrestricted JC2.
REOPENING CONDITION: a broader positive profile or different weight pattern
  needs its own critical-point argument; rational-mate exclusion requires
  control of possible poles at these critical points.
```
