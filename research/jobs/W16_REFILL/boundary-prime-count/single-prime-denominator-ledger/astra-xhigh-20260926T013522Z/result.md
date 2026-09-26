# One missing prime: the exact denominator filtration of all target jets

**AUTHOR-LEVEL — independent Astra xhigh review required.**
Worker 5.3; consumer `W16_SCOPE_ASSEMBLY`; 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

**Result: genuine narrowing / uniform termination obstruction.** The reviewed
first-derivative denominator bound extends to an exact all-order ideal:
with one missing prime of ramification index `e>1`, clearing every target
jet of order at most `N` requires precisely its `(Ne-1)`st symbolic power.
The clearing ideal in the literal target ring is exactly `(h^N)`, where
`h` defines the image curve. The reflexive jet modules exhaust the source
ring and never stabilize. This is compatible with a hypothetical source;
it closes the bounded-denominator termination mechanism, not W16.

## Scope and exact statement

Keep one unchanged polynomial pair
`R=C[P,Q] subset S=C[x,y]`, `J(P,Q)=kappa in C*`, target field
`K=Frac(R)`, source field `L=Frac(S)`, and `A=normalization_R(L)`.
Use the reviewed actual open `X=Spec(S) subset Y=Spec(A)`. Assume its
**entire** nonempty complement is one actual height-one prime `M=V(p)`.
Let `v=v_M`, `e=e(M/Gamma)`, `Gamma=pi(M)=V(h)` with irreducible `h in R`.
The residue degree is arbitrary. No chart parameter or Kummer degree is
identified with `e`. The polynomial source, every retained divisor, and
all actual endpoint/quotient-point conditions remain part of this carrier.

The reviewed nonprincipality and ramification results imply `e>=2` here:
if `[L:K]=1`, normality of `R` gives `A=R`, contradicting nonprincipality
of the nonempty boundary ideal; if `[L:K]>1`, the reviewed continuation
forces a ramified divisor, which must be this sole missing prime.

Put `delta_P=kappa^(-1)J(-,Q)` and `delta_Q=kappa^(-1)J(P,-)`.
They commute and preserve both `R` and `S`. For each integer `N>=1` set

```
J_N = sum_(i+j<=N) A * delta_P^i delta_Q^j(A)  subset S,
I_N = {a in A : a J_N subset A},
p^(m) = A intersect p^m A_p  (symbolic power),
F_m = {f in S : v(f)>=-m}.
```

Then, with double dual taken as a fractional rank-one `A`-module in `L`,

```
J_N is finite over A (and R),
J_N** = F_(Ne-1),
I_N = p^(Ne-1),                 I_N intersect R = h^N R,       (1)
union_(N>=1) J_N** = S.                                        (2)
```

The modules `J_N**` strictly increase, the ideals `I_N` strictly decrease,
and `intersection_N I_N=0`. Each `I_N` nevertheless has radical `p` and
`I_N S=S`: the source open is unchanged at every finite order.

A sharp witness can be chosen **integral and primitive**: there is
`theta in p` with `v(theta)=1` and `L=K(theta)`, and a constant linear
combination `D` of the two exact target lifts such that for every `N>=0`

```
v(D^N theta)=1-Ne.                                              (3)
```

Thus all these nonzero derivatives are actual polynomials in the original
source coordinates. Polynomiality does not make this derivative orbit
terminate. In particular no nonzero fixed `a in A` clears the orbit, and
no finite `R`-module containing `theta` is stable under this `D`.

## Proof

**Local operator and primitive witness.** The reviewed boundary-lattice
calculation permits an invertible constant target recombination `(U,V)`
with `V=z` a separating residue parameter. In the completed boundary DVR
`ell[[t]]`, choose the compatible coefficient field containing `C(V)` and
write `U=H(t,z)`. Then

```
v(H_t)=e-1,
D=delta_U=H_t^(-1) partial_t,
delta_V=partial_z-(H_z/H_t) partial_t.                            (4)
```

Here `H,H_z` are integral and the residue characteristic is zero. Both
operators are constant linear combinations of the original target lifts;
this changes neither literal `R` nor the mixed-jet modules `J_N`.

The ideal `p` is a finite `R`-module and spans `L` over `K`: localization
of a nonzero ideal of `A` at `R\{0}` is a nonzero ideal of the field `L`.
Choose finite `R`-generators `b_1,...,b_m` of `p`. Their minimum valuation
is one, since `pA_p=tA_p`. A generic complex linear combination has
valuation one: only the proper linear kernel of the nonzero initial-form
map must be avoided. It is also primitive: for every pair of distinct
`K`-embeddings of `L` in a normal closure, equality on that combination
excludes another proper complex linear subspace. There are finitely many
such pairs, and the generators span `L`. Avoid all these subspaces.

