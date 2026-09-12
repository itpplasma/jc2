# Two-ended intersection of nonprimitive endpoint mode lattices — conditional only

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

The lcm calculation below is valid as bookkeeping IF one-end restrictions on
surviving polynomial parts have first been proved. That prerequisite is not
available: a fractional endpoint power can have a nonzero polynomial part.
Accordingly this note is conditional only, and its unconditional intersection
and `c_*=1` conclusions are not promoted.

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

## 2. A global coefficient — conditional support premise

The Magnus coefficient `a_r` is a global complex constant. At the zero end, a positive column with index r has endpoint symbol

    J_0^(e_0*r/d)

and can survive only if

    d_0 | r.                                              (4)

At infinity, the same global column has symbol

    J_inf^(e_inf*r/d)

and can survive only if

    d_inf | r.                                            (5)

The old step asserted that failure of a complete-power polynomiality test forces
the global coefficient to vanish. The positive-part countercontrol shows that
this implication is unsupported. Therefore (4)-(5) are conditional labels,
not established restrictions on every surviving column.

If a valid support theorem supplied (4)-(5), then r would be divisible by

    lcm(d_0,d_inf).

Since `c_0,c_inf` divide d,

    lcm(d/c_0,d/c_inf)=d/gcd(c_0,c_inf)=d/c_*.

Therefore the exact two-ended eligible lattice is

    **r in (d/c_*) Z.**                                  (6)

## 3. Conditional global mode count

Below the top column `q=3d`, the lattice (6) contains

    (d/c_*), 2(d/c_*), ..., (3c_*-1)(d/c_*).

The A shear at `r=2d` is normalized away. The target translation removes the `r=d` slot, and the constant/top target directions are not genuine lower modes.

Under that missing support premise, the formerly advertised number would be

    **3c_*-3.**                                          (7)

This is never larger than either one-end count and can be strictly smaller.

## 4. Two-ended coprime reduction — not established

If

    **c_*=gcd(d,e_0,e_inf)=1,**                          (8)

then the conditional count (7) is zero, but the premise needed to infer that
no lower positive effective Magnus column remains is not established.

The former conclusion

    **B=(A^(3/2))_+**                                    (9)

and the claim that the branch enters the lambda=0 square-core equations
globally are NOT established. The displayed equations apply only after their
square-core positive-part hypothesis is supplied independently:

    A=H^2+N,
    N^2=HQ+R,
    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J.

The former claim that this conclusion does not require either endpoint root to
be primitive is likewise conditional on the missing support theorem.

The formerly advertised split of the genuinely separate nonprimitive-positive-
mode problem was

    **c_*>1,**                                           (10, CONDITIONAL)

that is, the same nontrivial divisor of d must divide the maximal power exponent at BOTH endpoints.

## 5. Conditional structural consequence

The former branch

    "one or both endpoints nonprimitive"

is too coarse. It splits into:

1. `c_*=1`: no separate positive-Magnus branch (not established);
2. `c_*>1`: at most `3c_*-3` global extra modes (not established), with both
   endpoint roots carrying a common c_* power.

The second case would be a genuine two-ended common-power phenomenon if the
support theorem were repaired; it is not currently the only established
positive-Magnus obstruction.

## 6. Next universal target

For `c_*>1`, write

    G_0=K_0^(c_*),
    G_inf=K_inf^(c_*).

The next valid global producer is to prove the missing full-element
Kummer-character/tail statement, then combine it with the simultaneous common
power and source polynomial descent. Only after that repair can a common-power
or strict-degree descent be attempted.

Finite calculations should therefore test the first stratum `c_*=2`, not enumerate separate endpoint exponents e_0,e_inf.
