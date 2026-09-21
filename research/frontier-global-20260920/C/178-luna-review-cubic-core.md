# Independent audit: marked cuspidal-cubic B3 core adapter v2

VERDICT: PASS, scoped to the v2 adapter and its explicit C/31--67 source
interface. The three v1 gaps are repaired. Union geometry and downstream
source/Euler consumers remain conditional imports.

## REVIEWED SCOPE

Frozen candidate:
`/tmp/sol-b3-cubic-core-adapter-v2.md`

SHA-256:
`e4970875330b13add2ad34c28318afa577cee6a70a0f635a73c0d39387b78957`.

I checked the actual one-branch C31/C67 cusp formula, the literal B3 marking,
the Tietze quotient and centralizer, the rotating-root peripheral longitude,
retained-set continuation, and the finite separated witness core. I did not
review arbitrary-union geometry or C/166--167 beyond its stated interface.

## FIRST BAD BRIDGE

None in the repaired scope. The v2 text now states the exact source-label
assumptions and does not treat the two cusp slice tests as two analytic
branches.

## LITERAL ROOT MARKING AND CUSP COMPATIBILITY

For `z^3+xz+y`, the discriminant complement is the centered unordered
configuration space, so the literal root map gives `pi_1=B_3`. At
`x=-3 epsilon^2`, the two positive vertical lollipops at
`y=+/-2 epsilon^3` factor as the displayed double-root cubics and give the
actual adjacent positive half twists `a,b`, with `aba=bab`. The normalization
`t|->(-3t^2,2t^3)` is one analytic branch.

Let `G_q=<a,b>`, `S_q` be the retained set of that one branch, and `R_1,R_2`
the two actual slice tests. The imported C31/C67 interface supplies

    Fix(rho(G_q)) intersect S_q
      = Fix(rho(G_q)) intersect R_1
      = Fix(rho(G_q)) intersect R_2.

Since `R_1` is fixed by `a` and `R_2` by `b`, their intersection lies in
`Fix(rho(G_q))`; hence its membership agrees with `S_q` there. C31's
one-analytic-branch formula therefore gives exactly

    #f^(-1)(q)=|R_1 intersect R_2|.

This closes the prior cusp-compatibility gap without a false two-branch use
of C126.

## ACTUAL PERIPHERAL IMAGE

On the smooth cusp branch, the polynomial factors as
`(z-t)^2(z+2t)`. A positive normal meridian splits the double root and maps
to `a`. The explicit pushed-off section with roots
`t(1+delta), t(1-delta), -2t` is disjoint for small fixed positive `delta`.
As `t` makes one positive turn, all three roots rotate once, so its literal
root braid is `Delta^2=(ab)^3`. Framing changes only multiply the longitude
by a meridian power. Thus the actual peripheral root image is
`<a,Delta^2>`, not merely an abstract subgroup.

The normal bundle over `D* ~= C*` retracts to a torus, so meridian and this
longitude generate its fundamental group. The orientation of the complex
normal circle supplies the positive meridian convention.

## Tietze QUOTIENT AND CENTRALIZER

With `u=aba` and `v=ab`, the displayed substitutions

    a=v^(-1)u,       b=u^(-1)v^2

are inverse Tietze substitutions, and `aba=bab` becomes `u^2=v^3`. Hence

    B3=<u,v | u^2=v^3>,    z=u^2=v^3=Delta^2,

with `z` central. Quotienting by `<z>` gives `C2*C3=PSL2(Z)`, so the kernel
is exactly `<z>`. The matrix calculation correctly shows that the centralizer
of the parabolic image of `a` in `PSL2(Z)` is `<a>`. Lifting gives

    C_(B3)(a)=<a,Delta^2>,

which matches the actual peripheral image.

## RETAINED INVARIANCE AND CONJUGATOR INDEPENDENCE

Retained degree-one sections form a finite local system over the connected
punctured cusp branch. Its longitude continuation permutes `R_1`, while the
positive normal meridian fixes retained sections pointwise by extension across
the smooth divisor. Therefore the full actual peripheral image preserves
`R_1`. If two actual root paths carry `a` to the same positive half twist,
their difference lies in `C_(B3)(a)` and is represented by an actual
peripheral loop; it preserves `R_1`. Thus

    R_(gag^(-1))=rho(g)R_1

is independent of the chosen actual conjugator. This is the required source
label invariant, not an inference from target centralizer equality alone.

## SEPARATED COMPACT CORE

The two lollipops, braid-relator disc, cusp connectors, meridian, and
longitude fit in one compact polydisc. If the other components miss it, they
define `j:B3 -> pi_1(C^2 minus D_total)`. Filling the other components and
applying the literal cubic root isomorphism composes with `j` to the identity,
so `j` is injective and retains the cusp/peripheral marking. The cubic
discriminant is monic in `y` after a scalar normalization; products with the
other component equations remain monic. Therefore common-fibre lollipops and
the punctured-line surjectivity argument include this core under the supplied
separation/common-base hypotheses.

## CONDITIONAL SUFFIX / NON-CLAIMS

The repaired adapter supplies a genuine marked B3 core and the one-branch
intrinsic contribution `E_i=|R_1 intersect R_2|` whenever the C31/C67 actual
source assumptions hold. It does not prove arbitrary affine normalization,
mixed-shape transport, union geometry, a Keller exclusion, or unrestricted
JC2. Reopen if the cusp slice tests lose their C31/C67 compatibility, the
rotating-root longitude is not an actual normal-framed loop, the peripheral
image is only abstract, or the separated witness disc is not disjoint from
the other components.