Write `theta=b_0 t+O(t^2)`, `H_t^(-1)=a_0 t^(1-e)+O(t^(2-e))`, with
`a_0,b_0 in ell*`. Direct induction in the Laurent series field gives

```
in_v(D^N theta)
 = b_0 a_0^N product_(j=0)^(N-1)(1-je) * t^(1-Ne).
```

No factor vanishes because `e>=2`; `partial_t` kills the coefficient
field. This proves (3) for all orders, not a finite prefix.

**Uniform lower bound for all jets.** For either operator in (4), an
integral Laurent series has derivative valuation at least `1-e`.
For a series of valuation `m<0`, its derivative has valuation at least
`m-e`: `partial_t` lowers order by at most one, `partial_z` by at most
zero, and the displayed coefficients have the stated orders. The same
bounds hold for constant combinations. Inductively, every word of length
`N>=1` applied to an element of `A` has valuation at least `1-Ne`.
The witness (3) makes this bound sharp in `J_N`, since `D^N` is a constant
linear combination of its mixed derivatives. Therefore

```
(J_N)_p = t^(1-Ne) A_p.
```

At every other height-one prime of `A`, the point belongs to `X`.
All derivatives are in `S`, and `1 in J_N`, so localization there is
exactly `A_q`. This is where the complete singleton-boundary hypothesis,
the full polynomial source, and exact nonzero Jacobian enter together.

**Finite modules and normality.** If `a_1,...,a_s` generate `A` over `R`,
Leibniz and `delta_P(R),delta_Q(R) subset R` show that the finitely many
`delta_P^i delta_Q^j(a_k)`, `i+j<=N`, generate `J_N` over `A`.
A finite fractional ideal over a normal domain has reflexive hull equal
to the intersection of its height-one localizations. Those just computed
give `J_N**=F_(Ne-1)`. No equality `J_N=J_N**` is asserted; possible
codimension-two defects have not been discarded from `J_N` itself.

For `a in A`, every product `a J_N` is already regular on `X`.
Normality therefore makes `a J_N subset A` equivalent to
`v(a)>=Ne-1`, proving `I_N=p^(Ne-1)`. For `r in R`,
`v(r)=e ord_Gamma(r)`. Since `ceil((Ne-1)/e)=N`, the target clearing
ideal is exactly `I_N intersect R=h^N R`.
Every source polynomial has finite valuation, giving (2). Localizing at
`p` proves strictness of both chains; finite valuation of a nonzero element
proves their zero intersection. Symbolic powers have radical `p`; also
`p^m subset p^(m)` and `pS=S`, so `p^(m)S=S`.
Finally, a finite `R`-module in `L` has a common lower `v`-bound because
`v(R)>=0`; (3) contradicts such a bound for any stable module containing
`theta`. For a proposed fixed multiplier `a`, the explicit failure occurs
as soon as `N>(v(a)+1)/e`.

**Field transport.** No part of this proof assumes `q=1`. In any finite
characteristic-zero extension `E/L`, extend the derivation uniquely and
let `w` be an extension valuation with `w|_L=b v`. The same source elements
satisfy `w(D^N theta)=b(1-Ne)`. In particular every Kummer chart/cover
preserves the obstruction. The ideal identities (1) remain statements in
literal `A,R`; they are not silently asserted for the normalization in
`E`, which can have extra boundary or retained ramification.

## The natural repair is compatible, not an integrality producer

Let `h` be the same target image equation. Since `v(h)=e`, the local bounds
above, together with source regularity and normality, give

```
h delta_P(A) subset p,          h delta_Q(A) subset p.
```

Thus replacing the operators by `h delta_P,h delta_Q` really does preserve
the finite `R`-module `A` and its boundary ideal. No global derivative
stability was assumed to get this conclusion. But these are different
operators: their coefficient determinant is multiplied by `h^2`, and they
need not commute. Stability under them supplies neither stability under the
original target frame nor an integral equation for `1/x` or a chart root.
The repaired finite object already exists and has no contradictory output.
This tests both the undamped termination proposal and its natural damping
repair; neither yields a source exclusion.

## Singleton scalar ledger and hostile controls

