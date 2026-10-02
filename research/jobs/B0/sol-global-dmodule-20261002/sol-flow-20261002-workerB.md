# Single-flow worker B: exact construction obstructions

Status: precise failed constructions and genuine structural narrowing;
no whole-plane counterexample or unrestricted count theorem obtained.

Frozen controller base: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Tracked `git diff HEAD` SHA256 at task start:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
This worker adds only this authorized result file; no shared state changed.

Target hypotheses: polynomial E on C^2, constant divergence `c=r+s`,
nonempty finite zero set, every zero nondegenerate with unordered spectrum
`{r,s}`, positive coprime integers `1<r<s`; nonconstant rational H with
E(H)=0; rational h with `J(h,H)=c` and `E(h)=c h`. No completeness,
local finiteness, finite trace lattice, or bounded boundary is assumed.

## 1. Complete triangular obstruction, including fibers with no zero

**Proposition.** A polynomial vector field

`E=A(x) partial_x + (B(x)y+C(x)) partial_y`

with the stated divergence and whole finite-zero hypotheses has exactly
one zero. Rational integrability is unnecessary for this proposition.

Constant divergence gives `A'(x)+B(x)=c`. A cannot be identically zero:
then `B=c` and the affine graph `y=-C(x)/c` is an infinite zero set.
A nonzero constant would give no zero, also excluded. Thus deg A>=1.

Let alpha be any root of A. If alpha is multiple, `A'(alpha)=0` and
`B(alpha)=c!=0`, so there is a zero at `y=-C(alpha)/c` with an eigenvalue
zero. This is forbidden. Thus every root is simple.

At a simple root alpha there are exactly these possibilities:

- `B(alpha)!=0`: one zero, with triangular Jacobian spectrum
  `{A'(alpha), B(alpha)}`. Hence `A'(alpha)` is r or s.
- `B(alpha)=0`, `C(alpha)!=0`: no zero on this fiber. But the divergence
  identity gives `A'(alpha)=c`.
- `B(alpha)=C(alpha)=0`: an entire line of zeros, forbidden.

Consequently every root has derivative in the positive real set
`{r,s,c}`, even roots whose fibers have no zero. If deg A>1, partial
fractions give

`1/A(x)=sum_alpha (1/A'(alpha))/(x-alpha)`.

The coefficient of x^{-1} at infinity on the left is zero, whereas on
the right it is the strictly positive number `sum_alpha 1/A'(alpha)`.
Contradiction. Therefore deg A=1. Nonempty zero set forces B at its
unique root to be nonzero, giving exactly one zero. QED.

This includes swapping r and s between proposed nodes. It does not count
only selected zeros, and does not silently discard translation fibers.
Polynomial automorphic conjugates are covered: polynomial automorphisms
have constant Jacobian and preserve divergence and zero spectra.

## 2. Two invariant coordinate axes leave only a restricted Hamiltonian

Suppose additionally that x=0 and y=0 are invariant and their intersection
is one of the stated positive nodes. Relabel x,y so its linear weights
are r,s. Restriction to either axis is a polynomial one-variable vector
field. Every root of that restriction is a whole-plane zero. At every
root the derivative in the tangent direction is r or s, hence positive.
The same reciprocal-derivative residue proof forces each restriction to
have degree one. Their roots include the origin, so

`E|_{y=0}=r x partial_x`, `E|_{x=0}=s y partial_y`.

Write `E=r x partial_x+s y partial_y+V`. Constant divergence says
div V=0, so polynomial integration yields
`V=X_F=F_y partial_x-F_x partial_y` for a polynomial F.
Axis invariance and the two exact restrictions imply F is constant on
each axis, and neither its x^1 nor y^1 terms occur. Subtracting its
constant gives the exact form

`F=x^2 y^2 G(x,y)`.

This is a narrowing for a globally coordinate-aligned invariant pair,
not for arbitrary algebraic separatrices: two smooth local separatrices
have not been promoted to polynomial coordinates.

## 3. The F=f(xy) construction fails rational integrability

Within the preceding form let `z=xy`, `F=f(z)`, with f divisible by z^2.
Then

