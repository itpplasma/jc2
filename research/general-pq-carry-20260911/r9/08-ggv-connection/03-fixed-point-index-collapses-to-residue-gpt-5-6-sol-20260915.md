# R9-08 failed global path: rational fixed-point index adds no new equation

Status: AUTHOR DERIVATION / FAILED INFERENCE. Scope is the m=0 mixed scalar hypotheses. This reconstructs the fixed-point index identity directly from the odd map; it does not import the unregistered dynamical theorem as a proved result.

Take the odd rational map on `y=x^2`

`f(x)=-Z(x)=x-1/[2x T(x^2)]`.

Then

`x-f(x)=1/[2xT(x^2)]`, hence
`dx/(x-f(x)) = 2xT(x^2) dx = pi^*(T(y)dy)`, `pi(x)=x^2`.   (R9.3.1)

The finite fixed points are exactly the lifts of finite poles of T, i.e. contacts and simple-A noncontacts under the reviewed contact classification.

At a contact alpha, pi is unramified and (R9.3.1) shows that the holomorphic fixed-point index at either lift equals `Res_alpha(T dy)=i_alpha`.

At a simple-A noncontact the full-solution critical order is positive, so the fixed point is superattracting and its index is `1/(1-0)=1`. There are two lifts of every such location.

At infinity the multiplier obtained from `T~theta/y` is

`lambda_inf=2theta/(2theta-1)`,

so its simple fixed-point index is

`1/(1-lambda_inf)=1-2theta`.

The rational fixed-point theorem therefore reads

`2 sum_contacts i_alpha + 2s + (1-2theta) = 1`,

or equivalently

`sum_contacts i_alpha = theta-s`.                         (R9.3.2)

But (R9.3.2) is exactly the ordinary residue theorem for `T(y)dy`: the contact residues plus the `s` residue-one simple-A poles plus the residue `-theta` at infinity sum to zero.

Therefore the global holomorphic fixed-point-index formula does not produce a new source equation. Its nontrivial dynamical strengthening can only come from orbit-tail information (as in the unregistered Epstein route), not from the index sum itself.

## Falsifier outcome and route decision

The proposed fixed-point-index fallback collapses identically to an already-known residue identity. It cannot close `h>=2` or `h=1,s>=3`.

**PIVOT TO FALLBACK A/B.** Next executable step: audit the one-contact and Laguerre reductions and derive an exact canonical-infinity recurrence. The target is a uniform coprimality/termination theorem, not another global degree count.
