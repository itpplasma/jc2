# Independent Luna Low audit: cubic-root full-array continuation

**Disposition: FIRST GAP.** The claimed full-slice obstruction is not established by the submitted packet because the (C_2\ne0) elimination, which is needed to reduce to the audited (C_2=0) continuation, has an unsupported recurrence step. This is a proof gap, not a demonstrated counterexample. Scope is the frozen normalized slice (d=6,h=2,k=3), (G_2=G_3=0), (ho\ne0).

## Freeze and computation

The recorded result, verifier, and patch SHA-256 values match `freeze.json`:

- result: `0fd4d45d9973fe6007735297375ce0353234106f487d0c5888c79f3891160ce7`
- verifier: `4ad6f7e38c7dde80b5398e22eb96401b3b2ee8ce24c8d0ee482525a60a7fa2f3`
- patch: `7c3e2138a56a73b3064c368d21bc8ea35b9584dd7942a86bf248476a49131875`

The base commit `a71c1c3b97618b502ab90ccf5fa34847ddbfddf3` exists. `git apply --check --reverse` succeeds against the present frozen packet, and the requested verifier exits 0 with all three PASS lines. The verifier checks the displayed (C_2=0) row reductions and eliminants on its chosen formulas. Its (C_2\ne0) portion only checks the scalar identity (3/2-5/6=2/3) and an algebraically tautological rewriting of the asserted root comparison; it does not construct or check the alleged recurrence from the array rows.

## First gap: (C_2\ne0) eliminant

At `result.md` lines 34–40, the packet says the formal-root coefficient recurrence “at (N=29)” is

```text
60*A_0*F_30 + 50*A_2*F_28 = 0,
```

and therefore (F_{30}=-(5/6)(A_2/A_0)F_{28}). The displayed recurrence is not derived. In the ordinary coefficient indexing for (F^2=A^3), a term involving (F_{30}) is in coefficient (z^{30}), not (z^{29}); the packet may be using a different recurrence, but it does not state one. The verifier does not expand a coefficient of (F^2-A^3), incorporate (F_{19},\ldots,F_{27}=0), or show how the (A_i) and (F_i) terms other than the two displayed cancel. The subsequent (R_{30}) relation (F_0F_{30}+F_2F_{28}=0) is plausible from (B^2-F^2=z^{28}G), but it cannot be compared to an unproved first equation.

The prior low-jet review establishes (A_2=C_2x^{15}) and the stated (A_3,B_2,B_3), but explicitly leaves (C_2) free. No reviewed result supplies this missing high-root recurrence. Until the recurrence is derived from the complete same-array rows, the argument has not excluded (C_2\ne0), so the asserted universal fixed-slice no-array conclusion does not follow from the (C_2=0) computation alone.

**Smallest repair:** give the exact root coefficient recurrence being used, with its correct coefficient index and all nonzero terms shown, derive the asserted relation using the stated vanishings and same-array rows, and add that derivation to the verifier (or provide an independently checkable exact symbolic certificate). Then rerun review on the corrected frozen packet.

## Remaining checks and scope

I did not find a decisive issue in the stated (C_2=0) chain from the submitted exact certificate: it computes (R_4\ldots R_9), the differentiated-power syzygy and Jacobian reductions, the two (m=8) polynomiality/Jacobian eliminations, and the (R_9/J_9) kill of (A_8=\xi x^6); it then uses the degree bound (\deg_zG=8) in the (m=10,11,12) tail. This validates those scoped algebraic computations as presented, conditional on (C_2=0). It does not repair the missing branch elimination.

The computation is a symbolic algebra certificate, not an independent proof of any step it merely assumes. Even after repair, the result only excludes arrays in the stated fixed normalized slice; it does not imply source transfer, W16, or JC2. Literal membership rows are unnecessary if the full same-array power/Jacobian obstruction is proved.
