# Exact no-go for additive Parshin residues of polynomial source 2-forms

21 October 2026. Source read: JC2 `PLAN.md` §5 and `docs/global-mechanism-ideas-20261021.md`, GM-04, on main near `edccd998ade97e35abaa3bcc4900430e2fa5fd00`.

**Verdict: a precise proposed GM-04 producer is REFUTED.** The two-dimensional (iterated) residues of every polynomial source 2-form `g(x,y) dx ∧ dy` vanish at **each individual smooth complete flag**, not only after summing flags. A ledger built only from these additive double residues has zero entries, hence cannot yield a nontrivial E-versus-W compensation.

**BEFORE/AFTER:** surviving hypothetical noninvertible Keller sources: **unchanged**. Candidate bridge: GM-04 restricted to additive two-residues of `g(x,y) dx∧dy`, including `dP∧dQ`, is rejected. This result does **not** reject higher tame symbols, `dlog` forms with rational coefficients, Camacho–Sad indices, or an algebraic-global obstruction built from non-residue data. Author proof with an exact symbolic spot check; no independent review or proof-graph promotion.

## Statement

Let `k` be a characteristic-zero field, `S=k[x,y]`, and `Y` any smooth complete surface model of `k(x,y)`. At a complete flag `p∈E⊂Y`, use local parameters `t,z` (or a branch after resolving any non-normal-crossing point). For **every** polynomial `g∈S`,

```
Res_(p,E) (g(x,y) dx∧dy) = 0.
```

More generally, `Res_(p,E)(dη)=0` for every rational 1-form `η` of `k(x,y)`. Consequently for any rational functions `P,Q`, `Res_(p,E)(dP∧dQ)=0` individually at every such flag.

## Proof (not relying on global reciprocity)

Define the polynomial `G(x,y)=∫_0^y g(x,s)ds`, whose coefficients lie in `k` because `char k=0`. Then

```
g(x,y) dx∧dy = d(-G(x,y) dx).
```

Pull this rational identity back to the two-dimensional local field at the flag, written `k(p)((z))((t))` for a rational point (or its finite coefficient-field analogue). Expand `η=A(t,z)dt+B(t,z)dz`. Exterior differentiation gives

```
dη=(∂_t B - ∂_z A) dt∧dz.
```

The coefficient of `t^(-1)z^(-1)` in `∂_t B` is zero: differentiating `t^n` can yield `t^(-1)` only from `n=0`, whose derivative is zero. Likewise the coefficient of `z^(-1)` in `∂_z A` is zero. Thus the two-dimensional residue of `dη` vanishes **flagwise**. This remains true on blowups since a rational primitive pulls back to a rational primitive. For `dP∧dQ=d(PdQ)` take `η=P dQ`. QED.

The *single* curve residue `Res_E(g dx∧dy)` need not vanish: it is an exact differential along the normalization of `E`, which has zero *point* residues. This distinction prevents treating a nonzero one-step residue as a Parshin obstruction.

## Exact worked control: a boundary flag with nonzero simple residue

Take the birational chart `x=1/t, y=t z` in `k(x,y)=k(t,z)`. Then

```
dx∧dy=-(1/t) dt∧dz.
g=1+x²y=1+z/t.
g dx∧dy=-(t^(-1)+z t^(-2)) dt∧dz.
Res_(t=0) (g dx∧dy)=-dz,  but Res_(t=z=0)=0.
```

By contrast,

```
dlog x∧dlog y = -(dt/t)∧(dz/z)
Res_(t=z=0)(dlog x∧dlog y)=-1.
```

Thus there **are** nontrivial higher residues of logarithmic rational forms; the no-go uses the **rational exactness** of the specified polynomial source two-forms.

## Additional target-log blind spot (same elementary argument)

For a **finite** list of affine missing divisors E with image curves Gamma_E on the target, choose generic constants c,d in k so that neither P-c nor Q-d vanishes identically on any Gamma_E. Then both P-c and Q-d are units in every corresponding DVR O_E. Consequently

```
Res_E( dlog(P-c)∧dlog(Q-d) ) = 0
```

as a rational 1-form on E, and all its iterated residues are zero. This is because the exterior derivative of a unit has no transverse logarithmic pole at the generic point of E. A generic target-only logarithmic ledger is therefore also blind to **affine missing divisors**. This does not apply to source-marked `dlog x∧dlog y`, because `x,y` may have nonzero valuations at E, or to non-generic target shifts deliberately supported on an image curve. The latter must still give a new coupling and not just the known divisor/tame-symbol reciprocity.

## Consequence and stop condition

- The proposed GM-04 ledger with entries `Res_(p,E)(g dx∧dy)`, `g∈k[x,y]`, is identically zero component-by-component. It cannot be the missing sign, positivity, or finite-boundary/global-infinity coupling.
- The constant-Jacobian hypothesis adds no information to these residues: `dP∧dQ=κ dx∧dy` is rationally exact for every polynomial pair and for every rational `P,Q`.
- A changed premise would use genuinely **non-exact rational** 2-forms (for example `dlog f∧dlog h`) or higher tame symbols, with the original `x,y,P,Q` marks, and must demonstrate a new constraint beyond the Weil/Parshin reciprocity identities themselves. Do not infer such a constraint from nonzero residues alone.
- The ordinary foliation-index/self-intersection route and the unresolved global source-at-infinity bound are untouched. No new restriction on any hypothetical Keller profile follows.

Reproducible symbolic sanity check: `check.py`. The universal proof above, not the finite check, carries the result.
