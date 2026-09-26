# Independent audit: q=2 even-diagonal opposite-support narrowing

**Verdict: PASS WITH SCOPE.** I found no invalid bridge in the frozen narrowing. The exact weight-zero convolution, endpoint divisibility, linear-jet constant, and membership control are correct. This establishes only the stated conditional narrowing: the endpoint cross terms cannot provide the constant bracket, while the middle opposite-weight terms remain necessary and unresolved. It gives neither a full obstruction nor an exact Keller pair, chart/source admission, or a universal W16 conclusion.

## Frozen inputs and provenance

Audited at base commit `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294` (the checkout HEAD).

- Result SHA-256: `309681c75d706ceede97c7364be869852cd7b62dd6a78930b33be8c3479a92f3` (matches freeze).
- Candidate patch SHA-256: `4c074ef124f11d4afc654fb92f75371cfff72b1968fe2fd95b783a1c0a9f374a` (matches freeze).
- All four freeze inputs match their recorded hashes: q=2 exact all-rows result, its independent Luna Low review, q=2 weight-residual control, and the q=2 intersection/B2 adapter.
- Read current `AGENTS.md`, the dispatched job context, and `docs/agent/rules.md` lead-synthesis section. No candidate, queue, graph, or plan state was changed.

## Audit calculations

For positive even weight `p=2n`, the q=2 all-row condition gives divisibility of `C_p` by `(z+1)^n`, while parity gives the same multiplicity at `+1`. Since `deg C_p<=p=2n`, either `C_p=0` or `C_p=c(z^2-1)^n`. The terminal coefficient makes `C_p` nonzero. Under the weight convention `C_p(z)=sum_j c_j z^j` and monomial `X^((p+j)/2)Y^j`, this converts to `P_p=c X^n(T-1)^n=cH^n`; likewise `Q_s=c'H^(s/2)`. Their Poisson bracket vanishes exactly.

A monomial in weight `nu` has `X` exponent `(nu+j)/2`; one in weight `1-nu` has exponent `(1-nu+ell)/2`. Their bracket determinant is

`((nu+j)ell - j(1-nu+ell))/2 = (nu*ell-(1-nu)j)/2`,

and the resulting monomial is `T^((j+ell-1)/2)`. Thus all and only terms with `j+ell=2r+1` contribute to `[T^r]`, with the parity/integrality conditions in the result. Every weight pair satisfying this is retained. A constant bracket has weight zero, so its complete zero-weight slice is the displayed sum over all `nu`; the other weight slices must also vanish for a full bracket-one pair.

For the endpoint, write `p=2n`, `H^n=X^n(T-1)^n`, and `2b-ell=1-2n`. Differentiating against `X^bY^ell` gives

`{H^n,X^bY^ell}= n*T^((ell-1)/2)*(T-1)^(n-1)*(-ell+(ell+2n-1)T)`.

Here `ell` is odd and `ell>=2n-1`, so every term is divisible by `T^(n-1)=T^((p-2)/2)`. Since `p>=Dh>=8`, its constant coefficient is zero. Antisymmetry gives the same conclusion for the other endpoint with `s`. This does not eliminate their positive powers or any middle summand.

The constant coefficient of the full weight-zero slice is the coefficient of `X^0Y^0` in `{P,Q}`. By the weight rule, only weight-zero bracket terms can contribute it; equivalently it is the determinant of the linear jets, `P_X(0)Q_Y(0)-P_Y(0)Q_X(0)`. Hence it equals the actual `J(P,Q)(0,0)`.

For the control, `H=B` belongs to `C[Y,Z,B]`; so do `P=H^n+H` and `Q=H^m+Y`. They are source polynomials in `C[X,Y]`, lie in the exact conditional intersection ring, and therefore satisfy every q=2 membership row by the verified adapter. Since `H=X^2Y^2-X`, their terminal coefficients are `X^(2n)=X^p` and `X^(2m)=X^s`. Finally,

`{P,Q}={H^n,Y}+{H,Y}= (nH^(n-1)+1)(2XY^2-1)=(nH^(n-1)+1)(2T-1)`.

At the origin this is `-1`, and for `n>=2` it is nonconstant. Thus it repairs the scalar row while failing the full constant-bracket requirement, exactly as scoped.

## Scope boundary

The control is not claimed to solve the positive-power equations or the nonzero-weight bracket slices. The conditional intersection adapter does not establish actual chart admission. Source and cover fields remain distinct. No full-profile exclusion, source-side admission, universal W16 result, or JC2 conclusion follows.
