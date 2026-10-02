# Punctured-family exactness control

Source base: d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa. The initial bare git diff hash omitted staged root edits and is invalid as a full freeze. Full tracked worktree patch against HEAD is recorded in the lead handoff; root staged inputs remain untouched.
This is an exact non-Keller countercontrol, not a counterexample to JC2.

Let F=x^5(1+x^3)y^2-1 and t=F+1. Every fibre C_t with t in C* is smooth: F_y=0 would require x=0, 1+x^3=0, or y=0, all incompatible with t nonzero.
On C_t the differential relation gives

    d[x(1+x^3)y]=-(3/2)y dx,
    xdy=d[(5x+2x^4)y/3].

Set q=-x(1+x^3)y/3. Direct differentiation gives J(F,q)=-(F+1), so on C_t

    dx/F_y=d(q/t).

The relative primitive q/t is algebraic on the entire punctured base, in C[x,y,1/(F+1)]. Thus simultaneous algebraic exactness of the natural plane residue differential on every smooth fibre, and simultaneous exactness of xdy, do not force genus zero.

Indeed W=x^3(1+x^3)y gives W^2=t(x+x^4). The degree-four polynomial has four distinct roots, so its smooth projective model has genus one. The projective holomorphic differential dx/W is nonzero and cannot equal df for any rational f: a pole of f produces a pole of df, hence a pole-free df forces f constant. This differential differs from the plane residue differential dx/F_y=dx/(2x^2W), which is meromorphic at the omitted points and exact.

First missing source row: J(F,q) is -t, rather than a nonzero constant globally. The polynomial q is a normalized mate only fibre by fibre; the relative primitive q/t requires a localization. On the omitted fibre t=0 this denominator fails, and that fibre is singular/nonreduced. Consequently the control refutes the punctured-family exactness-to-genus bridge, while preserving any theorem that actually uses constant-J extension across the whole base.

The pencil producer independently supplied q and J; the adversarial lead independently derived both differential identities and the genus-one projective model. This is reconstruction, not yet a root-promoted theorem. No source-status registry is changed.

## Independent review freeze

Reviewed producer artifact: research/jobs/B0/sol-global-pencil-20261002/sol-curve-control.md, SHA256 d618b54dd3cf98b96c5996d7bbf67d61bbf2371107cf998e71d9463dcc43f230. Base d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa; full tracked patch from git diff --binary HEAD SHA256 fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825. Independent reconstruction above verifies exactly the scope selected canonical plane residue plus area exact on all regular fibres implies genus zero is false. PASS for this scope; no Keller-source exclusion or promotion.