`E=x(r+f'(z)) partial_x+y(s-f'(z)) partial_y`, `E(z)=c z`.

The full finite-zero scan is exact. On either axis the only zero is the
origin. At a point with xy!=0, vanishing of both coefficients would
require simultaneously `f'(z)=-r` and `f'(z)=s`, impossible because c>0.
Thus these fields have precisely one zero, with spectrum {r,s}.

But if f is nonconstant, no nonconstant rational first integral exists.
Identify the field with `C(z)(x)`, so

`E=c z partial_z+(r+f'(z)) x partial_x`.

Expand a purported rational invariant H as a Laurent series at x=0.
Its x^0 coefficient is constant because its derivative in z vanishes.
Subtract that constant. If H is nonconstant, some first nonzero Laurent
coefficient is `a(z)x^n`, with integer n!=0 and nonzero rational a(z).
The invariant equation gives

`c z a'(z)/a(z)=-n(r+f'(z))`.

For any rational nonzero a, `z a'/a` is bounded at infinity, with limit
the integer degree of its divisor at infinity. The right side is a
nonconstant polynomial whenever f' is nonconstant, contradiction.
Since f is divisible by z^2, every nonzero f has nonconstant derivative.
Thus the nonlinear F=f(xy) construction is excluded by the rational-H
hypothesis. Its familiar integrating factor involves the exponential of
a nonconstant polynomial in z and is not an admissible control.

The general form `F=x^2 y^2 G(x,y)` is not disposed of here.

## 4. Why polynomial Euler semiconjugacy is not an easy falsifier

If a dominant polynomial map `F=(U,V)` semiconjugates E to the weighted
Euler field of weights r,s, and both divergences are c, then differentiating
the pullback volume identity yields `E(J_F)=0`.

An invariant polynomial at a positive nondegenerate node must be constant:
subtract its value there and take its lowest nonzero homogeneous Taylor
term. The linearized derivation acts on degree-d monomials with eigenvalues
`i r+(d-i)s>0`; it has no kernel in positive degree. Higher nonlinear
terms cannot alter this lowest-degree conclusion. Therefore J_F is
constant, and dominance makes it nonzero. Such a polynomial construction
is already a Keller map. It cannot be transferred as an independent
counterexample without solving the same inverse issue.

Rational semiconjugacies can have denominator poles, and this argument
does not declare their Jacobians polynomial. Rational canonical shears
also exhibit a direct denominator failure: under `Y=y+g(x)`, with g
rational, Euler becomes `r x partial_x+(sY+r x g'-s g) partial_Y`.
Any pole of g at alpha!=0 increases order under differentiation; a pole
of order k at alpha=0 has coefficient `-rk-s!=0`. Thus polynomiality of
the transformed coefficients forces g polynomial. This settles these
shears, not arbitrary compositions or blowup/down chains.

## 5. Exact generic-fiber boundary obligation

For a generic level H=lambda, pass to its smooth projective normalization.
The rational h satisfies `E(h)=c h`, so its dual time form is
`omega=dh/(c h)`. At each positive coprime node the generic branch has
local parametrization `x~t^r`, `y~t^s` in linearizing local coordinates,
and E on the normalization has leading term `t partial_t`. Consequently
the order of h there is c and the residue of omega is +1.

Equivalently, this order conclusion follows from the local eigen-equation:
on such a normalized branch, `E(t)=t+O(t^2)`; comparing leading orders in
E(h)=c h gives `ord_t(h)=c`.

At any other finite smooth point of the generic fiber, E is nonvanishing.
The identity E(h)=c h then forbids zeros, poles, or ramification of h
above a nonzero finite value. Thus all remaining poles and such critical
points of h must lie at the complete infinity boundary. The positive
node residues can be canceled by poles of h at that boundary; no bound
or sign restriction on those boundary residues has been proved.

This is not an unrestricted count proof. The unresolved producer is a
whole-boundary restriction that excludes two positive node contributions,
or an explicit nontriangular polynomial construction satisfying all
hypotheses and eliminating every extra saddle and degenerate zero.
