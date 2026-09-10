# Jelonek non-properness set S_F of F=(a,b,c)

10 September 2026. Lane: `research/cx-20260910/jelonek/`. All computations are
exact (rational-coefficient Groebner bases in Singular, exact rational/exact
algebraic-number arithmetic in SymPy 1.14). No floating point and no
numerical tolerance are used anywhere in this report; every "=0" or "solved"
claim below is an exact symbolic identity or an exact Groebner-basis
computation over `QQ` (or `QQ(sqrt(...))`/`QQ(i)` for a few explicit fiber
points), not an approximation.

Source map (from `docs/control-normalization.md`), with `h=1+xy`:

    a = h^3 z + y^2 h (4+3xy)
    b = y + 3x h^2 z + 3x y^2 (4+3xy)
    c = 2x - 3x^2 y - x^3 z

Field certificate used only as a cross-check route (not for the final
numbers, which come from direct polynomial elimination and direct Groebner
solves of the original system): `t=y+1/x`, `g(t)=C t^3-2t^2+Bt-2A=0`,
`g'(t)=3Ct^2-4t+B=2/x`, `x=2/g'(t)`, `y=t-1/x`, `z=(2-3xy-C/x)/x^2`.

## Method and what ran

Primary route (as instructed): eliminate the two source variables other than
`u` from `I=(a-A,b-B,c-C)` in `Q[x,y,z,A,B,C]` with Singular's `eliminate`,
for each `u in {x,y,z}`. This is `compute.sing`. Wall-clock time for all
three eliminations together was under one second (well inside the 20-minute
budget), so **the primary Groebner route succeeded and the resultant
fallback was not needed for the elimination step itself**. There were no
first failures in this computation.

The field-certificate resultant route was nevertheless run anyway, in
`fiber_counts.py` section 1b, purely as an independent second derivation of
the same three minimal polynomials by a structurally different elimination
method (no Groebner basis at all): it reproduces `Jx`, `Jy`, `Jz` exactly, up
to an explicit extraneous factor that is a pure power of `C` (a standard
resultant-elimination artefact, since `C` is the leading coefficient of
`g(t)` in `t`).

One implementation gotcha, recorded for reproducibility: Singular's
`write(":w","file",data)` (mode and filename as two separate arguments)
silently fails to create the file and merely echoes the filename to stdout;
the correct form merges mode and path into one string argument,
`write(":w file", data)`. `compute.sing` uses the correct form.

## 1. The three minimal polynomials and their leading coefficients

Each elimination ideal turned out to have a single generator (`size 1` in
Singular), and each generator is irreducible in `C[A,B,C,u]` (checked by
`sympy.factor` returning it unchanged), of degree exactly 3 in `u` — matching
the known field degree `[C(x,y,z):C(a,b,c)]=3`. Since `I=(a-A,b-B,c-C)` is
prime, each elimination ideal is prime; being principal, its generator is
irreducible up to a scalar, hence *is* (a scalar multiple of) the minimal
polynomial of `u` over `C(A,B,C)`, not merely a multiple of it.

**Minimal polynomial of x** (eliminate `y,z`):

    Jx = (27A^2C^2 - 18ABC + 16A + B^3C - B^2) x^3 + (4-3BC) x - 2C

Leading coefficient: **Lx = 27A^2C^2 - 18ABC + 16A + B^3C - B^2** (irreducible).

**Minimal polynomial of y** (eliminate `x,z`):

    Jy = 2y^3 - 3B y^2 + 18A y + (B^3 + 27A^2C - 18AB)

Leading coefficient: **Ly = 2**, a nonzero constant.

**Minimal polynomial of z** (eliminate `x,y`):

    Jz = 8z^3 + 3(108A^2C^2-72ABC+136A-5B^3C+2B^2) z^2
         + 6(27A^2C^2-18ABC+16A+B^3C-B^2)(27A^2C^2-18ABC+52A+B^3C+14B^2) z
         + (27A^2C^2-18ABC+16A+B^3C-B^2)
           (729A^4C^4-972A^3BC^3+2322A^3C^2+54A^2B^3C^3+270A^2B^2C^2
            -3735A^2BC-338A^2-36AB^4C^2+122AB^3C+1372AB^2+B^6C^2-2B^5C-80B^4)

