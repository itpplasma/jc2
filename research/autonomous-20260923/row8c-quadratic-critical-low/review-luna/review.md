# Independent Luna review: quadratic critical-value route control

VERDICT: PASS (INDEPENDENT-PASS-WITH-SCOPE)
REVIEWED SCOPE: Frozen `proof.md`, SHA256 `7ae26af0d53be9d4c5814c0f860b45914086349de00fbab0a928f15d857d77ce`, at base `b38da7b72875627e20d5d9d277517b6ae9035146`; candidate patch SHA256 `d46fbc3934559ff05f590cd95d6196b46a7c6f5979f886292b2564c244e1ac51`. The claim is that the first non-extremal pattern `z=(0,3,1)` does not force a critical point of the single polynomial `P`, and that the displayed `P` cannot have a Keller mate regular on the specified `M`. It does not exclude the pattern for actual Keller pairs or prove JC2.
FIRST BAD BRIDGE: none within this scope.

## Evidence

I reconstructed the source chart and checked that the chosen perturbation is `beta(f)=l f^2`, with `l != 0`, in `y'=f^5u+beta(f)`. This is a smooth branch transverse to `Gamma={f=0}`; its five successive blow-ups give the chart `u=(y'-l f^2)/f^5` on the same original affine source. The E1 residue is therefore `lambda=y'/f^2=f^3u+l`. Choosing the free M point at `lambda=l` and writing `lambda=l+zw` gives `f=z^-1`, `u=z^4w`. This agrees with the marked chart used in the proof.

For `P=f^8u^2+bu+c`, with `b != 0`, the corrected E1 chart gives
`P=z^-2(lambda-l)^2+bz^3(lambda-l)+c`, and after the free blow-up it gives `P=w^2+bz^4w+c`. Thus the pole order is 2 at E1 and P is regular along M. The previously reviewed E2 identity gives `-v_E2(P)=deg_u(P)=2`. At E3 the two nonconstant monomials have values `8-10=-2` and `-5`, so `p3=5`. At N they have values `4*8-19*2=-6` and `-19`, so `pN=19`. There is no cancellation between these distinct monomials at either monomial valuation.

The reviewed twig equations then give `z1=p2-p1=0`, `z2=p3-2p2+p1=3`, and `z3=pN-4p3+p2=1`. Hence this is exactly the stated `(0,3,1)` pattern, not merely the same E1 leading face. Also `P(0,u)=bu+c` is nonconstant.

The critical-point certificate is direct on the whole original plane:
`P_f=8f^7u^2` and `P_u=2f^8u+b`. If either `f=0` or `u=0`, then `P_u=b`; if both are nonzero, then `P_f != 0`. Thus `dP` never vanishes. For `f != 0`, the unique critical point of the quadratic in the `u`-fibre has value
`R(f)=c-b^2/(4f^8)` and `R'(f)=2b^2/f^9`, which is nonzero on `C*`. Its behavior at infinity does not create a critical point in the affine source, and the only root of `A=f^8` is the already checked fiber `f=0`. The proposed P-only root/pole implication therefore has an explicit countercontrol satisfying its marked hypotheses.

The stated pair-level obstruction is also valid. For any polynomial `Q=sum_j a_j(f)u^j` regular at generic M, substitution `f=z^-1`, `u=z^4w` yields terms `a_j(z^-1)z^{4j}w^j`. Distinct powers of `w` cannot cancel, so regularity forces the `j=0` coefficient `a_0(z^-1)` to have no negative powers of `z`; hence `Q(f,0)=a_0(f)` is constant. The same restriction for P is `P(f,0)=c`. Therefore any such Q makes `(P,Q)` constant on the source line `u=0`, which contradicts quasi-finiteness of a Keller pair. This explains why the P-only control does not supply a Keller counterexample or settle the pattern.

## Conditional suffix that survives

The corrected E1 residue, the E2 degree valuation, and the source-chart construction remain usable with the displayed corner data. A future Keller-specific argument may still use the common contracted line forced by M-regularity, or other joint P,Q information. No unconditional row-8c exclusion follows from this control.

## Unnecessary dependencies

No global classification of all `(N)` leaf realizations is needed for this explicit example. The local marked construction, the E2 identity, the NQ twig equations, and the displayed polynomial calculations suffice. No CAS run is needed: the decisive claims reduce to the written substitutions and derivatives.

## Non-claims

This is not a Keller pair, a counterexample to JC2, or a proof that every realization of `(0,3,1)` has a critical point or a contracted curve. It refutes only the proposed implication from this marked pattern and the corrected E1/M data to a critical point of P. The three-dimensional normalization control is outside this boundary-tree scope.

## Reopening condition

To pursue the quadratic critical-value route for an actual Keller pair, add a valid argument using the mate equation and the common-line/quasi-finiteness constraint; a P-only claim that this pattern forces a finite critical point is retired by the explicit polynomial above.
