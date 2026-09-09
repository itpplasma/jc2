# Independent audit of the exact constant-unit curve

9 September 2026.

**VERDICT: PASS.** No unsupported mathematical bridge was found in the frozen candidate's claim of a smooth geometrically integral closed affine plane curve of genus two, with a polynomial primitive of `y dx` and unit group `C*`. This is a substantive independent audit of the complete curve construction, including its arithmetic certificates. It is not a JC2 proof, a Keller counterexample, or project-state promotion.

**REVIEWED INPUT:** `/Users/ert/proj/meta-audit-evidence/exact-constant-unit-curve-frozen.md`, verified SHA-256

    f8674b21ca4d2b032846f407a72b457f47e666254cef38df2372a8f2a499047b

Repository base at review: `ef4f1c6e5368a0cc5d8ec1751225ed8fab7772d2`. The proof-audit skill was applied. No delegation, repository edit, integration, commit, or promotion occurred. Only this audit file was written.

**FIRST BAD BRIDGE:** none.

**Algebra and embedding.** I independently multiplied the polynomials using Python's exact `Fraction` arithmetic, with newly written coefficient-array operations. The residuals of both displayed identities (1) and (2) are exactly zero. Independent Euclidean polynomial division gives

    gcd(f,f')=gcd(R,R')=gcd(f,R)=1.

Thus the sextic double cover is smooth on its affine chart. It has six simple finite branch points and no ramification at its two infinity points, so Riemann–Hurwitz gives genus two.

At every root `r` of `R`, the interpolation selects a nonzero `ζ` with `a(r)=ζ³` and `f(r)=ζ²`. Differentiating identity (1) gives exactly the two equations used to obtain

    T(r)=cζ,      T'(r)=c f'(r)/(2ζ).

Consequently `T²−c²f` and its derivative vanish at all nine distinct roots of `R`. Divisibility by `R²` follows, so `U` and `Φ` are actual polynomials.

The polynomial `Φ` has content one as a quadratic over `C[x]`, since `gcd(R,T)=1`, and discriminant `4c²f`. The latter is not a square in `C(x)`. Gauss's lemma therefore proves irreducibility; there are no concealed vertical components.

The map from `Φ=0` to the hyperelliptic curve uses the polynomial `z=(R²y−T)/c`. Away from `R=0`, the displayed inverse is regular. At `R(r)=0`, `Φ` is linear in `y` with nonzero derivative `−2cζ`, and its unique point maps to `(r,−ζ)`. On the hyperelliptic curve, `x−r` is a uniformizer at both points above `r`, because `ζ≠0`. The regularity of `(z³+a)/R` at `(r,−ζ)` and its derivative proves the asserted double cancellation in the inverse formula for `y`. At `(r,+ζ)`, the numerator of that formula is `2cζ≠0`, so this point is omitted.

This checks the actual closed embedding, not merely birational equivalence. Its deleted set contains exactly the nine selected points above the roots of `R` and the two infinity points. The roots `ξ_i` are distinct and nonzero, and `r_i=±r_j` would force `ξ_i=ξ_j`; hence all eleven points are distinct. No finite fibre of `x` is entirely deleted.

**Polynomial primitive.** In the function field,

    d((z³+a)/R)=(cz+T)dx/R²=y dx.

The substitution `z=(R²y−T)/c`, followed by `c+fR'=(3/2)f'R`, gives exactly

    (z³+a)/R = [fR y+(3/2)f'a−fa']/c.

The right-hand side is an ambient polynomial. Equality of the differentials in the function field is also equality in the regular differential module of the smooth affine curve. There is no unresolved descent from a rational primitive.

**Galois fields and square classes.** Independent exact calculations give

    disc(S_4)=146313216=(2^6·3^3·7)^2,
    S_4 mod 5=(w+2)(w³+4w+2),

