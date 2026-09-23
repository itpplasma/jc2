# Unbounded-degree quadratic retained deformations

23 September 2026. AUTHOR-PROOF, pending independent review. Frozen base
commit: `1f64c43f8352e72f4199aaac9e63316432cd1967`.

## Exact implication and checkpoint

On the smooth complex surface `S: z²-1=4x²w`, take

    F=x p(z)+h(z)+w²q(z),

where `p` is a nonzero squarefree polynomial with `p(1)p(-1) != 0`,
`q` is nonzero, and `h` has degree `d>=2`. Write `l=deg p` and
`n=deg q`. Assume every root of `q` away from `1,-1` has multiplicity at
most four, while its roots at `1,-1` have multiplicity at most two, and

    5d > n+4+4l.                                      (1)

Then `F` has an actual critical point with `x!=0`. Thus it cannot be a
member of a regular pair with nonzero constant bracket on `S`.

This removes both degree ceilings in the reviewed quadratic-deformation
theorem: its `l<=4, n<=2, d>=5` hypotheses imply (1) and the root
guards. The carrier is the literal surface, without normalizing an
arbitrary Keller output into this form. The consumer is the regular
bracket-one search. The first meaningful checkpoint is the total number
of zeros that can escape the finite `x!=0` chart, not a finite parameter
scan. General high-multiplicity `q`, nonsquarefree `p`, and arbitrary
mixed outputs remain open.

## Polar curve and possible vertical components

On `x!=0`, use `(x,z)` as coordinates and put

    t(z)=(z²-1)²q(z)/16,
    F=x p+h+t/x⁴,
    F_x=p-4t/x⁵,
    G=F_z=x p'+h'+t'/x⁴.

If `p` and `t` share a simple root `r` of `t`, the whole line `z=r`
is polar. Here `p'(r)t'(r)!=0`, and `G=0` on that line becomes

    p'(r)x⁵+h'(r)x⁴+t'(r)=0.

Its leading and constant coefficients are nonzero, so it has a nonzero
complex root. This already gives the theorem. Henceforth suppose no
shared root of `p,t` is simple in `t`. Since `p(1)p(-1)!=0`, every shared
root is a root of `q` away from `1,-1`, with multiplicity `k=2,3,4` in
`t`.

Let `C` be the smooth projective curve with function field

    C(z)[x]/(x⁵-4t/p).

This is a degree-five field: at `z=1`, the order of `4t/p` is
`2+ord_1(q)`, one of `2,3,4`. It is not a fifth power, so the Kummer
binomial is irreducible. Away from zeros of `pt` and infinity, `C` is
exactly the horizontal polar locus in the actual `x!=0` chart. We count
zeros of the nonzero rational function `G` on `C`.

## Finite places omitted by the chart

At an unshared zero of `t` of multiplicity `k`, the root guards give
`1<=k<=4`. If `e` is the local order of `z-r`, then
`ord(x)=ke/5>0`; the order of `t'/x⁴` is `(k/5-1)e<0`, while the other
terms of `G` are regular. Thus `G` has a pole.

At an unshared zero of `p`, squarefreeness gives `ord(x)=-e/5`.
The term `xp'` has a pole, and the other terms are regular. Thus `G`
again has a pole.

At a shared root `r`, write `s=z-r`, `p=a s+O(s²)`, and
`t=b s^k+O(s^(k+1))`, with `a b!=0` and `k=2,3,4`. Since
`gcd(5,k-1)=1`, there is one place of `C` above `r`, with
`ord(s)=5`, `ord(x)=k-1`. From the polar relation,

    t'/x⁴ = x p t'/(4t),
    G = h'(r)+(1+k/4)a x+ terms of order greater than k-1.

Indeed the next term of `h'` has order at least five, and all other
corrections have order greater than `k-1`. Thus this omitted place
contributes either no zero or exactly `k-1` zeros counted with order.
The total escaped finite zero order is at most

    E = sum_(shared roots r) (ord_r(q)-1) <= n.       (2)

Every other finite place has `x` finite and nonzero, and gives an actual
point of `S` with `w=(z²-1)/(4x²)`.

## Infinity supplies more zeros than can escape

Put `T=deg t=n+4`. At any place above `z=infinity`, write
`e=-ord(z)>0`. Both `xp'` (when nonzero) and `t'/x⁴` have pole order at
most

    ((T+4l)/5-1)e.

By (1), the order `(d-1)e` of the pole of `h'` is strictly greater.
Hence `G` has a pole of order `(d-1)e` there, with no cancellation.
The degree-five projection `C -> P¹_z` gives `sum e=5` above infinity,
so these poles alone have total order `5(d-1)`. In particular `G` is
nonzero and has no zero at infinity.

The zero and pole divisors of a nonzero rational function on `C` have
equal degree. If `l>=1`, (1) implies
`5(d-1)>n+4l-1>=n+3>=E`; if `l=0`, there are no shared roots and
`E=0<5(d-1)` because `d>=2`. Therefore at least one zero of `G`
lies at an actual finite `x!=0` polar point. There `F_x=F_z=0`, proving
the claim.

The proof is specific to the two-dimensional `x!=0` chart and its
degree-five polar cover. The original `q=0` hostile output is
critical-free, so nonzero `q` is essential. No finite search proves the
unbounded statement, and no arbitrary-source adapter is asserted.

An independent ambient-gradient calibration beyond both previous degree
ceilings is `p=z⁵+2`, `q=z³+2`, `h=z⁸`. Here the leading `z` coefficient
of the cleared `x⁴F` vanishes at `x=0`, so the reviewed variable-leading
theorem's nonvanishing entrance does not apply. At `z=0`, `x⁵=1/4`, and
`w=-1/(4x²)`, the surface equation holds. The three ambient minors of
`dF` and `d(z²-1-4x²w)` are respectively
`-2(4x⁵-1)/x³, 0, 0`; hence this is an actual critical point. This
checks a new-scope behavior and does not replace the unbounded proof.
