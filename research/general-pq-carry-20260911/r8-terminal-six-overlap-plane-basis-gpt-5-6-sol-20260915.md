# R8 terminal: explicit plane basis for the six-overlap row

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-resonance-cokernel-gpt-5-6-sol-20260915`.

This note consumes the exact row identities in the R8-H10 six-overlap note
only at their stated AUTHOR-PROOF scope. It adds an exact plane-coordinate
interpretation of the six common coefficients and an exact lattice description
of the common cubic-root boundary polygon. No A/B emptiness is claimed here.

## 1. Critical-row arithmetic

Put

    s=m+n,          h=mn,          K=h-s,
    E=3s-2,         I=6s+1.                              (1)

For the critical size-h defect row the R8-H10 note gives

    ell_*=6h-2E,
    q=3h-E,
    v=15h-6E,
    D=3E,                                              (2)

and the row polynomial

    P(u)=u^q (u-1)^v sum_(r=0)^D a_r (u-1)^r.           (3)

The six common coefficients are `a_(E-j)`, `0<=j<=5`.

Since `E=3s-2`,

    q=3(h-s)+2=3K+2,
    ell_*=6(h-s)+4=6K+4=2q,
    v+E=15h-5E=5q,
    2E=I-5.                                            (4)

These are identities, not asymptotics.

## 2. The six common coefficients are six explicit plane polynomials

Use the literal H5 spectral coordinates

    u=x*y^2,       t=1/y,

so `x=u*t^2`. The contribution of `a_(E-j)` to (3), including the row
factor `t^ell_*`, is

    a_(E-j) u^q (u-1)^(v+E-j) t^ell_*
      = a_(E-j) x^q (x*y^2-1)^(5q-j),                   (5)

because `ell_*=2q` and `v+E=5q`.

Define

    X=x*y^2,
    B_j=x^q (X-1)^(5q-j),      j=0,...,5.               (6)

**Theorem 1 (plane six-overlap basis).** The six-dimensional common
coefficient space in the critical defect row is exactly

    O_q = span_C {B_0,...,B_5}.                          (7)

The coefficient map `(a_E,a_(E-1),...,a_(E-5)) -> O_q` is diagonal in the
basis (6). In particular the direct finite source direction identified in
the R8-H10 note is exactly

    B_0 = [x (x*y^2-1)^5]^q.                             (8)

*Proof.* Equation (5) is the inverse spectral monomial map applied to each
of the six common row coefficients. The six polynomials have distinct
orders along `X=1`, namely `5q,5q-1,...,5q-5`, and hence are linearly
independent. The R8-H10 theorem proves there are exactly six common row
coordinates, so (6) is a basis. The source occupies only `a_E`, giving
(8). QED.

This observation explains why the source column is a perfect power in this
ONE defect row without asserting that the full Keller component is composite.

## 3. Exact polar transfer of the plane basis

Use the literal polar H5 chart

    x=eps^3*z^2,
    y=eps^(-2)/z.                                      (9)

Then

    X=eps^(-1),       X-1=(1-eps)/eps.                  (10)

A size-h row is normalized by the factor `eps^(6h)`. Thus

    eps^(6h) B_j
      = eps^(6h-2q+j) z^(2q) (1-eps)^(5q-j)
      = eps^(I-5+j) z^ell_* (1-eps)^(5q-j).             (11)

**Theorem 2 (unitriangular six-jet transfer).** Restrict the polar normalized
row to the coefficient of `z^ell_*` and to orders `eps^(I-5),...,eps^I`.
Relative to the ordered basis `B_0,...,B_5`, the resulting 6 by 6 matrix is
triangular with diagonal one. Explicitly, the column of `B_j` has entries

    [eps^(I-5+r)] eps^(6h)B_j
      = (-1)^(r-j) binom(5q-j,r-j)                       (12)

for `r>=j`, and zero for `r<j`.

Hence its determinant is one for every `m,n`; no root, generic coefficient,
or numerical pivot is involved.

*Proof.* Expand `(1-eps)^(5q-j)` in (11). Its constant coefficient is one,
and the first possible normalized order is `I-5+j`. QED.

In particular the finite source basis vector `B_0` transfers to the explicit
six-vector

    (1,-5q,binom(5q,2),-binom(5q,3),binom(5q,4),-binom(5q,5)).   (13)

This is the SAME global source direction viewed in the opposite jet basis.
It must not be confused with the *direct polar source primitive*, whose
maximum `z` degree is `ell_*-3` and therefore contributes no direct column to
this `z^ell_*` row.

## 4. Common cubic-root boundary polygon

The literal H5 size-one support polygon has vertices

    (0,0), (3,0), (18,30), (0,3).                        (14)

Its one-third dilation is the integral polygon

    P_root=conv{(0,0),(1,0),(6,10),(0,1)}.               (15)

Its lattice points are exactly

    (0,0),(0,1),(1,0),(1,1),(1,2),(2,2),(2,3),(2,4),
    (3,4),(3,5),(4,6),(4,7),(5,8),(6,10).                (16)

The first prescribed cubic-root boundary face is

    W_fin=x*(X-1)^5,                                     (17)

whose support is

    (1,0),(2,2),(3,4),(4,6),(5,8),(6,10).                (18)

The prescribed polar cubic-root boundary, with the same nonzero parameter
`c` as in the R8-H10 polar face, is

    W_pol=x^6*y^10 - 6c*x^4*y^7
          +9c^2*x^2*y^4 -4c^3*y,                        (19)

with support

    (6,10),(4,7),(2,4),(0,1).                            (20)

Their union fixes nine of the fourteen lattice coefficients (the common
vertex `(6,10)` is counted once). The five interior/nonprescribed lattice
points are

    (0,0),(1,1),(1,2),(2,3),(3,5).                       (21)

Therefore every polynomial with support in `P_root` and exactly these two
boundary faces has the unique form

    W = x*(X-1)^5
        -6c*x^4*y^7 +9c^2*x^2*y^4 -4c^3*y
        + A + B*x*y + C*x*y^2 + D*x^2*y^3 + E0*x^3*y^5. (22)

Here the `x^6 y^10` term of (19) is already the top term of (17), so it is
not written twice.

**Theorem 3 (five-parameter common-root boundary space).** The affine space
of size-one plane polynomials with the two prescribed cubic-root boundary
faces is exactly five-dimensional, with coordinates `(A,B,C,D,E0)` in
(22).

*Proof.* The polygon enumeration (16) follows by solving the four elementary
edge inequalities, or row by row in the x-coordinate. Expanding (17) gives
exactly (18); expanding the polar root
`z^2-6cz+9c^2-4c^3 z^(-1)` under (9) gives (19). Their fixed support union
is (18) union (20). Every remaining lattice point occurs in (21), proving
(22) and uniqueness. QED.

## 5. Structural consequence and the precise next theorem

The dimensions `6` and `5` now have a concrete plane meaning, but dimension
alone is NOT a proof of the source obstruction. Indeed varying one of the five
coefficients in (22) lowers the outer spectral degree, so the tangent space of
`W^q` need not lie in the critical row `O_q` term by term. Any claim that the
five source-free overlap directions are automatically the tangent space of
(22) would therefore be unsupported.

The exact remaining theorem is instead:

> After solving all earlier homogeneous Jacobian rows, the induced source-free
> forcing in the critical overlap `O_q` lies in a proper hyperplane of `O_q`
> which does not contain `B_0`.

Theorems 1--3 provide a fixed global basis in which that assertion can be
proved or falsified. A legitimate proof must use the earlier row recursion or
an intrinsic cokernel; a bare 6-versus-5 parameter count is forbidden.

## Evidence boundary

All statements above are exact finite algebra. The companion checker verifies
(4), the plane/polar substitutions, the unitriangular determinant, and the
polygon enumeration over many coprime `(m,n)`. Those checks are regressions,
not the universal proof.

No write to `main` or `max` is made.