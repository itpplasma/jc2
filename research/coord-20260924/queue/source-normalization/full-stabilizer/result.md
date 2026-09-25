# Nonlinear elementary shear words in the marked stabilizer

24 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Scoped source-chart theorem; no authoritative node status is changed.

## Exact claim

Use the literal chart

```text
t=xy,  B=x^3*y^2,  x=B/t^2,  y=t^3/B,
```

at the generic point of `D0={t=0}`. Write `v=ord_D0`, so `B` is a unit,
`v(x)=-2`, and `v(y)=3`. The ordered D0 mark requires
`v(XY)=v(t)=1` for the transformed coordinates `(X,Y)`.

For a nonzero polynomial `f` of degree at least two, define

```text
U_f(x,y)=(x+f(y),y),       L_f(x,y)=(x,y+f(x)).
```

Take any finite word applied from right to left whose successive factors
alternate between `U_f` and `L_g`; assume every factor polynomial has degree
at least two. If the word contains at least one lower factor `L_g`, then

```text
v(XY)<0.
```

Consequently no such word lies in the stabilizer of the displayed ordered
D0 mark, hence none lies in the stabilizer of the full finite marked jet.
This is an all-length, all-degree statement for this exact alternating
nonlinear elementary-shear class. It does not classify arbitrary
Jung–van der Kulk words.

## Proof

When `v(z)<0` and `deg f=d>=2`, the leading term of `f(z)` has strictly
smaller valuation than every lower-degree term, so `v(f(z))=d*v(z)`.
By alternation, before the first lower factor there is either no factor or
one upper factor. It leaves `v(y)=3` and
`v(x)=-2`, since every monomial of `f(y)` has nonnegative valuation and
cannot cancel the pole of `x`.

Let the first lower factor have degree `m>=2`. It gives
`v(y+g(x))=-2m`; hence after this factor both coordinates have negative
valuation. Write `a=-v(x)>0` and `b=-v(y)>0`. Immediately after this first
lower factor, `(a,b)=(2,2m)`, so `b>a`. Each subsequent upper factor of
degree `d>=2` changes

```text
(a,b) -> (d*b,b),
```

because `d*b>a`; each subsequent lower factor of degree `e>=2` changes

```text
(a,b) -> (a,e*a),
```

because after an upper factor `a>=2*b`. Thus the displayed dominant terms
are always strictly separated in valuation: there is no coefficient choice
or leading-term cancellation that can alter these recurrences. At the end
both valuations remain negative, and
`v(XY)=v(X)+v(Y)=-(a+b)<0`, contradicting the required value `1`.
An upper prefix and all nonzero lower coefficients were included; no Keller
source hypothesis was used.

Within this word class, a mark-preserving word can therefore have no lower
factor. By alternation, the remaining all-upper case is a single upper
shear. The reviewed marked-shear theorem supplies a
sufficient high-tail subgroup preserving the specified finite jets; this
result does not reclassify that upper subgroup or assert that it is the full
stabilizer.

## Whole-pair complexity check on the surviving legal moves

Let `F=(P,Q)` be an actual split Keller source satisfying the S17 hypotheses,
and require the displayed finite jets and S17's transported target-normalizer
marks. For sufficiently large `N`, the reviewed shear
`sigma_N=(x+y^N,y)` and its inverse preserve those data. Put
`F_N=F composed with sigma_N`; then `J(F_N)=J(F)`.

For either output `T`, write
`T=sum_(i=0)^d x^i p_i(y)`, with `p_d!=0`, `d>0`, and
`r=deg_y p_d`. The S17 pole hypothesis gives `d>0` for both outputs. If
`N>deg_y T` and `N>1`, in the expansion of `T(x+y^N,y)` the unique term of
largest total degree comes from the pure-y term of `x^d p_d(y)`; its degree
is `N*d+r`. Every term with `x` remaining has smaller total degree, and
every term from `i<d` has degree at most `N(d-1)+deg_y T < N*d+r`.
Therefore, for all sufficiently large `N`,

```text
d_P=deg_x(P), d_Q=deg_x(Q),
r_P=deg_y(the coefficient of x^d_P in P),
r_Q=deg_y(the coefficient of x^d_Q in Q),
D(F_N)=N*(d_P+d_Q)+r_P+r_Q.
```

Here the named coefficients are the leading x-coefficient polynomials of
`P` and `Q`. Since `d_P,d_Q>0`, this tends to infinity. Starting at `F_N`,
the legal inverse shear `sigma_-N` strictly decreases the integer complexity
`D(F_N)=deg_tot(P_N)+deg_tot(Q_N)` to `D(F)=deg_tot(P)+deg_tot(Q)`. Thus a
strictly decreasing legal step for the entire pair exists on these
shear-inflated representatives, conditional on existence of the actual
source.

This is not a descent theorem from every representative: the reverse move
is also legal and increases `D`, and no rule selects a decreasing move for
an arbitrary source. The S17 transport covers its specified chart/prime and
target-side data; signs of the unrelated primes' new `xy` valuations can
change, so no preservation of extra global `xy`-sign labels is claimed.

## Scope and frontier record

- **Source scope:** the all-word theorem is about the literal D0 valuation
  and pure alternating nonlinear additive shears; it constructs no Keller
  source. The degree calculation is conditional on S17's actual split-source
  hypotheses.
- **Closest controls:** the Luna Max pass on
  `marked-shear-normal-form/proof.md`; reviewed S17 source-shear transport;
  reviewed S18 affine stabilizer; and G05/G05b/G05c's scoped nonlinear word
  calculations. This theorem subsumes those displayed nonlinear shear-word
  shapes at D0 but does not enlarge their claims about affine composites.
- **Consumer:** any proposed source-coordinate reduction for a global
  whole-pair support or polar bound. It rules out pure nonlinear alternating
  shear words with lower factors as legal moves, but supplies no reduced
  representative or numerical bound.
- **First missing bridge:** arbitrary non-upper affine factors from
  `A\C` interspersed with triangular factors, plus triangular factors with
  affine/linear components. Cancellation in those words is not covered by
  the strict valuation recurrence above. The all-word `Aut(C^2)` stabilizer
  and a global normalization remain open.
- **Cheap falsifier of a stronger extension:** seek an exact reduced
  Jung word `beta_2 o alpha o beta_1`, with `beta_i` triangular and
  `alpha` affine outside the triangular subgroup, that preserves even the
  D0 valuation (then test E/M residues). Any such word refutes the proposed
  extension “every word containing a lower direction fails D0.”
- **Sharpness:** before L2; after L2. Information removed: every finite
  alternating word made solely of degree-at-least-two upper/lower additive
  shears. The remaining failure geometry is affine/linear-factor
  interaction, not a bounded residual.
- **Wall:** unknown for the unrestricted stabilizer and for any minimum
  whole-pair complexity bound. No actual split source or implication in
  either direction has been established.
- **Next test:** resolve the shortest affine-containing reduced Jung shape
  by an exact D0 valuation argument or a verified counterword, then audit
  all four marked charts for any survivor. Obtain a fresh independent Luna
  review before consuming this theorem downstream.

## Nonclaims and evidence

No full marked-stabilizer classification; no arbitrary Jung-word theorem;
no termination or canonical representative for a whole-pair normalization;
no numerical width/minimum bound; no source existence; no JC2 result. The
all-word step above is a direct valuation proof, not a bounded computation or
CAS claim. The whole-pair degree step is a conditional exact polynomial
expansion over the S17 source orbit.

The exact base and input hashes are in `freeze.json`. Its candidate patch
digest pins these uncommitted bytes.
