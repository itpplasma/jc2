# No finite target module contains the ramified Hamiltonian orbit

22 September 2026. **AUTHOR-PROOF; independent review not performed.**
This is a refutation of a differential-module construction, not a proof or
refutation of chart integrality or JC2. Source revisions are in
`source-pins.json`. Only the assigned research directory was written.

## Exact statement on the admitted carrier

Use the actual singular-or-smooth admitted chart from the pinned review:

    R=C[A,B] subset T=C[c,u], L'=C(c,u),
    J_(c,u)(A,B)=q*kappa*u^(e-1), q>=1, kappa!=0.

The boundary map `c -> (A(c,0),B(c,0))` is finite and nonconstant. The
original source overlap is `x=u^(-q)`,
`y=u^(q+e)(c-beta(1/u))`. No extension of the smooth common-face theorem is
used below. Write `v=ord_(u=0)` and

    D_A=(B_u partial_c-B_c partial_u)/(q*kappa*u^(e-1)),
    D_B=(-A_u partial_c+A_c partial_u)/(q*kappa*u^(e-1)).

**Theorem.** If `e>1`, one fixed choice `delta` among `D_A,D_B` satisfies

    v(delta^r(u))=1-r*e  for every integer r>=0.             (1)

Consequently no finitely generated literal `R`-submodule of `L'`
containing `u` is stable under that `delta`. In particular, no finite
`R`-module containing every power of `u` is stable under both coordinate
lifts. Arbitrary finite enlargements and changes of module generators do
not repair this obstruction.

**Proof.** Nonconstancy and characteristic zero imply that at least one of
`A_c(c,0),B_c(c,0)` is nonzero. Choose the corresponding lift and write

    delta=u^(1-e)(a(c,u) partial_c+b(c,u) partial_u),
    a,b in C[c,u], b(c,0)!=0.

For `O=C(c)[u]_(u)`, both ordinary partial derivatives preserve `O`. If
`f=u^k h`, with `h` a unit of `O` and integer `k!=0`, then

    delta(f)=u^(k-e) [k*b*h+u*(a*h_c+b*h_u)].               (2)

The bracket has nonzero residue `k*b(c,0)*h(c,0)`. Thus
`v(delta(f))=k-e`. Starting with `k=1`, the successive integers
`1-r*e` never vanish when `e>1`. Induction proves (1).

If a nonzero finite `R`-module has generators `m_1,...,m_s`, all its
nonzero elements have valuation at least `min_i v(m_i)`: every coefficient
in `R subset T` has nonnegative valuation. A stable module containing `u`
would contain the orbit (1), whose valuations are unbounded below. This is
impossible. QED.

The argument uses the full admitted boundary nonconstancy, but its algebraic
content is not specific to dimension two. It does not address `e=1`.

## Stability is stronger than integrality

For every `e>=2`, the exact polynomial control

    A=c, B=u^e, R=C[c,u^e], J=e*u^(e-1)

has the monic identity `u^e-B=0`. Here `T` is free of rank `e` over `R`,
with basis `1,u,...,u^(e-1)`. Nevertheless

    D_B(u)=(1/e)*u^(1-e)

and (1) holds. Thus integrality does not imply the existence of a finite
derivation-stable module containing `u`. This control has no claimed
retained-source transition and is not a counterexample to A1. It prevents
misstating the theorem as a no-go result for the determinant trick itself.

The valid conditional suffix remains: **any** finite `R`-submodule of
`L'` containing `1` and stable under multiplication by `u` gives a monic
equation for `u`. Equivalently, a finite `R`-module containing all
powers of `u` contains the finite submodule `R[u]`, since `R` is
Noetherian. Neither statement requires stability under `D_A,D_B`.
The reviewed retained-reciprocal contradiction would then apply on the
actual source. No such module has been constructed here.

## A lawful weighting, with its exact loss

Let `h(A,B)` be the pullback of an irreducible polynomial defining the
actual target divisor which is the image of the selected missing prime.
The admitted normal index and generic unramified Kummer cover give

    h(A,B)=u^e v_0(c,u), v_0 in T, v_0(c,0)!=0.

Therefore `h D_A` and `h D_B` both preserve the whole polynomial chart
`T`; their displayed coefficients are divisible by `u`. This uses a
coefficient in the **literal target ring**, unlike multiplication by the
unlicensed factor `u^(e-1)`. On the original source they are precisely
`h(P,Q)` times the original polynomial coordinate lifts, so the two
regularity statements concern the same maps.

Their target actions are now `(h D_A)(A)=h` and `(h D_B)(B)=h`, not one.
This regularization therefore cannot be substituted for the coordinate
derivations in an argument requiring a full target coframe or preservation
by every target derivative. It also supplies no finite `R`-module containing
`u`. The opposite retained valuation still has `v_(w=0)(u)=-1` while all
literal target functions are regular. Local weighted regularity is not a
global monic equation or a global trace-regularity statement.

## Three-dimensional calibration

In the pinned actual C3 normalization, on `c!=0` write

    a=(c*t^3-2*t^2+b*t)/2,
    d=3*c*t^2-4*t+b,
    D_a=(2/d) partial_t.

The prime `d=0` is smooth, and at `c=1,b=0,t=0` the numerator of
`D_a(d)=2*(6*c*t-4)/d` is a unit. It is the same ramified local mechanism,
with `e=2`; the orbit of `d` has orders `1-2r`. Thus the actual C3 control
passes this obstruction. Nothing here supplies a plane-specific bridge.

Exact finite controls were run with the installed infrastructure Python and
SymPy: the monomial charts at `e=2,3,5` satisfy their displayed Jacobian and
monic identities, and four successive lifted derivatives have the claimed
orders. On the C3 slice `b=0,c=1`, direct rational differentiation verifies
`D_a(a)=1` and the first four orbit orders of `d`. The command exited zero.
These are scope controls, not tests of the universal induction or an
independent review. The exact formulas above suffice to reproduce them.

## Handoff

MODE / RESULT: FALSIFY; all finite invariant lattices are excluded for the
chosen transverse lift, throughout the admitted `e>1` scope.

FIRST GAP: a finite literal target module closed under multiplication by
`u`, or another global source contradiction, must be produced without
inferring it from coordinate-derivation stability. The lawful target-factor
weighting repairs regularity but loses the coordinate action.

NON-CLAIMS: no source class is excluded; no monic eliminant, composite-gcd
descent, global trace regularity, inverse identity, or JC2 endpoint is
obtained. The current differential-stability mechanism is stopped for
controller reprioritization. This is not a review of the author's theorem.
