# CHART-gcd2: constant-leading charts with gcd(d,N) >= 2, neither degree dividing

Worker: Fable/Claude (Opus 5), 22 September 2026. Live main at start:
`712cac157cef9397eb4439c141eb3b1bd7db293c`. No git operations by this worker.

## EXACT TARGET

**Statement (T).** Let `d, N >= 1` with `g := gcd(d,N) >= 2`, `d ∤ N`, `N ∤ d`
(smallest `(4,6)`, then `(6,4)`, `(4,10)`, `(6,8)`, `(6,9)`, `(6,10)`, `(8,12)`).
Let `A, B in C[u][Z]` have `Z`-degrees `d, N` with `lc_Z(A) in C^*` (then
`lc_Z(B) in C^*` by Fact 0 of the cubic packet) and
`J(A,B) := A_Z B_u - A_u B_Z in C[u] \ {0}`. Then `u` is integral over `C[A,B]`.

Quantifiers: all such pairs, no bound on `deg_u`, no genericity, `J` an
arbitrary nonzero element of `C[u]` (the chart application only needs the
monomials `J = -q u^(e-1)`; a stronger hypothesis is allowed to enter if the
general statement fails, item (3) of the assignment). Frame: the polynomial
ring `C[Z,u]` itself; the only transports used are the chart automorphism
`Z -> Z - a_(d-1)/(d a_d)` (depression, Jacobian one, fixes `u`) and target
automorphisms `B -> B - lambda A^m`, `B -> B + c`, which preserve `C[A,B]`,
`J` and integrality.

Equivalent forms used below (proved in `02-result.md` §1): (i) the map
`(Z,u) -> (A,B)` is finite; (ii) `Res_Z(A - X, B - Y) in C[X,Y][u]` has a
constant nonzero leading `u`-coefficient.  A sufficient branch criterion used
in Lemma D is stronger: for every `X_0 in C` and every Puiseux root `Z_i(u)`
of `A - X_0` at `u = infinity`, one has
`deg J - deg_u A_Z(Z_i(u),u) > -1`, and
`deg_u Disc_Z(A-X_0)` is independent of `X_0`.

Consumer: Theorem RL (`research/route-A-20260921/CI-37e70a97-astra/01-…`,
reviewed at scope: `u` integral over `C[A,B] ⊂ theta(C[x,y])` contradicts
normality), applied to the chart `theta_j` of each missing prime `M_j` with
smooth `X ∪ M_j` (R1-embedding Part A, Corollary 2 forward direction at the
review's scope, see `02-result.md` §0). PLAN item P1-AT ("nondividing gcd>1
residual").

Statement that becomes unnecessary if (T) holds: the constant-leading
`gcd >= 2` nondividing branch of packet 03 §5's residual; the constant-leading
branch of the chart residual would then be closed for **all** bidegrees
(coprime by Theorem 2, dividing by the descent, gcd>=2 nondividing by (T)).

## FIRST UNSUPPORTED BRIDGE

With adapted weights (`wt Z = W`, `wt u = m`, `W/m = w = max_i deg a_i/(d-i)`),
Lemma A gives `J(A_0,B_0) = 0`, `B_0^(d/g) = c A_0^(N/g)`, so
`A_0 = H^(d/g)`, `B_0 = c H^(N/g)` for a weighted-homogeneous `H` of
`Z`-degree `g`. The cubic proof breaks at the very next step: the weighted
resultant `Res_Z(A_0,B_0)` is identically zero, so the isobaric argument for
a constant leading coefficient of `Res_Z(A-X,B-Y)` has no top term to
identify. The first unsupported implication is therefore

    (J in C[u]\{0}, A_0 = H^(d/g), B_0 = cH^(N/g))  ==>  finiteness of (A,B),

i.e. the "next approximation": the Jacobian condition on the lower faces must
either force the pair into a class where a second weight separates the faces,
or force a contradiction. Nothing in the repository proves this for any
nondividing `gcd >= 2` bidegree; packet 03 §3 explicitly stops here ("R24's
approximate-root distinction remains binding").

## Falsification plan (executed first)

1. Build exact `(4,6)` pairs: `A = (Z^2 + u^(2w))^2 + lower`, solve the linear
   system `J(A,B) in C[u]` for `B` (bilinear in the free coefficients of `A`
   and `B`; Groebner/msolve saturated by `J != 0`). If a solution has
   `Res_Z(A-X,B-Y)` with nonconstant leading `u`-coefficient, that pair is the
   exact countercontrol and the residual.
2. Restrict to monomial `J = c u^k` and report whether the stronger chart
   hypothesis changes the answer.
3. Controls: `(3,N)` reproduces Theorem 1; `(2,4)` descends; the `J = 0`
   pair `(H^2,H^3)` is excluded by hypothesis; a nonconstant-leading pair is
   outside scope.
