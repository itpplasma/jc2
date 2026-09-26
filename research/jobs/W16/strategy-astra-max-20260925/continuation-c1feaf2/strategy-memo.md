# W16 strategy after the c1feaf2 batch

25 September 2026. Advisory synthesis for the JC2 controller. Input base:
`c1feaf2b07555dfc8c2b5c1da993b1c67edcf508`. No canonical state or theorem
status is changed. W16_INTEGRALITY and W16_SCOPE_ASSEMBLY remain OPEN.

**The next source theorem to review and integrate is the uniform arithmetic
coverage adapter.** The controller's primary-source check of Moskowicz,
arXiv:1810.08202v2, changes the frontier more than another coefficient cell.
For the exact-J source leading profile

```
deg_y(P)=d*h, deg_y(Q)=d*k, gcd(h,k)=1,
lc_y(P)=alpha*rho^h, lc_y(Q)=gamma*rho^k,
G=gcd(d,deg_x rho), with gcd(d,0)=d,
```

the paper's Theorem 2.6 excludes `G=1,2` when rho is nonconstant. For constant
rho the explicit large prime source shear and its Theorem 1.1 give the same
conclusion for `d=1,2`. Theorem 2.7 separately covers every source pair with
one partial degree 2. These conclusions use the original polynomial source
pair and exact nonzero constant Jacobian. They are independent of chart
`q,e,beta`, the number of missing primes, strict delay, or root positions.

The resulting automorphism is incompatible with membership in even one
admitted W16 chart: `R=S` would put the source coordinate x in the chart,
although its image is `w^q`, polar at `u=0`. This is a missing-boundary
contradiction. It does not infer reciprocal integrality, and does not confuse
that missing pole with the retained pole of `1/x`.

The exact literature adapter is frozen in
[the source coverage packet](children/quadratic-source-scope/result.md).
Its proof and applicability await fresh independent review. The live
terminal family outside this adapter has **`G>=3`**, which is stronger than
`d>=3`. This is the source class to retain in future W16 capsules.

The concrete scheduling consequence is substantial. Both fixed `(4,6)`
systems with `d=2,rho=x^3(x-1)` are source-covered, for every strict delay.
So is the whole d=2 nonpower-rigidity task, even when `h,k` vary. The new
low-beta `(2,3)` proof and its nonconstant-r extension add no source scope
beyond the paper. Correct their displayed membership rows and preserve the
proofs, but retire them as new JC2 exclusion targets. The exact per-capsule
mapping is in [queue-coverage.md](queue-coverage.md).

## The source frontier

The immutable target remains every polynomial Keller pair, with the four
polynomial inverse identities or an exact counterexample. Use
`R=C[P,Q] subset S=C[x,y]`, target field `K=Frac(R)`, source field
`L=Frac(S)`, and finite normalization `A=Norm_R(L)`.

The current geometry supplies every actual missing prime, one common linear
source frame, and the full common Kummer normalization, including quotient
points. All-chart source membership computes A. The actual boundary ideal
is nonprincipal and has an explicit common derivative denominator. None of
these facts proves `A=S`. In the common frame each chart has
`x=w_i^q_i`, `c_i=w_i^(q_i+e_i)*y+beta_i(w_i)`, and both unchanged outputs
satisfy every exact membership row. These inputs apply to a single missing
prime as well as several; a result requiring at least two primes cannot
replace the one-prime case.

The first universal gap is a consequence of the complete polynomial source
pair that excludes the nonempty missing boundary after the arithmetic
filter. The reviewed reciprocal consumer already works at every admitted
q; another proof of that consumer cannot supply its hypothesis.

At q>1 the arithmetic implication is applied to the literal source
coefficient array, not to the chart pair with monomial Jacobian. The
existing general-n reduction is reviewed at q=1. Its arbitrary-q source
shear extension is an author lemma in the first-lower-row child and needs
review before it becomes an established terminal reduction at that scope.

| Reviewed batch input | Information added | Source class still live |
|---|---|---|
| Low-beta `(2,3)`, constant rho | Correct fixed-profile exclusion, with corrected membership factors | The whole degree-2 source class was already covered by Moskowicz; it is not a new surviving frontier. |
| Associated-graded cancellation | Exact membership and equal leading symbols can leave an unbounded lower Jacobian gap | Every all-row or complete-source producer; no automatic principal-symbol lift. |
| Actual boundary ideal and common denominator | Nonprincipality and simultaneous denominator identities in the literal finite normalization | Denominators may vanish; no differential stability or cross-prime contradiction follows. |
| Quotient-point divisorial Fittings | Correct local exponents and canonical characters, with quotient point retained | Point data and full source extension; the determinant alone supplies no new `q,e,g` restriction. |
| Deck characters | The forcing monomial has the required determinant character | Invariant source membership plus all exact coefficients remain unsolved. |
| Deck trace | Trace zero can coexist with an individual retained pole | Integrality still needs a source producer. |
| Multi-prime common leading factor | One rho and beta-sensitive bounds constrain the same source arrays | Constant rho and compatible degree bounds survive; all beta-bearing lower rows remain necessary. |

The newly surfaced strict-source packets also remain properly scoped.
Multiple vertical fibres yield product divisibilities and budgets, but are
vacuous in the no-content case. Reduced derivative Bézout cofactors can have
poles exactly where the global degrees drop; clearing the denominator there
gives no contradiction. The selected nilpotence block does not force its
target into the nilpotent-coordinate ideal. Fresh PASS reviews now exist
for all three packets. Preserve these controls and advance only their stated
missing implications, with `G>=3` imposed on any source producer.

