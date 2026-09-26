# Independent Luna review: ramified actual-prime selector

26 September 2026. Fresh review of the exact frozen W16 candidate. This review
validates its source entrance and chart adapter only; it does not promote or
close W16/JC2.

## Frozen input and context

The reviewed candidate is
`research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/ramified-prime-selector-20260926.md`
at commit `cc5fcbcb7a65b50cbbd8ca4016f63cc1037a729e`, SHA-256
`db87a85522ce90795c9643b8782fd63f9195733035c9d2db8f4dd133f30b6e1c`.
The Git object exists and its blob bytes recompute to the stated SHA-256.
I read the author-level audit and its freeze for context; their paths and
hashes are recorded in `freeze-provenance.json`. The argument below was
reconstructed independently.

## Verdict

**PASS WITH SCOPE.** The source-global selector is valid under the stated
finite-normalizer/Zariski-main setup and the reviewed degree-one terminal
consumer. It proves that a hypothetical nonautomorphic Keller map has an
actual missing height-one prime ramified for the finite normalizer map. The
per-prime source-chart coverage result supplies a chart morphism to the same
partial normalizer at that prime, and the chart Jacobian then forces
`e_chart >= 2`. This is a legitimate existential entrance into the ramified
sector. No uniform exclusion of that sector is supplied, so W16 and JC2
remain open. No bad bridge was found in the claimed entrance; the first
unproved bridge is the explicitly acknowledged uniform ramified-sector
exclusion.

## Independent reconstruction of the source selector

For `F=(P,Q)` with nonzero constant Jacobian, the two coordinates are
algebraically independent and `F` is dominant and etale, hence quasi-finite.
Zariski's Main Theorem gives the finite normal model `Y=Spec(A)` over
`T=Spec(C[P,Q])` with the original source as an open and with `pi|X=F`.
The extension is generically separable in characteristic zero. Since `A` is
a domain, `Y` is integral and connected. At every height-one point of `Y`
the local ring is a DVR, and `pi` is etale on the open `X`.

Assume for contradiction that `pi` is unramified at every height-one point.
For any `y` over `t`, the local rings of `Y` and `T` are normal and regular,
respectively on the target, and their dimensions agree: the finite dominant
extension over the regular normal target preserves heights. The map is
quasi-finite because it is finite. Every codimension-one specialization of
`y` is unramified by assumption. These are precisely the hypotheses of
Stacks Project Lemma 58.21.4 (tag 0BMB), which implies etaleness at `y`.
Thus `pi` is finite etale everywhere.

Analytically, a finite etale map to complex affine plane is a proper local
biholomorphism and hence a covering of simply connected `C^2`. Connectedness
of `Y` makes it the one-sheet cover, so its function-field degree
`mu=[L:K]` is one. The repository's independently reviewed terminal
consumer applies to this same original Keller map: generic degree one implies
injectivity, then Ax-Grothendieck gives a polynomial automorphism. This
contradicts the assumed nonautomorphism. Therefore some height-one point is
ramified. It cannot lie in `X`, where `pi` is `F` and is etale, so it is an
actual missing prime `M`.

For the finite map on the generic DVRs at `M` and its target image, the
residue extension is finite separable in characteristic zero. Consequently
unramifiedness is equivalent to normal ramification index `e_M=1`; the
selected point has `e_M>1`. This step requires no smoothness of all of `Y`
(the generic point of a height-one prime on a normal surface is regular), no
boundary irreducibility or component count, and no source-side properness.

## Independent chart-order check

The reviewed W16 per-prime chart-coverage theorem applies separately to each
actual missing prime and provides a whole-chart morphism to the partial
normalizer `V_i=X union M_i` inside `Y`. Thus the chart map `lambda` in the
candidate is an actual morphism to the same `Y`, not merely a formal
substitution for `P,Q`. It is dominant and generically finite; at generic
points its divisor `u=0` maps to `M`. Normality makes the generic local ring
of `M` a DVR. Let `s>=1` be the normal DVR ramification index of `lambda`.
The tangential residue extension is finite separable in characteristic zero,
so the determinant order for `lambda` is `s-1`. The determinant order for
`pi` along `M` is `e_M-1`, and pullback multiplies that order by `s`.
The chain rule therefore gives

```text
ord_(u=0) Jac(pi o lambda)
  = (s-1) + s(e_M-1) = s*e_M-1.
```

The admitted chart identity is
`Jac_(u,c)(A,B)=-q*kappa*u^(e_chart-1)`, with `q*kappa != 0`; its order is
`e_chart-1`. Hence `e_chart=s*e_M`. In particular, for the selected ramified
actual prime, `e_chart>=2`. Conversely `e_chart=1` implies `s=e_M=1`; a
higher chart order alone does not identify ramification downstairs unless
`s` is controlled.

The parameters remain distinct: `e_M` is ramification of the finite
normalizer map, `s` is ramification of the chart map, and
`e_chart=s*e_M` is the exponent read from its Jacobian. The Kummer degree
`q` is not any of these; for `q>1` the chart lives in the Kummer cover field,
not necessarily in the source field. The quotient stabilizer `g` in the
singular chart construction is separate from both `q` and the target residue
degree `f`. No step identifies or suppresses these quantities.

## Scope boundary

The argument establishes a source-level ramified-prime entrance and the
corresponding admitted-chart condition. It gives no bound forcing `q=1` or
`e_chart=2`, no beta restriction, and no Euler-delay control. A contradiction
still requires a uniform consumer for all possible ramified-sector records
(or another valid source-wide implication). The bypass of the unramified
`e_chart=1` class is therefore logical and existential; it does not prove
that class empty or turn the remaining open consumer into a theorem.