(expanded form in `Jz.txt`/`singular_output.txt`; `sympy.factor` confirms
this is irreducible as a single trivariate-in-`(A,B,C,z)` polynomial, even
though its `z^0` and `z^1` coefficients individually factor and happen to
share the factor `Lx` — that is not a contradiction, only a coincidence at
the level of coefficient slices).

Leading coefficient: **Lz = 8**, a nonzero constant.

All three minimal polynomials were verified numerically at 5 independent
random rational points `(x,y,z)` (see `results.txt` section 1a: all 15
checks `Jx=Jy=Jz=0`), and independently re-derived via field-certificate
resultants (section 1b), matching up to the expected extraneous `C`-power
factors:

    Res_t(g, x g'(t)-2)              = 4C   * Jx
    Res_t(g, 2y-2t+g'(t))            = 4C^2 * Jy
    Res_t(g, numerator of 4z-(...))  = 64C^6 * Lx * Jz

## S_F by Jelonek's criterion (as specified)

By the task's construction, `S_F = V(Lx) ∪ V(Ly) ∪ V(Lz)`. Since `Ly=2` and
`Lz=8` are nonzero constants, `V(Ly)=V(Lz)=∅`. Hence

    S_F = V(Lx),   Lx = 27A^2C^2 - 18ABC + 16A + B^3C - B^2,

a single irreducible hypersurface in `C^3_{A,B,C}` — the whole Jelonek set
computed by this recipe comes entirely from the `x`-direction; `y` and `z`
individually contribute nothing to it, even though each individually
generates the full degree-3 field extension (their minimal polynomials are
genuinely cubic, just with unit leading coefficient).

## 2. Comparison with Disc_t(g) and with {C=0}

With `g(t)=C t^3-2t^2+Bt-2A`,

    Disc_t(g) = -108A^2C^2 + 72ABC - 64A - 4B^3C + 4B^2 = -4*Lx   (exact identity)

confirmed symbolically (`sp.expand(Disc_t(g) + 4*Lx) == 0`) and consistent
with the discriminant identity already recorded in
`docs/control-normalization.md` (C2)/`research/check_controls.py`
(`Delta = 4b^2-4cb^3-64a+72abc-108a^2c^2`, i.e. `Delta = -4*Lx` in these
variable names). So:

- **V(Disc_t(g)) IS a component of S_F** — in fact `V(Disc_t(g)) = V(Lx) =
  S_F` exactly (same hypersurface, since `-4` is a nonzero scalar); there is
  nothing else in S_F beyond it, and nothing of it is missing from S_F.
- **{C=0} is NOT a component of S_F.** `Lx|_{C=0} = 16A - B^2`, a nonzero
  polynomial in `A,B` (not identically 0), so `C` does not divide `Lx`, and
  `V(C)` is not contained in `V(Lx)`; the two surfaces only meet along the
  curve `{C=0, 16A=B^2}`, a proper (codimension-2) intersection, not a
  containment.

## (2) Actual finite fiber counts at generic points of each candidate component

All computed by exact lex-order Groebner bases (`sympy.groebner`, domain
`QQ`) of `(a-A0,b-B0,c-C0)` in `x,y,z`, plus `sympy.solve` for the explicit
solution list, at concrete rational `(A0,B0,C0)`. A colength-0 (unit) ideal
means the fiber is exactly empty; otherwise the printed solution list is the
complete, exact finite fiber (over `C`, algebraically closed).

**Generic point of S_F = V(Lx)**, e.g. `(A,B,C)=(2/27,1,1)`:
Groebner basis `[x-2, y-5/6, z+7/8]` -> **1 finite preimage**, `(2,5/6,-7/8)`.
Second independent sample `(A,B,C)=(1/2,5/2,1/2)`: Groebner basis
`[x-4, y-7/4, z+153/128]` -> **1 finite preimage**, `(4,7/4,-153/128)`.

Mechanism (visible via the field certificate, used here only as
explanation, not as the source of the count): on `V(Lx)` with `C!=0`,
`Disc_t(g)=0` gives `g(t)` a double root `t1` (with `g(t1)=g'(t1)=0` by
definition of a double root) and a simple root `t2`. Since `x=2/g'(t)`,
the double root has `g'(t1)=0`, so its would-be source point has `x -> inf`:
two of the three sheets collide *and escape to infinity* there, and only the
simple root `t2` yields a genuine finite point. At `(2/27,1,1)`:
`g(t)=(3t-4)(3t-1)^2/27` (double root `t=1/3` with `g'(1/3)=0`, escaping;
simple root `t=4/3` gives `x=2/g'(4/3)=2`, matching the Groebner solution).

**Generic count is 3, so the fiber count drops from 3 to 1 on S_F** — a
genuine, verified non-properness phenomenon (2 of 3 sheets run off to
infinity), not merely a ramification/collision inside the affine source.

## (3) Triple-root locus of g, and {C=0}

**Triple-root locus** (`g(t)=C(t-t0)^3`, forced by the fixed `t^2`
coefficient `-2` of `g` to satisfy `C(2t0+t0)=2`, i.e. `t0=2/(3C)`, giving
`A=4/(27C^2)`, `B=4/(3C)`): this is a curve contained in `V(Lx)` (a triple
root is in particular a double root). Sample point `t0=1, C=2/3` gives
`(A,B,C)=(1/3,2,2/3)`, with `g(t)=(2/3)(t-1)^3` confirmed exactly. The
Groebner basis of `(a-1/3,b-2,c-2/3)` is `[1]` — **the unit ideal: the fiber
is exactly empty, 0 finite preimages.** All three sheets collapse into the
one triple root and *all* escape to infinity there, unlike the generic point
of S_F where only 2 of 3 escape.

**{C=0}**, three independent generic samples away from `V(Lx)`
(`Lx=15,23,-17!=0` respectively at `(A,B)=(1,1),(2,3),(-1,1)`): each Groebner
basis is 0-dimensional of total multiplicity 3, and `sympy.solve` lists
exactly 3 finite preimages, e.g. at `(A,B,C)=(1,1,0)`:
`(0,1,-3)`, `(-2i/sqrt(15), 1/4-3i*sqrt(15)/4, -195/8-3i*sqrt(15)/8)`,
`(2i/sqrt(15), 1/4+3i*sqrt(15)/4, -195/8+3i*sqrt(15)/8)` — one preimage from
the `x=0` branch (where `c` is identically 0 and `(a,b)=(z+4y^2,y)` is a
bijection with `(A,B)`), two from the complementary `x!=0` branch. **{C=0}
carries the full generic count of 3 finite preimages, consistent with §2's
finding that {C=0} is not a component of S_F.**

## (4) The collision image (-1/4,0,0)

`Lx(-1/4,0,0) = -4 != 0`, so **the collision point is not on S_F.** Its
Groebner basis is 0-dimensional of multiplicity 3, and `sympy.solve` returns
exactly the three known points `(0,0,-1/4)`, `(1,-3/2,13/2)`, `(-1,3/2,13/2)`
— the full generic count of 3, each with multiplicity 1 (a reduced,
unramified fiber as a scheme, since the Groebner basis is radical/linear-type
there). **The three-point collision at `(-1/4,0,0)` is an ordinary
generic-degree coincidence of the map (three separate finite branches
happening to share a value), not a non-properness phenomenon** — it sits
strictly off S_F.

## Summary of components and fiber counts

| Locus | Equation | Component of S_F? | Finite fiber count |
|---|---|---|---|
| S_F | `Lx = 27A^2C^2-18ABC+16A+B^3C-B^2 = 0` | -- (this **is** S_F, one irreducible component) | 1 (generic point) |
| `Disc_t(g)=0` | `-4*Lx = 0` | same hypersurface as S_F (identical, up to nonzero scalar) | 1 (generic point) |
| `{C=0}` | `C=0` | **not** a component | 3 (generic point) |
| triple-root locus of g | curve `t0=2/(3C)` inside `V(Lx)` | sub-locus of S_F (codim 2) | 0 |
| collision image | `(-1/4,0,0)` | not on S_F (`Lx=-4`) | 3 |

Generic (base) fiber count of F is 3 everywhere off S_F, as recorded in
`docs/control-normalization.md`.

## First failures

None. The primary Groebner-elimination route in Singular finished in well
under a second for all three eliminations (`u=x,y,z`), far inside the
20-minute budget, so the resultant/field-certificate fallback route was not
required to obtain `Jx,Jy,Jz`; it was run anyway purely as an independent
cross-check (section 1b of `fiber_counts.py`) and matched the Singular
output up to explicit, identified extraneous factors. All Groebner-basis
fiber-count computations in section 3 also completed in well under a second
each.

## Explicit non-claims

- This computes S_F **only via the specific recipe requested**: the union
  over the three *fixed* source coordinates `x,y,z` of the vanishing locus
  of the leading coefficient of each one's minimal polynomial over
  `C[A,B,C]`. Jelonek's theorem guarantees this recipe recovers the true
  non-properness set for a **generic** choice of coordinate/linear form; it
  is not separately proved here that the three given axis coordinates are
  Jelonek-generic in general, only that the computation was carried out
  exactly as specified and that `y,z` were found to contribute nothing
  (constant leading coefficients `2` and `8`).
- No claim beyond what this recipe certifies is made that `V(Lx)` is
  *exactly* the non-properness locus in the fullest sense; that would need
  Jelonek's general theorem invoked with an independently-verified generic
  linear form, which was not re-derived here.
- Fiber counts are exact at the sampled points (2 points of `V(Lx)`, 1 point
  of the triple-root curve, 3 points of `{C=0}`, 1 collision point) but are
  **not** proved uniformly for every point of each locus by a single
  symbolic argument; they are strong, exact spot checks, not a closed-form
  theorem about the whole locus. (The mechanism given for the generic-S_F
  count of 1 and the triple-root count of 0 — via `g'(t)` vanishing at the
  escaping root(s) — is a plausible uniform explanation consistent with
  every sample checked, but is not separately proved to hold at every point
  of `V(Lx)` here.)
- No second independent CAS (Macaulay2 or Sage) run of the Singular
  elimination was performed, despite both being available; verification
  instead used (a) 5 random-rational numeric spot checks of all three
  minimal polynomials and (b) a structurally different elimination
  (resultants along the field certificate, implemented directly in SymPy),
  which is a genuine independent method, not merely a second run of the
  same Groebner algorithm.
- No numerical (floating-point) root-finding was used anywhere; all
  "solved" fibers are exact algebraic numbers over `QQ` or `QQ(i)`/quadratic
  extensions, obtained from exact Groebner bases, so no tolerance value is
  applicable or reported.

## Files in this lane

- `compute.sing` — Singular elimination script (primary route); produces
  `Jx.txt`, `Jy.txt`, `Jz.txt` and the console log captured in
  `singular_output.txt`.
- `fiber_counts.py` — Python/SymPy script: loads and numerically verifies
  the three minimal polynomials, independently re-derives them via
  field-certificate resultants, checks the `Disc_t(g)=-4Lx` identity and
  the non-divisibility of `Lx` by `C`, and computes all exact fiber counts
  in §2-§4 above. Output captured in `results.txt`.
- `Jx.txt`, `Jy.txt`, `Jz.txt` — raw Singular-generator strings for the
  three minimal polynomials (machine-parseable by SymPy).
- `singular_output.txt` — full console transcript of `compute.sing`.
- `results.txt` — full console transcript of `fiber_counts.py`.
- `evidence.json` — SHA-256 hashes of every file above, tool versions, and
  the key numeric results, for independent reproducibility checking.
- `report.md` — this file.