and the cubic has no root modulo 5. I also verified every displayed value modulo 13; none is zero. The squarefree `1+3` factorization modulo 5 forces any rational factorization of the monic quartic to contain a cubic factor, and the modulo-13 check excludes a rational linear factor. Thus the quartic is irreducible. Its square discriminant puts the transitive Galois group inside `A_4`, and the factorization modulo 5 supplies a 3-cycle. Its order is therefore divisible by both four and three, so the group is `A_4`.

The argument that `L=K(√21)` has a unique quadratic subfield is correct: `A_4` has abelianization `C_3`, and `Gal(L/Q)=A_4×C_2` has just one quotient of order two. That subfield is `Q(√21)`, so `√14∉L`.

The characteristic-two relation-space argument also checks. A nonzero `A_4`-stable subspace of `F_2^4` contains the all-ones vector: weight-one and weight-three orbit sums give it, and a weight-two vector has a complementary conjugate. The product of the four square classes is the class of `14`, because `∏ξ_i=14(3/32)²`. That product is nonsquare in `L`. Hence there is no nonzero relation, and adjoining the four square roots gives all sixteen independent sign changes.

The five sign characters used later are distinct: the four coordinate characters on `z_i`, and their product on `z_0`. I checked the numerical square identity in (11). Its possible overall sign has no effect on the character. These arguments work for every permitted choice of square-root signs.

**Independent finite-field certificates.** The original Sage outputs were not used. I enumerated square residues with multiplicity and counted solutions, rather than running the candidate's Legendre-symbol code:

```python
from collections import Counter

def points(p, a2, a4, a6):
    squares = Counter(y*y % p for y in range(p))
    return 1 + sum(squares[(x*x*x+a2*x*x+a4*x+a6) % p]
                   for x in range(p))
```

The complete resulting counts and independently enumerated quartic roots are:

| Model | Prime | Point count | Roots of `S_4` |
|---|---:|---:|---|
| `E_+` | 5 | 10 | `3` |
| `E_+` | 19 | 21 | `9` |
| `E_-` | 167 | 186 | `3,15,52,85` |
| `E_-` | 251 | 256 | `53,98,120,219` |
| `E_-` | 379 | 395 | `6,103,115,143` |

All these quartic roots are simple. The exact integral-model discriminants are respectively `−38535168` and `−338688`, agreeing with (12); every listed reduction is good. The displayed roots `45,71,20` square to 21 at the three corresponding primes. The points `(X,Y)=(1,1)` modulo 5 and `(18,7)` modulo 19 satisfy the integral `E_+` equations and the relation `X=2w`. The triangular Hensel Jacobian has nonzero diagonal entries `S_4'(w)` and `2Y`.

For `E_+`, the square-class result makes `q(ξ_i)` nonsquare even in `L`, and therefore nonsquare in `Q(ξ_i)`. Each point field has degree eight, and all eight choices of root and sign are conjugate. The two simple Hensel solutions thus supply a degree-one place at each of 5 and 19 for every such point field. They do not require `√21` itself to lie in `Q_19`. Also, `√6` exists modulo both 5 and 19, with nonzero derivative, giving the asserted places of `Q(z_0)`.

For `E_-`, all four quartic roots and a root of `η²=21` lift into each relevant `Q_p`. This embeds the entire splitting field `L` into that `Q_p`, so the degree-one place assertion is valid.

At a place of good reduction, torsion of order prime to the residue characteristic injects into the residue elliptic curve. This is checked in Silverman, *The Arithmetic of Elliptic Curves*, second edition (2009), Proposition VII.3.1 and Application VII.3.2, printed p.192. The same primary text, Proposition II.3.6(d), printed p.29, checks the principal-divisor pushforward used below. [Primary book PDF](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf).

The counts `10,21` have gcd one; the prime 5 is excluded using 21 and the prime 19 using 10. The counts `186,256,395` likewise have gcd one, and each residue characteristic is excluded using another listed count. Thus all three torsion assertions in (13) follow without a height estimate or a bound on the order of a searched point.

