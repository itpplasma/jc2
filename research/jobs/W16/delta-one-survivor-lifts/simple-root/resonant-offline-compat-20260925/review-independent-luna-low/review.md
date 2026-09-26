# Independent review: resonant simple-root off-line prefix

**Disposition: PASS WITH SCOPE.** The frozen exact prefix and the general Taylor identities checked below are correct. The result exhibits compatibility through the first off-line support test for one `d=6,h=2,k=3` control. The displayed extension then fails the global power row and the Jacobian row. This establishes neither a full-array solution nor a parameter-uniform obstruction.

## Freeze and evidence

The frozen base commit `117ed60745402fe6964669866bd2287c9da192d9` equals current `HEAD`. SHA-256 recomputation matches every input, result, verifier, and candidate-patch digest in `freeze.json`. The author's `verify_prefix.py` runs successfully. I also independently expanded the rational polynomials with exact SymPy arithmetic (not by importing the verifier): `deg(W0)=7`, `deg(W1)=5`, the displayed W1 coefficients agree, and the residuals for J0, J1, and C0 vanish. The line collision values agree at `t=1,-1`.

## Taylor identities

With `P=p+xr+x^2U+...` and `Q=q+xv+x^2V+...`, expansion of `P_s Q_t-P_t Q_s=κ` gives at orders zero and one

```text
r q' - p' v = κ,
2U q' - 2p' V + r v' - r' v = 0.
```

Writing `W=Q^h-λP^k=W0+xW1+x^2W2+...`, the exact chain-rule identity is

```text
P_s W_t-P_t W_s = h Q^(h-1)(P_s Q_t-P_t Q_s).
```

Its coefficients at orders zero and one are precisely C0 and C1 as stated in the packet. In particular, C1's right side is the linear coefficient of `hκ(q+xv+...)^(h-1)`. This uses the same pair and introduces no independently selected mate.

For the claimed top power relation, write `W(s,t)=sum_j g_j(s)t^j` with `deg_t W<=w`. The coefficient of `t^w` on the line `s=a` is `g_w(a)`; the ODE shape in the frozen simple-root profile gives `g_w(s)=const*(s-a)^(mL+1)`. Thus `g_w(a)=g_w'(a)=0`, and the coefficient of `t^w` in the first normal Taylor coefficient `W1` is `g_w'(a)=0`. This is a necessary first-order support condition; it does not supply the higher coefficientwise support equations.

## Exact prefix and its boundary

The exact control has `W0=q^2-p^3` of degree 7 and `W1=2qv-3p^2r` of degree 5, so `[t^8]W1=0`. Exact calculation gives `r q'-p'v=1`, `r W0'-p'W1=2q`, and J1 residual zero for the displayed U,V. The collision `(p(1),q(1))=(p(-1),q(-1))=(95/64,11/8)` also checks.

The literal membership witnesses are valid in `I=C[t,st,s^2t,c]`: the univariate terms are in `C[t]`; terms multiplied by `c` are in `(c)`; and the two added high monomials are `(s^2t)^3t^9` and `(s^2t)^4(st)t^13`. Hence this is an actual same-source polynomial extension with the advertised line jets.

For this particular extension, exact expansion gives zero coefficients at `t^36,t^35,t^34` in `Q^2-P^3` and the nonzero coefficient `-193599756288*s^18/18420660721` at `t^33`. As `w=8`, this is the first nonzero forbidden coefficient scanning downward from the top. The Jacobian residual has `[s^2 t^0]` equal to `-70424856/6974881`, after its `s^0` and `s^1` coefficients vanish. These failures belong to the chosen extension and do not show the prefix equations have no other extension.

The `proof_context.py status` and `dispatch` commands show the overall W16 scheduling state; this new packet is not yet a registered `proof_context.py job` identifier. No authoritative graph, queue, or PLAN state was changed.
