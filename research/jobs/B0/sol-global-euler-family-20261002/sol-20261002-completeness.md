# Analytic completeness has an exact algebraic consumer

2 October 2026. Worker evidence only; no graph promotion.
Consumer: B0_NEW_GLOBAL_INPUT. Original arbitrary polynomial Keller pair retained.
Author base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Parent initial worktree patch digest:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
No degree cutoff, RNS entrance, generic profile, or separate-source combination.

Frozen read inputs (SHA-256):

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `research/jobs/B0/rns-polynomial-extension/coefficient-coupling/weighted-euler-globalization-20261002/result.md`:
  `3c4535b370b39bb371d4a110cdd995cf90ec137369e1a572e5d140eac16f3928`.
- `research/coord-20260926/proof-paths/b0-path.md`:
  `ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae`.

## Claim and scope

Let `F=(P,Q): C^2 -> C^2`, with `P,Q in S=C[x,y]` and
`J(P,Q)=kappa != 0`. Put `K=C(P,Q)`, `L=C(x,y)`, and `mu=[L:K]`.
Choose a target centre in a finite-etale open of degree `mu`, translate it
to zero, and retain this same pair throughout. For any positive integers
`r,s`, let `E` be the polynomial lift of `rP d/dP+sQ d/dQ`.

**Conditional theorem.** If the complex-time analytic flow of `E` is defined
for every `t in C` and every point of `C^2`, then `E` is locally finite on
`S`. Consequently the original pair has a polynomial inverse by the
reviewed weighted-Euler consumer. Conversely a polynomial inverse makes
this flow complete. Thus, on the actual Keller source, analytic
completeness is already an inverse-strength premise; algebraicity is not a
second missing premise after completeness.

The proof below supplies a uniform Laurent bound. Merely proving that each
individual orbit is Laurent polynomial would not by itself justify local
finiteness on the source ring.

## Proof: complete flow gives a uniform algebraic action

Write `phi_t` for the complete holomorphic flow. Its uniqueness gives
`phi_(t+u)=phi_t phi_u`; hence every `phi_t` is a holomorphic automorphism.
The eigenoutput identities give

    F(phi_t(z))=(exp(rt) P(z), exp(st) Q(z)).

In particular `Psi=phi_(2*pi*i)` fixes `F`. On every fibre over a
finite-etale open it permutes the `mu` retained points. With `m=mu!`,
`Psi^m` fixes every point of that open source set. The holomorphic identity
principle makes `Psi^m=id` on the whole connected source plane. Therefore

    psi_lambda(z)=phi_(m log(lambda))(z), lambda in C*,

is a well-defined holomorphic `C*` action, satisfying

    F(psi_lambda(z))=(lambda^(mr) P(z), lambda^(ms) Q(z)).

The field extension `L/K` is finite. For each `f=x,y`, choose a nonzero
polynomial eliminant

    H_f(U,P,Q)=sum_(i=0)^n h_i(P,Q) U^i,
    H_f(f,P,Q)=0,

obtained from its minimal polynomial by clearing denominators. Both
`h_0` and `h_n` are nonzero. This choice is legitimate because `f` is a
nonzero element of `L`, so its minimal polynomial has nonzero constant term.
Set

    D_f=max { mr*a+ms*b : P^a Q^b occurs in some h_i }.

For initial points in a dense Zariski-open set, neither of the specialized
polynomials

    h_0(p lambda^(mr),q lambda^(ms)),
    h_n(p lambda^(mr),q lambda^(ms))

is identically zero in `lambda`. Such an open exists: every coefficient of
a fixed lambda power is a polynomial in `p,q`, and a nonzero `h_i` cannot
have every such coefficient identically zero. Dominance of `F` transfers
this open to the source. Every nonzero specialized coefficient is a
polynomial in `lambda` of degree at most `D_f`.

For an initial point in this open, the holomorphic coordinate
`u(lambda)=f(psi_lambda(z))` is algebraic over `C(lambda)` and solves the
displayed specialized polynomial. It is meromorphic at `0,infinity`:
algebraic Puiseux expansions have no essential singularity, and its
single-valuedness on the punctured disc makes every exponent integral.
At zero each nonzero coefficient has valuation between `0` and `D_f`.
If the root valuation `v` were greater than `D_f`, the term with least
`U` exponent would be uniquely minimal; if `v < -D_f`, the term with
greatest exponent would be uniquely minimal. Both contradict a polynomial
relation. At infinity the coefficient valuations lie in `[-D_f,0]`,
and the same argument applies. Hence the Laurent expansion of `u` is
supported in `[-D_f,D_f]`.

