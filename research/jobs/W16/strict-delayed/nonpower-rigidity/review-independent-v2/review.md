# Independent proof audit: W16 delayed prefix and Kummer exactness (v2)

**VERDICT: PASS (scoped result).** I found no unsupported load-bearing inference in the frozen necessary exactness theorem, resonance classification, or the complete exclusion of the profile `d=2, R=s(s-1)`. This does not exclude all nonpower profiles and does not close W16 or JC2.

## Freeze and scope

Reviewed `result.md` SHA-256 `710de2f6dd34ba6de2166299d29ff13214fe8a19fa6ee03645ae05609f684359`, `freeze.json` SHA-256 `2ddb07514c75e23f612fb613cf0d64d20fac10adb452f3a563f34f6821c77103`, and candidate patch SHA-256 `bba4689ec34c2cfa7645c51f9571d37d8d1b1d88be6fc32cdc42aee1a02407a4`, based at `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea`. The working checkout is at that base. The requested `docs/agent/review-and-evidence.md` is absent; I followed the available `docs/agent/rules.md`, `docs/agent/repo-safety.md`, and proof-audit instructions.

Scope is the fixed selected `q_chart=1,n=3,beta=s` strict carrier under the exact hypotheses and identities in the packet. No chart admission, transfer to `q>1`, literal `C[P,Q]` integrality, or unrestricted JC2 conclusion is claimed.

## Audit reconstruction

Dividing (2) by `AG` gives

`V(ell) = -h*kappa*z^delta*B^(h-1)/(AG)`.

For `xi=z*A^(-1/p)`, direct differentiation gives `V(xi)=0`: `V(A)=p A_s` and `V(log z)=A_s/A`. Thus in `(s,xi)`, `V=(p-z A_z/A) partial_s|xi`, with unit coefficient of constant term `p`. Below order `delta`, coefficient comparison in this coordinate makes each coefficient constant in `s`. At fixed `z`, the equivalent recurrence is (5), with its full lower-coefficient convolution. In particular, it cannot be treated as homogeneous after an earlier `ell_i` is nonzero; the packet retains these terms.

For the first nonzero homogeneous coefficient, the lower terms vanish and (5) gives `ell_r=C A_0^(-r/p)`. With `A_0=alpha R^h` and `p=dh`, rationality requires `d | r m_j` at every root multiplicity `m_j` of `R`, so the first possible index is `r_*=d/gcd(d,m_1,...,m_v)`. From the order-zero equation and (1), `G_0^p/A_0^w` is constant and `G_0/A_0^k` is a constant times `A_0^(-D/p)`, so rationality forces `r_*|D`. Since `r_*|d` and `D+delta=d(h+k)-1`, `delta=-1 mod r_*`. For `2<=delta<=r_*`, this gives `delta=r_*-1`, and the claimed zero prefix follows by induction. For `delta>r_*`, resonant constants can occur; the packet correctly makes no rigidity claim there.

At order `delta` in moving coordinates, lower coefficients are constant and hence create no derivative contribution. The coefficient on the right is

`-h*kappa*A_0^(delta/p-1)*B_0^(h-1)/G_0`,

so (8) follows. The exponent of `R` is `h(delta/p-1)+k(h-1)-w/d=-1/d`, using `p=dh` and `D+delta=d(h+k)-1`. All scalar factors are nonzero. The coefficient `C_delta(s)` lies in `K=C(s,R^(1/d))`: formal inversion from rational `z`-coefficients uses `A_0^(1/p)` (a constant multiple of `R^(1/d)`) and the remaining coefficients of `A` in `C(s)`. Consequently a full pair requires `ds/R^(1/d)` to be exact in `K`.

For the cyclic criterion, take `g0=gcd(d,m_j)`, `e=d/g0`, `S=R^(1/g0)` up to scalar, and `T=R^(1/d)`, so `T^e=S`. Project an antiderivative to the character of `T^{-1}`; its component has form `g(s)T^(e-1)`. Differentiating gives

`d(gT^(e-1)) = T^(-1) [Sg' + ((e-1)/e)S'g] ds`.

Thus exactness is equivalent to rational solvability of (9); a rational solution also directly supplies a primitive. The argument includes the trivial `e=1` case.

For `d=2,R=s(s-1)`, the given parameterization satisfies the displayed identities and yields `ds/T=dv/v`. Its nonzero residue at `v=0` precludes a rational primitive, since exact rational differentials have zero residue. This excludes the entire specified leading profile for every choice of lower coefficients under the nonzero-Jacobian premise.

The updated examples are correctly scoped. For `R=s`, `ds/sqrt(s)=2d(sqrt(s))` is exact. For `R=s^3(s-1)`, `e=2,S=R`, and `g=2/s^2` gives `Sg'+(S'/2)g=1`, so (9) passes. These examples show exactness is not a universal obstruction; neither constructs a pair.

The polynomial control has all membership rows: the top terms produce polynomial multiples of `(1-u)^2` and `(1-u)^3`, the `t^2` term affects only `j<=2`, and constants only `j=0`. Direct differentiation gives

`P_s Q_t - P_t Q_s = (12R^4R't^9+6 eta R^2R't^5) - (12R^4R't^9+6 eta R^2R't^5)=0`.

It therefore is not a Keller pair or source counterexample. It only demonstrates nonrigidity for the delayed homogeneous rows together with the power identity and membership rows.

## Verdict details

**FIRST BAD BRIDGE: none found.** The full recurrence, moving-coordinate derivation, field membership, forced coefficient, cyclic exactness equivalence, residue obstruction, updated pass examples, and zero-J control are supported as stated.

**CONDITIONAL SUFFIX THAT SURVIVES:** Every full pair in the selected strict carrier must satisfy the Kummer exactness condition. The profile `d=2,R=s(s-1)` is excluded completely. Other profiles passing (9) remain subject simultaneously to the same-pair power identity (1), full exact Jacobian (3), and every literal membership row (4).

**NON-CLAIMS:** No construction with nonzero constant Jacobian; no sufficiency from passing (9); no universal nonpower-profile exclusion; no chart admission, `q>1` transfer, literal `C[P,Q]` integrality, or W16/JC2 closure. The zero-J polynomial control is not represented as a Keller source.

**REOPENING CONDITION:** For a profile passing (9), prove incompatibility with (1), (3), and all rows of (4) for the same pair, or exhibit a full pair satisfying them. Broader exclusion requires an argument covering all profiles and resonant lower coefficients.