## Four continuation probes

Four distinct Luna children returned author-level packets. None is promoted
here; each freeze retains the requested base and exact worktree evidence.

1. [Source prior coverage](children/quadratic-source-scope/result.md).
   This job was redirected as soon as the prior theorem was identified.
   It proves the applicability formulas `A=h*G,C=k*G` and checks both the
   nonconstant and constant-rho branches. Its consumer is
   W16_SCOPE_ASSEMBLY, with immediate consequences for W16_INTEGRALITY's
   queue. The closest hostile controls have zero or nonconstant Jacobian;
   they do not satisfy the theorem's Keller hypothesis.
2. [First lower source row](children/shared-rho-lower-row/result.md).
   For `phi=b/(p*a)-d1/(q*c)` the homogeneous exact-J row gives
   `(rho*phi^d)'=0`. Subtracting normalized membership rows cancels beta
   exactly; its degree inequality is already implied by the top-row bounds.
   This retires that subtraction as a new cross-prime discriminator. It
   leaves the individual beta-bearing rows open, and also supplies the
   conditional target-shear reduction at arbitrary chart q directly in the
   original source arrays.
3. [Intrinsic derivative defect](children/intrinsic-derivation-defect/result.md).
   One generic primitive element of the actual boundary ideal has valuation
   one at every missing prime. At a ramified prime of index e, its two
   derivative principal parts share the normal gradient direction, and at
   least one has pole order e-1. The common denominator must have that much
   vanishing. This is precisely the tame different, including arbitrary
   separable residue extensions; finite simultaneous genericity creates no
   extra cross-prime obstruction. Primitivity alone does not give sharpness.
4. [Finite quotient germ](children/finite-quotient-germ/result.md).
   The stronger local obstruction also fails. For `g=2,e=3`, the invariant
   finite pair `F=c^4+4*u*c`, `H=c^6+6*u*c^3+6*u^2` has
   `J_(u,c)(F,H)=-48*u^2` and local degree 8. Replacing u by `u^k` gives
   `g=2,e=3k` for every positive odd k. This repairs the old monomial
   control's failure of finiteness. It is a local control, not a Keller source.

The last control identifies the missing source predicate particularly well.
For `q=2,e=3,beta(w)=w`, put `z=1+x^2*y`. Its rational source pullback is

```
P=x^2*z^4+4*z,
Q=x^3*z^6+6*x*z^3+6/x,
J_(x,y)(P,Q)=24.
```

Direct exact differentiation verifies the identity; `x*Q` has residue 6
at the retained line `x=0`. Thus this one model meets finiteness, invariant
germs, and exact chart J, while failing original-source polynomiality in Q.
A proposed stronger local Fitting obstruction must distinguish this model
using the full source membership, rather than another local determinant.

## Subsequent theorem work

After the arithmetic adapter is reviewed, the most concrete surviving
coefficient theorem is the existing **unbounded delta-one source family**,
with the exact cutoffs in the queue table. Keep the square branch at `d>=3`
and the nonsquare `[3,1]` branch at even `d>=4` as separate families; do not
replace the covered d=2 calculation by one isolated d=3 or d=4 cell.

For a first continuation I would use the square-branch capsule. Its exact
claim is that no same-pair full R/J/H array exists for `delta=1`,
`rho=eta^d`, `d>=3`, coprime `h,k>=2`, with eta constant, a double root,
or a triple root in the selected chart. The first decisive checkpoint is
the next genuinely forced differential modulo the already-solved first row
and its `C/eta` resonance: compute its actual polynomial numerator from the
same finite P,Q, and test every root and infinity together with the end
membership rows. Return a new incompatibility or an exact no-go for that
test. Recomputing `ds/eta` exactness is not a result. This would remove an
unbounded surviving source family; it would still leave nonsquare delta-one,
higher delay, and arbitrary chart classes open.

The next distinct coefficient choice is `strict-membership` on the
nonsquare `[3,1]` family: `rho=c*((x-a)^3*(x-b))^(d/2)`, `a!=b`, even
`d>=4`, with all `h,k` and every lower coefficient retained. Its first
correction is unique, so there is no rational homogeneous resonance to
remove a later pole. The next checkpoint is a common numerator constraint
at both roots and infinity from the next forced row and the end membership
rows. The complete d=2 zero-J controls remain diagnostics of weakened
equations; their already-covered nonzero-J locus is not a new target.

For universal scope, retain one common-array producer using all actual
beta-bearing chart rows and exact source J on `G>=3`. Its next claim must
use those rows individually or an invariant of the full pair. The new
beta-free no-go supplies the first hostile check. The derivative-denominator
and local-finite-germ packets show why filling this role with ordinary
different data or local compatibility will not advance it.

Stop the seven retired shortcuts named in the task. Also consume the new
controls before reopening beta-free row subtraction, sharp local derivative
poles, or local finiteness as universal separators. Preserve the current
CAS logs: the 49-variable kappa query still has no explicit exponent or
multiplier certificate, and the source theorem does not invent one.

Canonical queue changes and any consumer-prior reassessment belong to the
controller. First remove covered source targets and reconcile the residual
unbounded capsules; then run dispatch. The current prior values 5 and 4
should not be used to retain redundant d=2 jobs merely to fill capacity.
No host compute, canonical file edit, commit, or push was performed here.
