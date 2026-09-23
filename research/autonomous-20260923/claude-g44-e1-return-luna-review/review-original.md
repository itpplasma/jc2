# Independent review: G44 return to the actual E1

23 September 2026. Frozen candidate: `research/connector-20260923/g44-e1-return-obstruction/proof.md` as present at `f6baa25b729faa3033433da76438b4936438d6ed` (candidate commit `9db2459c74ed04750b0d069eb0131374a144ffe7`; SHA-256 `f732756a5cfe251c1d205339bdcccb04baf6accfdd8da1c5650490c8f8589dbd`).

**VERDICT: PASS / INDEPENDENT-PASS-WITH-SCOPE.** The exact common-chart `d=22, G=44` cell is impossible under the reviewed G44 edge and polynomial-reduction inputs. The proof does not establish arbitrary row-8c admission or JC2.

## Reviewed scope

I checked the candidate’s valuation lemma, root sign, original-coordinate frame match, reciprocal-polynomiality input, and the stated common-chart and same-morphism NQ consequences. The imported proof/review blobs match those pinned in the candidate: original G44 edges `de0d7b991c32c06e0745780c1303768f16c96ebd` / `17bc508bb4a24014397e316d1a7c901238a657f3`; polynomial reduction `3a99f16faf72d4d99b93dbed3fa8fe881336dc23` / `c45f424e3f2e74633ac643129658e8fbee1fc482`; common-chart theorem `43a363f6ac3c0bef2bf640ec4fd7f218dd9b0cd4` / `923ee56e79bdee8703d127b674109f718158b2cc`; NQ transport `18e4126968f00fca906ac0a1ffc12ccec9bd4cd8` with its already recorded Luna review. I rely on those unchanged scoped reviews and do not claim a new audit of their full source enumeration or literature chain.

## Reconstruction

In the one translated, swapped polynomial frame shared by the G44 edge packet and the polynomial consumer, set `X=f+lambda`, `Y=u`, and `nu=ord_E1`. The reviewed source chart gives `nu(X)=-1`, `nu(Pbar)=-2`, `nu(Y)>=2`, and `res(X^2Y)=-b3`, where the `f^4` coefficient has been removed by the reviewed G3 calculation. The upper face is `c[X(X^2Y-r)]^22`, with `c,r` nonzero.

For every lower-face monomial `X^iY^j`, `i-2j<22`, so
`nu(X^(i-22)Y^j)=22-i+j nu(Y)>=22-i+2j>=1`. Hence the lower terms vanish in the residue of `X^-22 Pbar`. The whole expression has valuation `22-2=20`, so its residue is zero. The upper face therefore gives
`c(res(X^2Y)-r)^22=0`, and the residue field being a field forces `r=res(X^2Y)=-b3`. This sign is consistent with the consumer substitution `A(x,y)=Pbar(x^-1,x^3 y+r x^2)`.

The polynomial consumer supplies this actual polynomial `A`; it is not inferred from a finite jet. Put `x=X^-1` and `y=X^3(Y-rX^-2)`. Root matching gives `nu(X^2Y-r)>=1`, hence `nu(Y-rX^-2)>=3`; consequently `nu(x)=1` and `nu(y)>=0`. Substitution recovers `A(x,y)=Pbar(X,Y)=P`, so `P` must lie in `O_nu`. This contradicts `nu(P)=-2`. This uses the same `X=f+lambda,Y=u` frame in both inputs; it does not identify unrelated Laurent coordinates or treat the reciprocal chart as a new Keller source.

The same argument can be run with `Qbar`, but the contradiction for `Pbar` alone excludes the cell. The reviewed common-chart theorem has even `d>=22` with its only `d=22` cell exactly this G44 contract, so excluding it gives `d>=24`. On the separately reviewed same-morphism NQ carrier, `d=2+2m1` and `h_N=3+7m1+4m2+m3`; thus `m1>=11` and `h_N>=80`. This consequence retains the NQ carrier’s scope.

## Audit card

**FIRST BAD BRIDGE:** none in the stated composition.

**CONDITIONAL SUFFIX THAT SURVIVES:** the d>=24 common-chart floor and h_N>=80 on the reviewed NQ carrier follow as stated.

**NON-CLAIMS:** no admission of arbitrary row-8c sources to either chart; no exclusion of larger common-chart degrees; no proof of unrestricted JC2. The nonzero Jacobian of the reciprocal polynomial pair is not needed or asserted.

**REOPENING CONDITION:** a changed source frame, a change to either imported reviewed input, or a claim extending beyond the exact d22/G44 carrier requires a new transfer review.
