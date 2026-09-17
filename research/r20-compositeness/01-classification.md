# Classification of J(D,E)=0 with deg_y E < deg_y D

Status: **AUTHOR-PROOF, conditional on an imported classical fact** (kernel
theorem, not reproved here — citation attempt only, see section 0). Its
relevance to the actual top equation derived in `00-top-equation.md` is
**OPEN** (see the closing note): that file establishes `deg_y(J(D,E_{s-1}))<v`,
not `J(D,E_{s-1})=0`, so this classification is delivered as a self-contained
answer to the question as posed, not as an applied consequence.

## 0. Imported fact (not reproved)

**Kernel theorem.** For `k` algebraically closed of characteristic 0 and `D in
k[x,y]` nonconstant, the kernel of the derivation `J(D,-): k[x,y] -> k[x,y]`
is a polynomial ring `k[h]` for some `h in k[x,y]` (the *primitive generator*
of `D`, unique up to an affine reparametrization `h -> a*h+b`), and `D itself
lies in k[h]`, i.e. `D = Phi(h)` for a (unique, once `h` is fixed) `Phi in
k[T]`. `h` is called *primitive* when `deg(Phi)=1`, i.e. when `h` itself
generates its own kernel — equivalently `D` is not "further decomposable."

Citation attempt: this is classical folklore around the structure of
polynomial pencils in two variables (the "kernel of a derivation of k[x,y] is
a polynomial ring in one generator" theorem). Candidate primary source: A.
Nowicki, *Polynomial Derivations and Their Rings of Constants*, Nicolaus
Copernicus University, Torun, 1994, general structure theorem for kernels of
k-derivations of `k[x,y]` — **not independently verified against the primary
text in this session; exact theorem/section numbering unchecked.** A related
route is via Stein's factorization for polynomial pencils, cited e.g. in Y.
Stein, "The total reducibility order of a polynomial in two variables,"
Israel J. Math. 68 (1989) 109-122. Neither citation was read here; both are
recorded as attempts, matching the task's instruction to import, not reprove.
Sanity-checked directly (not as a substitute for the citation) in the
checker on `D=x` (trivial, `h=x`) and on the two worked examples below.

## 1. Reduction: J(D,E)=0 iff E in C[h]

Write `D = Phi(h)` with `h` primitive, `deg(Phi) =: m >= 1`. By the chain
rule, `J(D,E) = J(Phi(h),E) = Phi'(h) * J(h,E)` (verified symbolically for
random `Phi,h,E` in the checker, `check_chain_rule`, by an independent
oracle: direct differentiation of `Phi(h)` composed vs. the chain-rule
formula, cross-checked once symbolically and once at random rational
points). `Phi'(h)` is a nonzero element of `C[x,y]` whenever `deg(Phi)>=1`
(nonconstant `Phi`), and `C[x,y]` is a domain, so

    J(D,E) = 0  <=>  J(h,E) = 0  <=>  E in ker(J(h,-)) = C[h]

using the kernel theorem applied to the *primitive* `h` itself (its own
kernel is exactly `C[h]`, by definition of primitivity). So **`J(D,E)=0`
with `E` a polynomial is equivalent to `E in C[h]`, for the SAME `h` that
generates `D`**, regardless of whether `D` itself is primitive or composite.

## 2. The degree bound and the two cases

`deg_y(h^k) = k*deg_y(h)` exactly for every `k>=0` (no cancellation: `h`'s
leading `y`-coefficient is a fixed nonzero element of `C[x]`, and `C[x]` is a
domain, so the leading coefficient of `h^k` is its `k`-th power, nonzero).
Hence `deg_y(D) = deg_y(Phi(h)) = m * deg_y(h) =: v`, so `deg_y(h) = v/m`; this
is a positive integer **provided `v>=1`**, which holds throughout (D is
monic of `y`-degree `v=deg_y P / r >= 1` in the ambient setup — see the caveat
below for what fails if `v=0`, which cannot occur here). For `E = psi(h) in
C[h]`, `deg_y(E) = deg(psi) * deg_y(h) = deg(psi)*v/m`, so

    deg_y(E) < v   <=>   deg(psi) < m.

- **`D` primitive** (`m=1`, i.e. `h=D` up to the affine ambiguity, so
  `C[h]=C[D]`, `deg_y(h)=v`). Then `deg(psi)<1` forces `deg(psi)=0`:
  **`E` is a constant.**
- **`D` composite** (`m=deg(Phi)>=2`). Then `psi` may have degree up to
  `m-1>=1` in `h`, so **`E` can be any C-linear combination of
  `1,h,h^2,...,h^{m-1}`** — genuinely nonconstant elements survive.

## 3. Worked checks (mandatory controls)

**Composite control**, `D=(xy+1)^2+3(xy+1)`, `h=xy+1`: `Phi(T)=T^2+3T`,
`m=2`, `deg_y(h)=1<2=deg_y(D)`. Prediction: kernel of `J(D,-)` restricted to
`deg_y<2` is exactly `span_C{1,h} = {a+b(xy+1): a,b in C}`, a 2-dimensional
space, **not** all of `{E: deg_y E<2}`. Checked: `J(D,a+b*h)=0` identically
(symbolic + random-point oracle) for symbolic `a,b`; `J(D,y)!=0` and
`J(D,x)!=0` (both have `deg_y<2` but are not in `C[h]`, confirming the
kernel is a proper subspace, not vacuous).

**Primitive control**, `D=y^2+x` (checked primitive via task 4's fibre
lemma: `D-c=y^2+(x-c)` is linear in `x`, hence irreducible for every `c`,
hence `D` cannot be composite — see `02-verdict.md` section on task 4).
Prediction: only genuine constants survive among `deg_y<2` elements. Checked:
`J(D,c)=0` for a constant `c`; `J(D,x) = -2y != 0` for `E=x`, which has
`deg_y(x)=0<2` but is **not** a true constant — confirming the classification
correctly distinguishes "constant" from "any function of `x` alone," a
distinction that matters (see the edge-case caveat below).

**Identity-map control**: `D=x**2+3*x` (independent of `y` entirely, `m=2`,
`h=x`, `deg_y(h)=0`). Here the degree-bound step of section 2 breaks down
(`deg_y(h)=0` makes `deg_y(E)<v` vacuous for any `E in C[x]`, since
`deg_y(psi(h))=deg(psi)*0=0<v` for *every* `psi`, not just `deg(psi)<m`).
Checked directly: `J(D,x**5)=0` even though `deg(psi)=5>=m=2` — the bounded
prediction of section 2 would have wrongly excluded this. **This is a real
edge case of the argument, not a bug**: it requires `deg_y(h)>=1`, which in
turn requires `v>=1` (true throughout the RNS setup, since `D` is a genuine
approximate root of a bivariate polynomial with `v=deg_y D>=1`), so it does
not affect the intended application, but the classification as stated is
false without the standing hypothesis `deg_y(D)>=1`. Flagged explicitly per
the task's discipline rule; checked alongside the `J(x,y)=1` sanity check.

## 4. Closing note on relevance

This file answers "classify `J(D,E)=0`, `deg_y E<deg_y D`" exactly as posed.
`00-top-equation.md` shows the actually-derived top condition is the weaker
`deg_y(J(D,E_{s-1}))<v`, not `J(D,E_{s-1})=0`; whether that weaker condition
forces `E_{s-1}` into `C[h]` (or anything else tractable) is **not
established** here and is not assumed. This section's content stands on its
own as a correct classical fact, pending that connection.
