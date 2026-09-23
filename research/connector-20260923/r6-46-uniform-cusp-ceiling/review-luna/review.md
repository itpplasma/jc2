# Independent Luna audit: uniform cusp ceiling for birational (4,6)

**VERDICT: PASS WITH SCOPE** for the algebraic cusp theorem and its stated R6
composition, conditional on the separately reviewed actual-source entrance,
generic marked-cap adapter, bounded small-index suffix, e=5 exclusion, and
node-free theorem. The exact polynomial argument is valid for all three
possible orders of the two coordinates. Under those dependencies, the full
generic-infinity (4,6), I=1 cell closes. This does not close other R6 classes
or unrestricted JC2.

## Frozen input

The requested author commit is `197bad2b14d2e9a46e6a2ffd8092d5cf1dd4f480`;
the checkout was its descendant `420372769694b673e541dd16ecf3ed08a4bd7c12`.
The three requested files at the frozen commit have these Git blob IDs:

| file | blob | SHA-256 |
|---|---|---|
| `proof.md` | `8a4222343fe8a32a6d3ecbd2616783140e2baf72` | `7364d6ac4d4412027137d33e7ec7b17f767bc2a75bdadd98ca925f8dca85aa6d` |
| `check_cusp_46.py` | `710d49a8c48e302f5183308695c3bf30515cb0ad` | `f56310f382fa4c34bc2b63cfd1e57618f7cb3ddcd2d33d51f27b9a17c59f2d3f` |
| `checks.json` | `500c7e6bef57c9d1e92ca9a6fca3a5ca79fa1659` | `8a745b322a539200a518036377f967b182049de7b2db0de50d17219d1594daa2` |

I read the live frontier and plan, the task entries in the registry, the
project's mathematical contract, and the cited reviewed source-extension,
generic e=5, bounded small-index, and node-free packets. I changed only this
review file; no authoritative state was edited.

## Algebraic theorem

Let a branch have type `(2,N)`, `N` odd and at least 11. Its two coordinate
orders cannot both exceed 2. Choose a coordinate `x` of order 2 and use the
formal parameter `s` with `x=s^2`. The other coordinate has only even powers
below `s^N`, hence is `H(x)+O(s^N)`. Since the change from the polynomial
parameter to `s` has nonzero linear coefficient, the remainder has the same
order in the original parameter. This is only a necessary formal jet
condition, exactly as used in the proof.

For `ord(p)=2`, after the permitted scaling and subtraction of the linear
term, write `p=t^2+a t^3+b t^4`, `q=c_3t^3+...+c_6t^6`. Comparing terms below
degree 11 gives, in order, `c_3=0`, `c_4=h_2`, `c_5=2ah_2`,
`c_6=(a^2+2b)h_2+h_3`,
`0=2abh_2+3ah_3`,
`0=b^2h_2+3(b+a^2)h_3+h_4`, and
`0=(a^3+6ab)h_3+4ah_4`. If `a=0`, both outputs are even polynomials,
contrary to `C(p,q)=C(t)`. If `a!=0`, the next two equations give
`h_3=-2bh_2/3` and `h_4=(b^2+2a^2b)h_2`; the last becomes
`0=(22/3)a^3 b h_2`. Because `b!=0`, this forces `h_2=h_3=0` and then
`c_6=0`, contrary to `deg q=6`. Terms `p^5` and above begin at degree 10
and cannot affect these equations. The case is sound.

For `ord(p)=3`, the other coordinate has order 2. In the expansion
`p=H(q)+O(t^11)`, the linear coefficient must vanish to remove the order-2
term, after which every term of `H(q)` starts at order 4. It cannot match the
nonzero order-3 term of `p`. For `ord(p)=4`, the other coordinate has order
2 and `p=t^4` after scaling. In `p=H(q)+O(t^11)`, the linear coefficient
vanishes and the quadratic coefficient is 1. The degree-5 coefficient
forces the `t^3` coefficient of `q` to vanish; then the degree-7 coefficient
forces its `t^5` coefficient to vanish. The remaining `p,q` are even,
again contradicting birationality. These cases are exhaustive and do not
divide by a possibly zero coefficient.

The `(2,9)` control is sharp for this lemma: its rational coefficients give
degrees 4 and 6, the common-field gcd of the two divided differences is
`s-t`, the common zero fibre has gcd `t^2`, and the resultant order is 8.
The script reproduced its recorded exact values.

## Exact check and independence

I ran `check_cusp_46.py`; it completed with the committed `PASS` output.
The recurrence assertion independently expands `H(p)` and confirms the
`22*A**3*B*C/3` obstruction. The resultant calculation is a genuinely
different algebraic formulation: it eliminates `V=ts` from symmetric
divided differences, rather than assuming `q=H(p)`. Its first five
coefficients are the recorded polynomials. Their incompatibility can also be
checked directly: setting the first three nontrivial coefficients to zero
gives `D=2AC`, `3E=C(3A^2+4B)`, and the final coefficient then equals
`-(22/3)ABC`. If `A,B,E` are nonzero, the first two equations imply `C!=0`,
so this cannot vanish. This verifies the claimed unit-ideal conclusion over
characteristic zero without relying on a finite parameter sample.

The script uses one SymPy Groebner implementation for its resultant
saturation, so the computation is not an independently implemented CAS
certificate. The hand elimination above supplies an independent exact check
of the only saturation implication used. Thus the resultant is a distinct
exact cross-check of the branch obstruction, not a separate proof of the
actual-source theorem.

## Actual-source entrance and composition

The cited Luna-reviewed I=1 source extension applies to the complete
irreducible actual Keller divisor with finite multibranch point and
normalization `A1`. It gives `mu=2e`, one missing residue-one prime of normal
index `e>=2`, smooth finite normalizer, and the unique multiplicity-two
branch of type `(2,2e-1)`; arbitrary contacts among other smooth branches are
allowed. It does not assume an infinity type. Hence the algebraic theorem
excludes every `e>=6` in precisely this actual-source cell.

For generic infinity, degrees `(4,6)` give `m'=2`, `(r,s)=(2,3)`. The
generic condition makes the first odd corner exponent `j=1`; therefore
`gcd(m',j)=1`, and the reviewed two-pair marked-cap adapter applies. Its
literal cable end is `C_(2,11)(T(2,3))`. At `e=5`, the separate Luna-reviewed
actual-source argument excludes this marked end. For `e=2,3`, `mu=2e<=6`;
for `e=4`, `mu=8` and `e<=4`. These lie within the preserved bounded
small-index suffix (`(4,6)` for `mu<=6`, and `mu in {7,8}` with `e<=4`),
under that same literal smooth one-prime residue-one cap. The e=5 packet
reconstructs the entrance/cap match and its review verifies the actual
generic j=1 end; the bounded review preserves the bounded suffix while
rejecting Proposition 6.1. I find no need to import that rejected
proposition. The remaining no-multibranch case is covered by the separately
Luna-reviewed node-free theorem for complete irreducible A1-normalized
actual-source divisors.

Consequently the generic-infinity `(4,6)`, `I=1` cell closes when these
reviewed consumers are composed. The present algebraic result contributes a
uniform exclusion for `e>=6`; it does not by itself prove the source entrance,
cap contract, bounded cases, or e=5 case. The no-multibranch consumer also
requires the same complete irreducible A1-normalized source hypotheses. No
inference is made for special infinity, `I>=2`, another degree pair,
reducible support, or universal JC2.

## First bad bridge

None within the scope above. The only qualification is evidentiary: the
Groebner run is a same-engine computation, though the key elimination was
reduced by hand here. That does not affect the proof because the formal
recurrence is itself decisive.
