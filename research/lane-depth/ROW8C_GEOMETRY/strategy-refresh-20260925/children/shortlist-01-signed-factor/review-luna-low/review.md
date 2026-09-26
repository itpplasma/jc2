# Independent Luna Low review: signed-factor control

**Verdict: scoped pass, with a freeze-digest discrepancy to resolve.** I independently expanded the displayed source formulas in `Q[x,y]` and substituted the full two chart parameterizations. The boundary maps, complete factorization shape, the factor `x` valuation pair, the residual valuation pair, and `J(P,Q)(0,0)=0` all reproduce exactly. The control refutes deriving a factorwise sign/zero rule from source-polynomial membership plus these seven boundary data. It does not refute any such implication with the additional exact hypothesis `J(P,Q)=1`.

## Freeze and hash audit

The frozen base commit is `52d985dbccd3bfedf415b08da0ffc47306dfb8f0`, equal to current `HEAD`. Its recorded startup tracked-patch digest is the empty digest `e3b0c442…b855`. I independently retrieved all six pinned historical Git blobs from their stated refs and verified their SHA-256 digests against `freeze.json` (all match). The authored outputs still match their recorded hashes:

- `result.md`: `2b3578521083513c8c635e0a6ab2c4e58502b77f552f0029a5f4631cd115607f`
- `verify_control.py`: `4ae1470fd8753a97eca97832a2f740cf9c9e0d5b9e57c2e4b609f781394a1753`

The current tracked diff from the stated base, over the two paths listed by the freeze, hashes to `d8eafde2a67c343b4fdb57a03fb6a505bad2013b5d8489a32fc8098096771fad`, whereas `freeze.json` records `a5b00afb93dfdced8de6ef87b5b716684e58f91b8be1be0179dedb62684b1f46`. The paths and stat still agree (the two shared files named in the freeze); this digest mismatch means the freeze’s *later worktree snapshot* has not been independently reproduced in the current checkout. The packet explicitly says those edits are concurrent and outside the result. I made no changes to tracked files.

## Exact reconstruction

Set `D=x^3 y^2`, `t=xy`, and use the displayed source polynomials

`e1=D(D-1)/t`,
`a=D(D-1)/t^2-D^2(D-1)^2/t^3`,
`b=-D^2(D-1)^2/t^3+D^2(D-1)^3/t^4`,
`u0=a+b+e1`, `u1=b`,
`P=u0^2+u1^2+e1`,
`Q=u0^3-3u0/4+u1^3+3u1/4`.

The displayed quotients cancel to polynomials in `Q[x,y]`. For chart `i`, substitute `x=D_i/t^2`, `y=t^3/D_i` with `D_0=1+t^2w_0` and `D_1=1+t+t^2w_1`, then take `t=0`. Exact limits give

- `M0`: `P=w0^2`, `Q=w0^3-3w0/4`;
- `M1`: `P=w1^2+1`, `Q=w1^3+3w1/4`.

Direct substitution into `G=Q^2-P(P+1)^2` gives

- `G|M0 = -7 w0^2(8w0^2+1)/16`, nonzero, with root multiplicities `2,1,1` over `C`;
- `G|M1 = -(56w1^4+119w1^2+64)/16`, nonzero, with four simple roots: the discriminant of the quadratic in `w1^2` is `119^2-4·56·64=-175`, and its constant term is nonzero.

An exact rational expansion/factorization gives

`G(P,Q) = -1/16 · x^2 · (x^3 y^2-1) · R(x,y)`,

where the quotient `R=-16G/(x^2(x^3y^2-1))` has bidegree `(61,34)` and 267 nonzero terms. The first displayed factor `x` is irreducible in `C[x,y]`: it has total degree one and is nonconstant. The factor `x^3y^2-1` is also irreducible: viewed as a polynomial in `y` over `C(x)`, it is a binomial with exponent 2 and `x^3` is not a square in `C(x)` (odd valuation at `x=0`); it is primitive in `C[x][y]`.

For a nonzero substituted Laurent series, define its order as numerator `t`-order minus denominator `t`-order. Since `x=D_i/t^2`, `ord(x)=-2` in both charts. Also `D_0-1=t^2w_0` and `D_1-1=t(1+tw_1)`, giving `(2,1)` for `D-1`. The nonzero restrictions of `G` have order zero in each chart. Additivity of order in the exact product therefore forces the cofactor pair `(2,3)`. Independently substituting the quotient `R` gives precisely `(2,3)`. Full ledger:

| factor | multiplicity | `nu_0` | `nu_1` | weighted pair |
|---|---:|---:|---:|---:|
| `x` | 2 | -2 | -2 | (-4,-4) |
| `D-1` | 1 | 2 | 1 | (2,1) |
| `R` cofactor | 1 | 2 | 3 | (2,3) |
| total | | | | (0,0) |

The two chart centers/parameters therefore agree with the packet: `w0` at `D0=1+t^2w0`; `w1` at `D1=1+t+t^2w1`. No valuation mismatch found.

Differentiating the reconstructed `P,Q` gives `J(P,Q)(0,0)=0` exactly. Thus the negative valuation of the source factor `x` witnesses failure of the proposed factorwise sign (and zero) rule under the weaker premises. Since this pair is not Keller, it is not a counterexample to a statement whose premise includes `J=1`.

## First remaining bridge

The first unresolved implication is whether exact source-ring membership, the same boundary data, **and** `J(P,Q)=1` force a factorwise sign or zero condition, or whether an actual Keller pair can realize signed factors. The control supplies no evidence either way for this exact-J bridge. Nor does the zero sum ledger alone constrain the signs of individual factors.

## Independent calculation and review hashes

The independent calculation was an inline exact SymPy reconstruction, not an invocation of the packet verifier. Review artifact SHA-256: `999c0a74343b951c901a31dcbc2903c1511e421d5ebddfc62e63e8b63ca5f06d`. No external sources or repository authority files were used.
