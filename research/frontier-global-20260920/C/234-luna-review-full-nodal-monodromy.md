# Independent audit: discriminant regularity and full monodromy

Date: 2026-09-21

Frozen commit: `92a5a4d7f16a79f5d4b4382dce155a0fb4c65458`

Candidate: `research/frontier-parallel-20260921/UNIFORM/parity-spectral/05-discriminant-regularity-and-full-monodromy.md`

Candidate SHA-256: `7174bc1e687a2e5b6589afb6529a7ebdcfd1598ac07b0e54f315ea7c0a9b6417`

Primary checked: Assi, *Rational curves with one place at infinity*,
arXiv:1206.6189v2 (PDF, 21 Oct 2013), especially Proposition 2.1,
Theorem 3.1, Proposition 3.3.

## Verdict

VERDICT: PASS (scoped to the stated actual-pencil hypotheses and the
discriminant-to-end-trivialization/full finite-monodromy bridge).

REVIEWED SCOPE: §§1--5, with the external statements checked against the
primary PDF. Section 6's calibration examples, the integral-basis lemma, the
zero-entropy input, connectedness, and marked source identities are not
certified here.

FIRST BAD BRIDGE: none substantive. Two presentation conditions should be
made explicit in the authoritative version: (i) normalization `A^1` implies
one place at infinity via its projective normalization `P^1`; and (ii) the
end trivialization is chosen relative to the fixed unique infinity section,
so the mapping class is puncture-preserving. Both are available from the
displayed hypotheses and do not change the theorem.

## Assi applicability

The PDF's Proposition 2.1 assumes an algebraically closed characteristic-zero
field, a monic reduced polynomial `f in K[x][y]`, every translate `f-lambda`
reduced, the normalized inequalities `deg_x a_k<k`, and analytic
irreducibility at `(1:0:0)`. It concludes that every translate has one place
at infinity, the resultant family is d-regular, and `mu=0` makes `f` a
coordinate. The packet supplies these hypotheses over `C`:

* If `f,g` define the disjoint irreducible curves, restriction of `g` to the
  normalization `A^1` of `D_0` is a nowhere-zero polynomial, hence a nonzero
  constant. The symmetric argument gives `g=a f+c`, with `a,c != 0` by total
  degree additivity. Thus one may take `H=f` and the two curves are distinct
  fibres.
* If `H-lambda=pq` for `lambda != 0`, pullback to `D_0` makes both factors
  nowhere zero on `A^1`, hence constant. Since `H` divides `p-b` and
  `deg(p)<deg(H)`, this is impossible. `H` itself is irreducible. Therefore
  every translate is irreducible, hence reduced in characteristic zero.
* The normalization of the projective closure has function field `C(t)`;
  the affine normalization is `A^1`, whose projective complement is one
  point. Thus `D_0` has one place at infinity. A linear change sends it to
  `(1:0:0)`. Unique intersection with the line at infinity makes the top
  homogeneous part a scalar multiple of `y^d`, yielding the displayed monic
  form and `deg_x a_k<k`.

The resultant conclusion used in §3 is exactly Assi's d-regular conclusion:
the leading coefficient in `x` is a nonzero constant and the `x`-degree is
`mu+d-1`, where `mu=int(H_x,H_y)`. The packet does not confuse this finite
Milnor number with a Keller covering degree.

Assi's Theorem 3.1 applies because `H=0` is rational (normalization `A^1`)
and has one place at infinity. The two given rational fibres are distinct,
so they are exactly the two rational members in the non-coordinate case.
Assi's Proposition 3.3 then gives `mu/2` singular points on each, each with
two places and local Milnor number one. These are ordinary nodes. Since the
two fibres already contribute total Milnor number `mu`, no other finite
critical point remains. This matches §§1 and 3 exactly.

## Discriminant bound and end regularity

With constant nonzero leading `x` coefficient, the coefficients of the
resultant are uniformly bounded on any compact parameter disk `Delta`.
The monic root bound gives `R_0` such that the resultant never vanishes for
`|x|>R_0`, uniformly in `t in Delta`. Since `H` is monic in `y`, the finite
map `(x,y) -> (x,H)` is finite; nonvanishing of the resultant is exactly
`H_y != 0` on its fibres there. It is consequently an unramified finite
covering over the exterior annulus times `Delta`.

Because `Delta` is contractible, covering homotopy/trivialization gives a
product in the parameter direction. A second uniform root bound for `H-t`
on `|x|<=R` supplies `M` and the compact polydisk `K`; after increasing
`R>R_0`, the complement of `K` in `H^{-1}(Delta)` is exactly the covered
exterior. Thus this is an actual compact-uniform end trivialization, not a
formal Euler or homological assertion. Varying `Delta` proves regularity at
every finite value.

The unique projective infinity point is fixed because the top homogeneous
part is independent of `t`. To make the mapping-class conclusion literal,
state that the end product is chosen relative to this fixed point (or its
puncture). The covering trivialization then contributes no extra
infinity-supported mapping class.

## Genus and the full two-multitwist product

For a smooth fibre, `x` has degree `d`; its finite ramification is
`int(H-t,H_y)=mu+d-1` by d-regularity. The unique point over `x=infinity`
has ramification index `d`, hence contribution `d-1`. Riemann--Hurwitz gives
`2g-2=-2d+(mu+d-1)+(d-1)=mu-2`, so `g=mu/2`, and the affine fibre is a
genus-`N` surface with one puncture.

There are only the two finite critical values. Choose disjoint paths to them,
Milnor balls around their nodes, and a regular base fibre. The end product
and the nonsingular compact core are trivial away from the balls. The local
model `uv=t-c_i` contributes one positive Dehn twist per node, so each local
geometric monodromy is exactly the corresponding product `T_A` or `T_B`.
In the punctured base, a large counterclockwise affine circle is the ordered
product of the two positive based meridians, up to the stated path/order and
common-conjugacy convention. If “positive around infinity” is instead defined
using the coordinate `1/t`, the inverse convention must be used explicitly;
this is only the advertised orientation convention, not an extra factor.

Therefore the packet's actual finite monodromy identity `T_A T_B` follows,
with no suppressed irregular-infinity factor. It still does not supply a
geometric zero-entropy theorem, connectedness, or exact source marking.

REPLACEMENT ARGUMENT: none substantive; add the two explicit end/one-place
sentences above.

NON-CLAIMS: no source/Keller producer, filling theorem, connected intersection
graph, or canonical node-meridian identities are certified.

REOPENING CONDITION: reopen if the source loses all-translate reducedness,
the one-place normalization, constant resultant leading coefficient, or the
puncture-relative end trivialization.
