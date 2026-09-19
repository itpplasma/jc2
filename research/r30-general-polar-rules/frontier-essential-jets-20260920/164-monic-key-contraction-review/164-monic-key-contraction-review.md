# Independent review 164: monic key contraction and positive-jet survivor

20 September 2026. Fresh Luna Max proof audit of
`frontier-essential-jets-20260920/04-monic-key-contraction-and-positive-jet-survivor.md`
at frozen commit `65d72fbee826e6194e1c718748af529f281f1f57`. The review covers
the monic contraction theorem, Corollary 3, the displayed
`m=2,n=3,r=1,e=4` survivor, and the stated first universal bridge. It does not
edit or promote PLAN, the proof graph, or endpoint hypotheses.

## Verdict

**PASS WITH SCOPE.** The monic contraction proof and the two-term positive-jet
corollary are correct at their stated fixed-valuation scope. The explicit
survivor and its principal-part calculation also check out. This is not a
universal endpoint contraction theorem: existence of the required global
monic `H`, coprimality of the pole orders, and a nonconstant leading residue
remain unproved for an arbitrary surviving Keller missing valuation.

## Frozen inputs

```text
base commit: 65d72fbee826e6194e1c718748af529f281f1f57
04-monic-key-contraction-and-positive-jet-survivor.md
  c5c7def5fcfefdc1507f1f5412e9b8d144c42ef62217a54ed1fc07c3ac22792e
03-horizontal-degree-and-common-source-survivor.md
  fe47f29b00ff864939c6e9e7d5ef407c6856c6f29c54379f14729bab617285a8
02-polynomialization-kummer-and-boundary-points.md
  3f1f4217099555723e7c13169daae01534d2b783055e0b05c37f4fad0e20edde
```

The author packet has no checker or gate receipt. The exact calculations below
are independent spot checks only.

## Monic contraction audit

Assume `v(x)=-m`, `v(y)=-n`, `gcd(m,n)=1`, and a monic polynomial `H` of
`y`-degree `m` has substitution

```text
H(z^-m, phi(z)+z^k w) = z^a (theta(w) + higher z terms),
```

with nonconstant `theta` and nonzero leading coefficient `c` of `phi`.
Monicity gives the unique normal basis

```text
x^i y^j H^ell,   i,ell >= 0, 0 <= j < m.
```

Its leading valuation and coefficient are respectively

```text
-m*i - n*j + a*ell,       c^j theta(w)^ell.
```

For fixed value and fixed `ell`, coprimality and `0 <= j < m` give at most
one `(i,j)`. Distinct `ell` cannot cancel because powers of a nonconstant
polynomial `theta` are linearly independent over `C`. Therefore every
nonzero source polynomial has the minimum normal-monomial value.

All nonconstant `ell=0` monomials have negative value, so

```text
A_v subset C + H B.
```

Writing `P=P0+HU`, `Q=Q0+HV` with constant remainders gives

```text
J(P,Q) = H*(U*J(H,V) + V*J(U,H) + H*J(U,V)).
```

Thus a nonzero constant Jacobian is impossible. Also `H=0` is a nonempty
curve over `C` contracted to `(P0,Q0)`, so a quasi-finite pair is impossible.
This proves the theorem, including the cases `a<0` and `a=0` at the narrower
claims stated in the packet. Irreducibility of `H` and nonvanishing of theta
at every special `w` are not needed.

## Corollary 3 audit

For `phi=c*z^-n+d*z^r`, `m | (n+r)`, and

```text
L=(n+r)/m,  j0=floor(n/L),  s=m*((j0+1)*L-n),
H=y^m - sum(j=0..j0) binom(m,j)c^(m-j)d^j x^(n-jL),
```

`j0<m`, so every displayed x exponent is nonnegative. At `w=0`, the terms
through `j0` cancel and the first residual term has order `s`. The first
transverse term has order `a=k-(m-1)n` and coefficient
`m*c^(m-1)*w`; higher transverse powers start later by `k+n`.
Consequently `a<s` gives a nonconstant leading coefficient proportional to
`w`, while `a=s` gives a nonzero constant plus the same nonzero linear term.
Both satisfy the monic theorem. Hence `a<=s` excludes every quasi-finite pair
regular at this valuation, and the rearranged survivor condition

```text
e > (m-1)n + s - m
```

is correct. The equality case is not lost by evaluating at one special `w`.

## Explicit survivor and independent replay

For `m=2,n=3,r=1,e=4`, exact substitution gives

```text
H = y^2-x^3-2*x
H|chart = z^2 + 2*z^3*w + 2*z^7*w + z^12*w^2
K=x*H-1 = 2*z*w + 2*z^5*w + z^10*w^2.
```

`H` is monic with constant leading coefficient and `K` is nonmonic in `y`.
Moreover `J(H,K)=-2*y*H`, so `H,K` are algebraically independent while
`H=0` is contracted. The proposed primitive has restriction

```text
(3/5)*z^-5 - z^-1 - (8/5)*z^3,
```

whose negative part is exactly the primitive of `x*dy` for
`phi=z^-3+z`.

An independent SymPy 1.14.0 / Python 3.14.6 check expanded 313 valid integer
parameter rows satisfying the corollary hypotheses and `a<=s`, then replayed
the survivor, Jacobian, and primitive. It returned `PASS`; this is only a
finite behavioral check and not the all-parameter proof.

## First bad bridge and surviving suffix

**FIRST BAD BRIDGE:**

```text
every surviving actual Keller missing valuation
  -> a global monic H of y-degree m,
     gcd(m,n)=1,
     and nonconstant leading coefficient theta(w)
```

The packet does not prove this. Nonmonic key polynomials, constant leading
residues, nonnegative companion orders, multiple Puiseux pairs, and the source
coordinate changes needed for the two-term family remain outside the theorem.

The conditional suffix that survives is: at any fixed valuation satisfying
the monic/global-H, coprime-order, and nonconstant-leading-residue hypotheses,
every quasi-finite polynomial pair regular there is impossible; in the
explicit two-term family, all `a<=s` rows are excluded. The complementary
`a>s` rows and the nonmonic/constant-residue survivor remain open.

## Nonclaims and reopening condition

This review does not certify the generic normal form, `c_m=0`, the
source-to-valuation adapter, endpoint incidence, target finiteness, or
unrestricted JC2. It does not turn the positive-jet restriction into a
universal endpoint theorem.

Reopen the universal route only with a source-faithful lemma producing the
required monic `H` (or a new obstruction covering the nonmonic and
constant-residue survivor) for the actual missing valuation.