**Elliptic independence.** Both quotient formulas (16) satisfy their elliptic equations by direct substitution. At the infinity points, `π_-` has limits `(0,±3/32)`; at `x=0` it extends to the elliptic origin. The signs of the images of all nine finite deleted points are correct.

I independently checked the divisor calculation underlying (14). With `a_0=3/32`, put

    k(U)=U²/6+5U/224+3/896.

Exact coefficient arithmetic gives the additional certificate

    U²[U³+(5/8)U²+a_0U+a_0²]−21k(U)²
      = (512/63)(U−3/8) U⁴ s(a_0/U).                (A)

The right-hand side is a polynomial. Also `s(1/4)=189/512≠0`. The four `Q_i` and `Q_d` are consequently distinct zeros of the specified function `h`. It has a unique pole, of order five at the elliptic origin: the term `UV` has pole order five and the other terms have order at most four. Hence these are all its zeros, each simple, and their group sum is zero. There is no missing sign or multiplicity in (14).

The `A_4` permutation module over `Q` is the direct sum of its trivial line and an irreducible three-dimensional augmentation module. One can check irreducibility from the two orbits on ordered pairs of letters: the permutation-module endomorphism algebra has dimension two, leaving endomorphism dimension one for the augmentation module. Semisimplicity in characteristic zero then gives irreducibility. The map to `E_-(L)⊗Q` is nonzero on the trivial line by (14), because `Q_d` is nonzero and nontorsion. It is nonzero on the augmentation module because distinct `Q_i` have nonzero differences and `E_-(L)` has no torsion. Its kernel is therefore zero.

Finally, the nontrivial element of `Gal(L/K)` negates every `Q_i` and fixes the nonzero nontorsion point `P`. Applying it to a proposed rational relation separates the two eigenspaces and proves independence of `Q_1,…,Q_4,P`.

**Entire unit group.** For a principal divisor supported on the eleven deleted points, pushforward to `E_+` gives (17). The sixteen-term character projectors isolate `16n_0A_0` and `16(n_i^++n_i^-)A_i`. Their points are nontorsion, forcing (18). Pushforward to `E_-` and the preceding five-point independence then force `n_i^+−n_i^-=0` and `n_+=n_-`. The degree condition forces these last coefficients to vanish. Every coefficient is zero.

This argument does not require the principal function to have algebraic coefficients: its pushforward group sums consist of algebraic points, and an equality of such points over `C` is an algebraic equality preserved by the stated Galois operations. It also does not require proving that the two elliptic pushforwards jointly inject the entire Jacobian. Their action on this particular boundary-divisor lattice is sufficient.

A unit has divisor supported on exactly this deleted set. The vanishing of that divisor makes the unit constant on the projective completion. The same proof remains valid after extension to `C(P)`: the deleted points stay constant, and their elliptic-point relations do not change under field extension. The geometric constant-unit conclusion is justified.

**REPLACEMENT ARGUMENT:** none required. Formula (A) is an additional exact check of a step already justified in the frozen proof.

**UNNECESSARY DEPENDENCIES:** Sage point-order calculations, numerical heights, and an isogeny theorem for the genus-two Jacobian are unnecessary and were not used. A first attempt to use the environment's uninstalled SymPy did not run; all subsequent polynomial checks used only standard-library rational arithmetic.

**CONDITIONAL SUFFIX THAT SURVIVES:** the entire stated curve conclusion passes. It refutes the standalone implication “smooth closed plane curve + constant units + exact coordinate Liouville form implies genus zero.”

**NON-CLAIMS:** no realization as the actual generic fibre of a polynomial map on the original affine plane; no family-compatible primitive, Keller pair, inverse, or JC2 counterexample; no historical novelty judgment or project promotion. The genus-one exclusion requiring a nowhere-zero exact differential is not contradicted.

**REOPENING CONDITION:** none for the reviewed curve argument. Any application to JC2 must separately supply the original-source family and its compatibility conditions; this audit certifies no such transfer.