Since `d/dt` acts on `lambda^k` as `k/m`, it follows on the dense source
open that

    A_f(E)f=0, A_f(T)=product_(k=-D_f)^(D_f) (T-k/m).

The left side is a polynomial in `x,y`, so this is an identity on the
whole source plane. Therefore the spans of all iterates of `x` and of `y`
are finite dimensional. Their sum with the constants is a finite
dimensional `E`-stable subspace `V` containing the ring generators.
By Leibniz, the span of products of at most `d` elements of `V` is finite
dimensional and `E`-stable. Every polynomial belongs to one such space.
This proves local finiteness on `S`.

The existing source-local positive-weight argument now proves the inverse:
at any retained zero the completion is `C[[P,Q]]`, and every generalized
eigenvector is an actual eigenvector of nonnegative weight. Positive
eigenvectors vanish at every zero; constants have the same value there.
The locally finite decomposition of `x,y` thus makes all retained zeros
equal. The selected target-zero fibre has `mu` retained points, so `mu=1`,
and the reviewed `mu=1` terminal theorem gives the original four inverse
identities. No surrogate field or open-source inverse is substituted.

For the converse, when `F` has polynomial inverse, the formula
`phi_t=F^-1(exp(rt)P,exp(st)Q)` is an everywhere-defined complete flow.

## Exact finite-parameter obstruction

Fix an initial point with output `(p,q)!=(0,0)` and consider the actual
base-change curve

    C_(p,q)={ (z,lambda) in C^2 x C*:
               P(z)=p lambda^r, Q(z)=q lambda^s }.

The map `lambda:C_(p,q)->C*` is quasi-finite and etale: the original
Jacobian is invertible, so the two equations uniquely determine the
source infinitesimal motion for each lambda direction. Keep every
component, including the one containing the chosen point at `lambda=1`.
Complete each component by normalization in its function field over
`C[lambda,lambda^-1]`; this is a finite curve over `C*`. The original
smooth component is an open subset of that finite normalization, by the
quasi-finite normalization factorization. A finite missing mark is thus
an actual omitted point with `lambda=lambda_0 != 0`.

At such a mark choose a normalization parameter `u` and write

    lambda-lambda_0=c u^e+O(u^(e+1)), c!=0, e>=1.

The time-parametrized lifted field, characterized by `E(lambda)=lambda`,
has local expression

    E=[lambda_0/(e c) u^(1-e)+O(u^(2-e))] d/du.

If `e>1`, it has a pole, and a lifted trajectory reaches the mark at a
finite complex time while branching there. If `e=1`, it is regular and
nonzero at the omitted point, but the source trajectory still escapes at
that finite time. Thus regularity of the saturated foliation, and even
absence of finite ramification, is insufficient for analytic completeness.

There are two potential failures: a branch point in the finite completion,
or an unramified point omitted from the actual source. Etaleness excludes
the former only at retained points. Empty finite missing support, with
every actual component retained, would make the curve map finite etale
over `C*`. Its covering-lifting property then supplies the trajectory for
all complex time because `lambda=exp(t)` never vanishes. Requiring this
for every actual initial point is an exact geometric completeness bridge.

## Gain, falsifier, first gap, unresolved suffix

Gain: the actual full-J pair plus analytic completeness supplies a uniform
Laurent bound and hence an algebraic source action. There is no additional
algebraicity assumption and no individual-orbit/uniform-ring confusion.

Named falsifier: formal algebraic flow may branch or escape at finite
parameters. The local expression above includes both ramified and
unramified escape. The known Laurent control fails full source polynomiality
and has positive finite missing support; it does not refute this conditional
theorem. The entire-flow positive-node control lacks the actual eigenpair
and orbit algebraicity; it also does not refute it.

First gap: no argument here derives emptiness of the complete finite
missing support from separate polynomiality of the original `P,Q` and
`J(P,Q)=kappa`. The formal affine lift at the identity has no analytic
continuation theorem across those missing marks. Changing centres or taking
source-produced linear combinations has not supplied such a theorem.

Unresolved suffix: actual-source exclusion of every finite-time escape
for one positive weighted lift -> analytic completeness -> uniform Laurent
bound/local finiteness -> reviewed `mu=1` terminal inverse. Only the middle
conditional bridge is proved here; the producer and JC2 remain open.
