# Independent Luna Max review

Frozen input: base commit `db4744d35a2e2987325f633e423914ca200da924`.
The uncommitted packet was frozen by the SHA-256 manifest
`3ff7d770e30733fc80e894bfeedbee44423edfce5cb0543232bf07c37685764d`,
formed from the sorted `sha256sum` lines for `proof.md`, `check.py`, and
`check.log`:

```text
proof.md  8e16be45c1195f6319ce03d1ac304167fcafd17815ea43e9bd976ec7d26bbc66
check.py  fd110bf9d9d55e78438ac4a471475d44ef5974bc4ad13a28205ebc75b6be2635
check.log e217c492e569be29d71bca345bf8877096a5c2678411e3ff391917fdecaa55e9
```

## Verdict

`PASS` for the stated finite-map no-go. The proposed positive implication is
false at exactly the scope claimed; the stronger actual-Keller implication is
left open. `python3 check.py` reproduces the recorded PASS, and an independent
exact calculation gives the same generic prime decomposition.

## Reviewed scope

I checked the target convention `T=P(1,d,e)`, the finite degree, the
`p != 0` chart at the generic point of `L_infty=(z=0)`, the valuation
calculation for `F=(x,y^2+x^2y)`, the meridian order, and what follows from
connectedness or irreducibility of a boundary. I did not treat this non-Keller
fold as an actual Jacobian-conjecture counterexample.

## First bad bridge

The no-go proof has no unsupported bridge. The first bridge in the positive
route that it tests, and correctly refutes, is

```text
finite polynomial map + weighted target
    => one irreducible prime over generic L_infty.
```

The separate assertion that the meridian order supplies the same information
is also false: `k` records the least common multiple of ramification indices,
not the number of primes or their residue degrees.

## Evidence

For this map `d=1,e=3`, so `T=P(1,1,3)`. On the affine chart `z=1`,
`P=x` and `Q=y^2+x^2y`. The monic relation

```text
Y^2+P^2Y-Q=0
```

makes the map finite. Its discriminant `P^4+4Q` is not a square in
`C(P,Q)` (it has odd valuation along the prime `P^4+4Q`), hence

```text
mu = [C(x,y):C(P,Q)] = 2.
```

The Jacobian is `2y+x^2`, and translating `y` by `-x^2/2` gives the usual
simple fold `Q=u^2-x^4/4`.

On the `p != 0` chart at generic infinity, use

```text
s=z/p=1/x,       u=q/p^3=Q/P^3,       r=y/x.
```

Here `K=C(u)` is the function field of the generic point of `L_infty`, and

```text
u=r+s*r^2,       s*r^2+r-u=0.
```

The integral variable `v=sr=y/x^2` satisfies the monic equation

```text
v^2+v-u*s=0.
```

Modulo `s` this is `v(v+1)`. The two factors are coprime and their
derivatives at `v=0,-1` are `1,-1`, respectively. Hensel lifting (or the two
localizations of the integral closure) therefore gives exactly two height-one
primes `D_1,D_2` above the generic `L_infty`, both with

```text
e_1=e_2=1,       f_1=f_2=1.
```

Their generic valuations are

```text
             ord(x)  ord(y)  ord(Q)
D_1            -1      -1      -3
D_2            -1      -2      -3
```

For `D_1`, `v=us+O(s^2)`; for `D_2`, `v=-1-us+O(s^2)`. Thus the branches
are distinct and unramified, and the meridian permutation is the identity.
Consequently `k=lcm(e_1,e_2)=1`, while

```text
pi^*L_infty = D_1+D_2,
```

not `kD_infty` for an irreducible `D_infty`. The valid projection-formula
identity is

```text
(D_1+D_2)^2 = mu * L_infty^2 = 2/3,
```

because `L_infty^2=1/(de)=1/3`. It is a relation involving both individual
self-intersections and their cross-intersection; it does not determine one
component's self-intersection or a cap framing.

This is a generic calculation. The `p=0` point `[0:0:1]` is the special
weighted point and is outside this chart. The affine branch equation is
`P^4+4Q=0`, whose weighted closure meets `L_infty` only at that point;
equivalently, on the `p != 0` chart its equation is `1+4us=0`, with
restriction `1` at `s=0`. Hence no finite value of `u` changes the generic
two-prime conclusion. Behavior at the special vertex must be analyzed in a
different chart and cannot repair the generic decomposition.

## Exact limit of the irreducible-boundary implication

There are three different statements that must not be conflated.

1. If the **pullback support** over the generic `L_infty` is itself
   irreducible, then there is one generic prime. This is tautologically valid,
   but it is an additional source-normalization hypothesis.
2. Irreducibility of the target `L_infty`, or connectedness of the resolved
   total infinity support, does not imply irreducibility of its pullback. The
   fold above has two generic primes (and its components may still meet over a
   special point after completion).
3. Even one generic prime does not imply `k=1`: with one prime, `k=e_1`, so
   generic unramifiedness must be proved separately. Conversely, this example
   shows `k=1` can coexist with two primes.

Thus an Opus argument using only an irreducible target boundary or connected
resolved support cannot establish the proposed formula. An actual Keller
argument would need, independently, (i) one prime over the generic target
valuation and (ii) `e_1=1`, followed by source-labelled resolution data for
the cap slopes. This packet proves neither premise for actual Keller maps and
does not claim that the finite fold supplies one.

## Replacement argument

There is no repair under the stated finite-map hypotheses. A valid positive
replacement must add a source-normalization theorem giving one prime over the
generic target valuation, a separate generic-unramifiedness theorem giving
`e_1=1`, and then compute the individual cap slopes on a source-labelled SNC
resolution. These are added hypotheses, not consequences of the weighted
intersection identity.

## Conditional suffix and non-claims

The full pullback identity

```text
(sum_i e_i D_i)^2 = mu/(de)
```

survives for a finite normalization. The single-component identity and any
framing conclusion survive only after the two extra source hypotheses above
and an explicit calculation of singular/plumbing contributions. The
automorphism and named-fold calibrations are consistent but are not needed for
the counterexample.

UNNECESSARY DEPENDENCIES: the automorphism and named-fold calibrations are
useful consistency controls but are not needed for the decisive fold.

`check.py` is correctly described as a chart/substitution sanity check. It does
not independently establish field irreducibility, the degree-two extension,
the weighted intersection formula, or the special vertex analysis; those are
the proof's algebraic/geometric arguments and were checked here separately.
Its first automorphism assertion is tautological, which does not affect the
decisive fold checks.

NON-CLAIMS: this review does not refute a theorem restricted to actual Keller
normalizations with a separately proved one-prime, generically unramified
boundary. It does not decide JC2 or the behavior over the weighted vertex.

REOPENING CONDITION: supply a source-faithful proof of one generic prime and
generic `e=1` for the intended Keller carrier, freeze that proof with its
scope, and then recompute the individual boundary/cap slopes rather than
reading them from the total intersection number.
