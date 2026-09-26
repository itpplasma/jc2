# Pivot: closed fibres and target-coordinate freedom

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer: `W16_SCOPE_ASSEMBLY`. Mode: DISCOVER/FALSIFY; exact scoped block.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
The two-mechanism budget is exhausted; no authority or queues are changed.

## Frozen frontier and first mechanism

The input is the immutable runtime `review-norm/candidate.md` at
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-5/`.
Its SHA-256 is `2b3bf5cfe768f1ed4e4917266372ceb0b3cbf8f22ebc30190577047520561a89`.
It supplies, subject to its separate review, the generic-frame relation
`D=sum_i q_i f_i deg(Gamma_i)+sum_j F_j m_j`, with `m_j>=E_j+1`.
Here `D` is polynomial source degree, `mu=[L:K]` is field degree,
`q_i` is a source-coordinate pole order, and `e_i,f_i` are affine normal
indices and residue degrees. None is an image-curve degree.
The archive `c63b7036:research/keller-iteration-discrepancy-20260909.md`
already supplies `mu<=lambda`; iteration is not a new consequence.

Mechanism 1 tested joint variation of source lines through their collision
secants. The existing `backward-collision-inverse-max/proof.md` and its
independent review already construct a closed smooth planar relation with
etale projections, exact area-form difference, and a surjective quasi-finite
secant map. Thus these properties do not produce a collision-free line.
Its missing polynomial plane-target equalizer is explicitly recorded there.
This branch is stopped without reopening the interior-cancellation package.
Even the genuine polynomial automorphisms `(x,y)->(x,y+x^n)` have, for
every generic source line, degree-n images smooth in the affine plane whose
entire arithmetic genus lies at infinity. Moving lines alone supplies no
uniform ceiling on this infinity contribution. These are separate controls,
not pieces of a constructed noninvertible Keller source.

## Strongest result: fixed affine data, unbounded full image degree

Mechanism 2 tested whether full boundary-image degree can be bounded from
normal ramification, residue maps and affine branch singularities. The
following extension of the existing cubic control defeats that implication.
It is one coherent finite cover, with every prime over its branch curve kept.
For each integer `n>=2`, put

```
Y=Spec C[s,w],  M={s=0},  U=Y\M,
A=s-3w^2,      B=s*w-2w^3,
pi_n=(A,B+A^n),
g_n(a,b)=4a^3+27(b-a^n)^2.
```

Then the following statements hold simultaneously for every n:

```
mu=3,  r=1,  e_M=2,  f_M=1,
J_(s,w)(pi_n)=s,  div_Y(g_n(pi_n))=2M+N,
N={4s-9w^2=0},  e_N=f_N=1,
Gamma_n=pi_n(M): (a,b)=(-3w^2,-2w^3+(-3w^2)^n),
deg(Gamma_n)=2n,  delta_aff(Gamma_n)=1,
delta_infinity(Gamma_n)=(2n-1)(2n-2)/2-1.
```

Proof. The target shear has inverse `(a,b)->(a,b-a^n)` and determinant one.
Moreover `w^3+a*w-(b-a^n)=0` and `s=a+3w^2`; consequently
`C[s,w]` is free of rank three over the target ring, with basis `1,w,w^2`.
It is the full normalizer in its fraction field. Differentiation gives J=s;
substitution gives exactly `g_n(pi_n)=s^2(4s-9w^2)`.
Over a generic boundary parameter tau the fibre polynomial factors as
`(T-tau)^2(T+2tau)`. Its double root is missing; its simple root has
`s=9tau^2` and is retained. Thus the asserted primes and indices are complete.

The boundary parametrization is birational, since away from a=0 its inverse
is `w=3(b-a^n)/(2a)`. A generic target line restricts to a polynomial of
degree 2n in w. Target shears preserve the sole affine cusp, whose normalized
local ring is `C[[w]]` over `C[[w^2,w^3]]`, of colength one.
The normalization is P1, with exactly one point over target infinity, so
the normalization exact sequence and the plane arithmetic-genus formula give
the displayed infinity delta. In fact its local equation at `[0:1:0]` is
`4z^3 h^(2n-3)+27(h^(n-1)-z^n)^2=0`.
The genus formula uses [Stacks, plane curves](https://stacks.math.columbia.edu/tag/0BYA).
The unbounded infinity singularity has been retained, not discarded.

The same example also keeps the complete selected chart and its constant
Jacobian after localization. Set

```
x=1/s, y=s^3*w-s^2, T=x^3*y+x=w,
P_*=x^(-1)-3T^2, Q_*=x^2*y+1-2T^3,
pi_n=(P_*,Q_*+P_*^n),  J_(x,y)=-1.
```

This has the unchanged chart `x=u^(-1), y=u^3*c-u^2`, with
`q=1,e=2,beta(w)=w`, and the same literal target subring for every n.
Its normalization, marked primes, residue degrees and affine singularity
remain unchanged. Nevertheless the full target image degrees are unbounded.
The absent hypothesis is exact: `U=Spec C[x,x^(-1),y]`, not A2.
`P_*` has a simple pole at x=0; the second sheared output has a pole of order
n there. Thus there is no polynomial-source degree D for this rational pair.
In particular `deg(Gamma_n)=2n` must never be substituted for D in the candidate.
No target-infinity valuation data are claimed fixed under these shears.

## A closed-fibre relation locating information the divisors lose

For an actual Keller source, finite normal `pi:Y->A2` is flat of rank mu:
a normal surface is Cohen--Macaulay, and its finite module over each regular
target local ring of dimension two is free. For a closed target point p put

```
ell_z = length_C(O_(Y,z)/(P-P(p),Q-Q(p))),
n_X(p) = number of retained source points over p.
Then n_X(p) + sum_(z in (Y\X) over p) ell_z = mu.             (CF)
```

Every retained length is one because the original source map is etale.
The sum counts all omitted closed points once, even where several missing
primes meet; quotient-point local rings must be used, not a covering chart
with its extra degree. This is a closed-fibre statement, not a generic
normal-index sum. Finite locally free rank and fibre length are as in
[Stacks 29.49](https://stacks.math.columbia.edu/tag/02K9).

In the coherent control, the generic retained count over Gamma is one, but
over its cusp `(a,b)=(0,0)` the fibre algebra is `C[w]/(w^3)`, entirely
supported at `(s,w)=(0,0)` in M. Thus `ell=3` although `e_M*f_M=2`, and
the retained count drops to zero. Target shearing preserves this excess.
A generic retained-sheet theorem therefore cannot be used pointwise at
singular image values. This is the exact additional obstruction to test.

## Exact remaining implication and two fresh task capsules

No opposite bound `D<=sum_i q_i f_i deg(Gamma_i)+mu` is obtained.
The controls defeat a bound derived only from affine ramification, affine
singularity data, localized exact J and admitted chart regularity. They do
not refute a bound using the full polynomial source and its retained endpoint.
In particular neither r>=2 nor W16 is proved. The following are proposed
jobs, not established implications or scheduled work.

1. **Singular-value retained-fibre bound** — consumer `W16_SCOPE_ASSEMBLY`.
   Premise -> consequence to prove or falsify: one actual polynomial-plane
   source with a singleton missing prime -> for every singular p of its
   target image, `sum ell_z<=mu-1`, hence a retained point over p by (CF).
   This deliberately strengthens the existing generic deficit; it is not
   implied by it. Hostile control: the same cubic cover, with ell=3 at its
   cusp despite generic ef=2. First concrete test: compute the complete
   local fibre ideals at each singular image value in an actually admitted
   chart, descend any quotient chart to `O_(Y,z)`, and isolate precisely
   where polynomial extension at the retained endpoint rules out this
   cusp's excess. Keep all branches and all omitted points in the sum;
   inability to bound that excess is an exact block, not a reason for jets.

2. **Degree descent from the complete image pair** — consumer `W16_SCOPE_ASSEMBLY`.
   Premise -> consequence to prove or falsify: an actual singleton source,
   generic source line L, and `D>q*f*deg(Gamma)+mu` -> an explicit polynomial
   source/target coordinate change reducing D. Such a theorem, iterated to
   a degree-minimal representative and then combined with the candidate,
   would exclude the singleton. All inverse changes and the new generic
   frame must be transported; neither q nor the image degree is invariant.
   Hostile controls: the entire sheared cubic family and the triangular
   polynomial automorphisms; raw image degree or infinity genus cannot
   authorize a descent. First concrete test: compute the leading forms of
   the same P,Q and the full equations of F(L),Gamma, then test whether a
   single elementary target shear simultaneously has the required leading
   cancellation and decreases D. If leading powers are not compatible,
   return that precise obstruction; do not assert a reduction theorem from
   a genus ledger or repeated scalar norms.

`controls.py` supplies bounded exact algebraic controls, not a universal
search. `control-output.json` records their outcomes; `freeze.json` pins
the exact inputs, output hashes and exclusive-worktree patch digest.
