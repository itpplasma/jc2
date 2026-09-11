# Two-ended intersection of nonprimitive endpoint mode lattices

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This couples the two proper-power endpoints through the GLOBAL Magnus constants. A lower positive column must be polynomially admissible at both endpoints. Therefore the two one-end nonprimitive lattices intersect in a single smaller lattice governed by the common divisor of the two endpoint power exponents with d.

## 1. Two endpoint power decompositions

Keep

    p=2d, q=3d.

At the two proper-power ends write the maximal decompositions

    G_0=J_0^(e_0),
    G_inf=J_inf^(e_inf),                                 (1)

where each J is monic and not a proper power. The exponents `e_0,e_inf` may equal one.

Define

    c_0=gcd(d,e_0),
    c_inf=gcd(d,e_inf),
    **c_*=gcd(c_0,c_inf)=gcd(d,e_0,e_inf).**             (2)

The corresponding one-end mode spacings from `nonprimitive-endpoint-mode-lattice.md` are

    d_0=d/c_0,
    d_inf=d/c_inf.                                       (3)

## 2. A global coefficient must survive both endpoint tests

The Magnus coefficient `a_r` is a global complex constant. At the zero end, a positive column with index r has endpoint symbol

    J_0^(e_0*r/d)

and can survive only if

    d_0 | r.                                              (4)

At infinity, the same global column has symbol

    J_inf^(e_inf*r/d)

and can survive only if

    d_inf | r.                                            (5)

If a column fails one endpoint polynomiality test, take the first such effective column in the hatted endpoint recursion. Lower composition-tangent corrections have already been absorbed into the endpoint root jet. Distinct fractional powers of a maximal primitive J cannot combine to a polynomial: after factoring their common fractional part, one obtains a nonzero polynomial in J multiplied by a genuine fractional power. Hence its global coefficient must vanish. Iterating gives (4)-(5) for every surviving positive column.

Thus r must be divisible by

    lcm(d_0,d_inf).

Since `c_0,c_inf` divide d,

    lcm(d/c_0,d/c_inf)=d/gcd(c_0,c_inf)=d/c_*.

Therefore the exact two-ended eligible lattice is

    **r in (d/c_*) Z.**                                  (6)

## 3. Global mode count

Below the top column `q=3d`, the lattice (6) contains

    (d/c_*), 2(d/c_*), ..., (3c_*-1)(d/c_*).

The A shear at `r=2d` is normalized away. The target translation removes the `r=d` slot, and the constant/top target directions are not genuine lower modes.

Hence the number of globally possible lower positive mode slots is at most

    **3c_*-3.**                                          (7)

This is never larger than either one-end count and can be strictly smaller.

## 4. Two-ended coprime reduction

If

    **c_*=gcd(d,e_0,e_inf)=1,**                          (8)

then (7) is zero. After the standard target normalizations no lower positive effective Magnus column remains anywhere on the branch.

Consequently

    **B=(A^(3/2))_+**                                    (9)

and the branch enters the lambda=0 square-core equations globally,

    A=H^2+N,
    N^2=HQ+R,
    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J.

Crucially, this conclusion does NOT require either endpoint root itself to be primitive. One or both may be proper powers whose exponents are individually nontrivial, provided no nontrivial divisor of d divides both exponents.

Thus the genuinely separate nonprimitive-positive-mode problem requires

    **c_*>1,**                                           (10)

that is, the same nontrivial divisor of d must divide the maximal power exponent at BOTH endpoints.

## 5. Structural consequence

The former branch

    "one or both endpoints nonprimitive"

is too coarse. It splits into:

1. `c_*=1`: no separate positive-Magnus branch; use the square-core program, re-auditing only arguments which explicitly require primitive endpoint multiplicities;
2. `c_*>1`: at most `3c_*-3` global extra modes, with both endpoint roots carrying a common c_* power.

The second case is a genuine two-ended common-power phenomenon and is the only remaining positive-Magnus obstruction.

## 6. Next universal target

For `c_*>1`, write

    G_0=K_0^(c_*),
    G_inf=K_inf^(c_*).

The next valid global producer is to combine this simultaneous common power with the canonical D-adic tail and source polynomial descent. A proof that the common endpoint power forces a global c_*-power/composition or a strict degree descent would close the entire remaining nonprimitive positive-mode branch by induction on c_*.

Finite calculations should therefore test the first stratum `c_*=2`, not enumerate separate endpoint exponents e_0,e_inf.
