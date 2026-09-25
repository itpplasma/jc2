# Independent review: quartic two-simple finite prefix

25 September 2026. **Disposition: verified within the stated finite-prefix
scope.** I independently checked the coefficient conventions and the exact
sample; the packet's full symbolic verifier also passes. This is a
compatibility counterexample to any claim that these rows alone exclude the
sample. It is not evidence for the next power row, the endpoints, the full
array, profile closure, source admission, or JC2.

## Frozen sample and algebra

The frozen values are `d=4,h=2,k=5`, hence `p=8,q=20,L=13,w=14,D=26`,
with `lambda=1`, `kappa=-2`, and unchanged marked coordinate `s`. Put
`x=s-a` for `a=0,2`. The leading coefficients and first corrections are

```text
A0=x^16(x^2-1)^4, B0=x^40(x^2-1)^10, G0=x^28(x^2-1)^7,
A1=8 A0/x^2, B1=20 B0/x^2,
G1=G0*(1/(2x^3)+14/x^2).
```

These are polynomials. Directly, `B0^2=A0^5` and
`2 B0 B1-5 A0^4 A1=0`. Here `A2=28 A0/x^4` and
`B2=190 B0/x^4`. The exact `z^2` power coefficient is

```text
2 B0 B2 + B1^2 - 5 A0^4 A2 - 10 A0^3 A1^2.
```

After factoring `B0^2/x^4=A0^5/x^4`, its two sides have scalar
coefficients `2*190+20^2=780` and `5*28+10*8^2=780`; thus R2 is zero.
This is consistent with the corrected general solved formula because
`lambda=1`. No non-unit-lambda solved R2 expression is used; in particular,
the earlier erroneous lambda-weighted bracket is not needed here.

For J rows I used the coefficient rule in the frozen full system
`E_m=sum_(i+j=m)((w-j)A_i'G_j-(p-i)A_iG_j')`, with right side
`h*kappa*[z^(m-1)]B^(h-1)`. At `m=1` the weights are `(13,-8)` on
`(A0,G1)` and `(14,-7)` on `(A1,G0)`; the verifier gives
`E1=-4 B0`, fixing `kappa=-2` with the stated normalization. At `m=2`,
the weights are `(12,-8)`, `(13,-7)`, `(14,-6)` on the `(0,2)`, `(1,1)`,
`(2,0)` pairs, respectively. Its right side is `-4 B1`, since
`h*kappa*(h-1)=-4`. Substitution of the displayed `G2` gives this identity
exactly for both `a=0` and `a=2`.

The two membership expressions also match the literal rows with the original
marked `s`: for `j=p-2=6`, the binomial coefficients are `1,-7,28` and
the powers of `u` are `18,20,22`; for `j=q-2=18`, they are `1,-19,190`
and powers `54,56,58`. In each expression the substitutions are
`A_i(1/u)` or `B_i(1/u)`, where `x` is evaluated as `1/u-a`; translating
the marked coordinate would change the row and is not done. For `a=0`,
the coefficients cancel identically. For `a=2`, exact expansion gives
polynomials of degrees 22 and 58, respectively. These conclusions are
reproduced by the packet verifier.

## Verification, frozen inputs, and limit

Ran `python3 verify_coupled_prefix.py` from the frozen packet. It exited 0
and printed `PASS: R2, J1/J2, and marked H_(p-2), H_(q-2) for a=0 and a=2.`
The script additionally checks the leading and first power rows and `J0`.
The frozen `base_commit` exists and is exactly
`7f33c7e49ee6cd4c26e654bc26026f80abb61a89`. All five listed input hashes
and both artifact hashes in `freeze.json` match the files read. Exact values
are recorded in `freeze-provenance.json`.

The calculation ends before `R_(D+2)=R28`, which ties `G2` to later entries
of the same finite arrays. It does not solve `A8`, `B20`, remaining R/J/H
rows, or profile/source hypotheses. Accordingly, this verifies only the
finite-prefix compatibility statement for the two specified marked-root
positions.