The original queue question is weaker than (1). A scalar singleton ledger
is compatible. For arbitrary `q>=1,e>=2`, take formal residue degree one,
rank `mu=e+1`, distinct target curves `Gamma=(h=0)` and
`Gamma_0=(h_0=0)`, one missing prime of index `e` over `Gamma`, and one
retained unramified degree-one prime there. Over `Gamma_0` take the retained
zero line and `e` other unramified degree-one primes. Other displayed
fibres have `mu` retained degree-one primes. Then

```
N(x)=c h_0/h^q,       delta_pi=c' h^(e-1),
delta_pi/N(x)=c'' h^(q+e-1)/h_0.
```

In a formal class group `Z m`, set `[M]=m`, `[H]=q m`, and give the
retained prime over `Gamma` class `-e m`; assign the other retained
components over `Gamma_0` total class `-q m`. Pullbacks of both target
curves and `div(x)=H-qM` then have zero class; positive boundary multiples
and `(e-1)[M]` do not. At finite order the actual valid clearing element
`h^N` has norm `h^(N mu)`, compatible with discriminant divisibility.
The target-infinity order of the displayed quotient is
`deg(h_0)-(q+e-1)deg(h)`, with no supplied bound forbidding it.
This is only a scalar divisor/rank compatibility witness. It constructs
neither an actual finite map nor the monic equations of boundary generators,
and does not assert that the special product `D_b` equals `h^N`.

The stronger theorem (1) is proved on the actual source, independently of
that formal witness. Its adversarial checks are:

- The reviewed first-derivative and generic-generator continuations are
  retained. They already defeat dropping the discriminant denominator.
  The new delta is the **exact complete mixed-jet filtration**, its literal
  target contraction, and its reflexive exhaustion, not another first-row
  pole or another norm-divisor rewrite.
- The reviewed retained-reciprocal module no-go starts with an element
  outside `S`. Here the witness is primitive in `A`, and every derivative
  is in the same polynomial `S`. Its denominator ideal is computed exactly.
- The local model `U=t^e,V=z,theta=t` realizes the sharp jet orders.
  In the reviewed rational exact-J coordinates `x=t^-1,y=t^(e+1)z`,
  `U=x^-e` fails polynomial source membership. It is a local control only.
- Mutating to `e=1` or to `theta=t^e` makes the model derivative tower
  terminate. The proof explicitly needs `e>=2` and valuation one.
- The source-open affine-plane control has no inclusion of its exact-J
  target ring in its displayed normalizer; it cannot test the present full
  hypotheses. Arbitrary-jet/nonconstant-J controls likewise are not sources.

`python3 check_jet_denominators.py` performs direct exact differentiation
in `C(t,z)` for `e=2,...,5`, jet orders `1,...,4`, and the displayed
monomials. All 1,976 assertions pass, including insufficient-denominator,
unramified, resonant-generator, and damped-operator mutations. The written
Laurent-series induction, not these finite tests, proves the universal result.

## First gap, surviving suffix, and next action

**First gap for W16:** nothing here makes the compatible unbounded
filtration impossible for `S=C[x,y]`. Finite polynomial expressions do not
make the target Hamiltonian derivations locally nilpotent or make `S` a
finite `R`-module. The construction gives no literal reciprocal integrality.

**Surviving conditional suffix:** the reviewed consumer remains unchanged:
if the actual chart root `u` is integral over its literal target image ring,
then `u^q=1/x` is integral over the normal source ring, a contradiction.
The present modules supply no such element or monic relation.

**Strongest discriminator:** any claimed uniform-denominator or finite
stable-module producer using the original target derivatives must confront
`I_N intersect R=(h^N)` and the explicit witness (3). A proposed fixed
source denominator of valuation `B` fails at every `N>(B+1)/e`.
Changing to the damped operators avoids that failure but loses the required
frame; an additional, explicit implication to literal integrality is then
needed. Do not spend another finite-prefix run testing denominator growth.

**Why the next action changes:** the scalar singleton specialization gives
no exclusion, and the full all-order denominator mechanism is now determined.
Retire stabilization under the original derivatives as a producer; retain
the filtration as an exact hostile oracle for a genuinely different producer.
For cross-profile transfer, the same jet-module construction is independent
of `q` and localizes prime by prime; ask the controller to test the analogous
mixed-boundary hull with coefficient `Ne_i-1` at each ramified actual prime
and zero at unramified primes, preserving target-image coincidences. This is
an integration suggestion, not promotion of another capsule.

Exact load-bearing input and artifact hashes, plus the result-only patch
digest relative to the frozen base, are recorded in `freeze.json`. No shared
state, script, test, registry, commit, push, or other worker output was changed.
