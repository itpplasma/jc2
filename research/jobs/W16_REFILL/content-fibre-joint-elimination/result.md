# Content-fibre joint-elimination lead synthesis

## Scope and conclusion

This packet synthesizes the seven W16_INTEGRALITY capsules in
`W16_REFILL/content-fibre-joint-elimination`. It is conditional on the reviewed
selected strict q=1 source carrier and the exact same-pair hypotheses in the
referenced inputs. It does not establish source admission, literal-ring
integrality, or W16/JC2. The package remains open: the fibre constraints and
ODE-level profiles give genuine narrowing, but no full nonzero-J pair is
excluded or constructed.

The governing reviewed result is the joint content-fibre coefficient theorem
in `research/jobs/W16/strict-source-obstructions/continuation-20260925/multiple-vertical-fibres/result.md`,
independently passed in its conditional scope. For disjoint content sets
`V_P,V_Q`, with squarefree products `Pi_P,Pi_Q`, it gives

```text
Pi_P^2 Pi_Q | P_j,  Pi_P Pi_Q^2 | Q_j       (j>=2),
Pi_P^2 | P_1,       Pi_Q^2 | Q_1,
Pi_P | P_0,          Pi_Q | Q_0,
Pi_P | (P_0' Q_1-kappa),
Pi_Q | (Q_0' P_1+kappa).
```

At a P-zero fibre `a`, `Q(a,t)=c_a t+e_a` and `P_s(a,t)=kappa/c_a`;
at a Q-zero fibre `b`, `P(b,t)=c_b t+e_b` and
`Q_s(b,t)=-kappa/c_b`. Both sets are disjoint. The empty-product boundary
`Pi=1` is explicit: these product divisibilities then give no restriction.

## Capsule outcomes

1. **Single content root.** At `a in V_P`, the reviewed vertical-content
   identity gives `xi_0^d=C r^(epsilon+1)` and the content-root order
   `ord_a(xi_0)>=2`. For strict delta one, `epsilon=1`, so
   `d | 2 ord_a(r)` and `ord_a(r)>=d`. Intersecting with the reviewed ODE
   classification sharpens this at ODE level: for odd `d`, a nonconstant
   profile has one root of order `2d` or `3d`; for even `d`,
   `r=c R^(d/2)` and a content root must have normalized multiplicity
   `n>=2`, within the classified multisets for `deg R=3,4,5,6` and the
   shared-root position conditions. These are necessary conditions, not a
   full-array exclusion.

2. **Delta-one content budget.** The reviewed content theorem gives
   `ord_a(r)>=d` at every content root; since `deg_s r<=3d`, there are at most
   three distinct content roots. ODE profiles with a normalized simple root
   cannot carry content there. The even-degree multisets that permit a content
   root are `[3]`, `[4]`, `[3,1]` at its triple root, `[5]`, `[6]`, `[5,1]`
   at its 5-root, `[4,1,1]` at its 4-root, and `[3,3]` at either root,
   subject to the shared ODE position constraints. The selected `[3,1]`
   one-bottom-zero source branch has a separate reviewed exclusion; ODE
   compatibility alone is not source compatibility.

3. **Content versus marked ODE root.** On a content fibre,
   `P=(s-a)U` and exact Jacobian give `U(a,t)Q_t(a,t)=kappa`, forcing both
   factors to be nonzero constants in `C[t]`. At a regular simple root of the
   forced equation `2 S Z'+S'Z=eta`, evaluation gives `S'(a)Z(a)=eta`, so
   `Z(a) != 0`; a regular solution cannot occur at a multiple root of `S`.
   No supplied identity connects this ODE value to the transverse factor
   `U(a,t)`. Thus the marked-root/content-root coincidence remains open.

4. **Power values at a content root.** For `a in V_P`, the exact fibre data
   give `W(a,t)=(c_a t+e_a)^h`, hence the prescribed binomial values through
   degree `h` and zero values above `h`. The reviewed vanishing of the global
   top coefficient at a content root forces `w>h`. The restricted power
   identity holds with
   `A(a,z)=0`, `B(a,z)=z^(q-1)(c_a+e_a z)`, and
   `G(a,z)=z^(w-h)(c_a+e_a z)^h`; indeed `D+w-h=h(q-1)`. The specialized
   exact-Jacobian row is `E(a,z)=kappa*z^N`. This is a local control only; it
   does not produce global coefficient arrays satisfying all membership rows.

5. **Literal membership rows.** For `j>=2`, put
   `U_P=Pi_P^2 Pi_Q` and write each t-coefficient `a_l=U_P*ã_l` for `l>=2`.
   The exact row is

   ```text
   H_j^P(u)=U_P(1/u) H~_j^P(u) in C[u].
   ```

   If `kappa_P=deg U_P` and
   `U_P(1/u)=u^(-kappa_P)U_P^*(u)` with `U_P^*(0)!=0`, this is equivalent to
   `ord_(u=0)(H~_j^P)>=kappa_P`; all coefficients below that order must
   vanish. The analogous Q condition uses `U_Q=Pi_Q^2 Pi_P`. These coupled
   jet conditions are real additional constraints. The individual degree
   envelopes for nonzero rows are slack relative to the multiplicity budget
   (`|V_P union V_Q|<=3`, and `d>=3`, `p,q>=6`); zero rows give no such bound.
   The simultaneous exact H rows have not been eliminated against the full
   power/Jacobian system, so no conclusion that they do or do not sharpen the
   budget is claimed.

6. **Boundary control.** No exact finite same-pair control with `Pi!=1` was
   found, and no contradiction was proved. The available `kappa=0, Pi=1`
   control is outside the target. The nonzero-kappa prefix reaches the first
   power row, `E_0/E_1`, the ODE, and top membership rows, but its lower
   coefficients do not establish the required content fibre. For the assigned
   `(h,k)=(2,3)` prefix, the next unresolved equations are
   `R_2=[z^2](B^2-A^3)=0` and `E_2`.

7. **Both-sided content.** For `V_P={a}`, `V_Q={b}`, `a!=b`, write
   `P_1=(s-a)^2 U`, `Q_1=(s-b)^2 V`. The cross-fibre slopes and residues require

   ```text
   (b-a)^2 U(b)=c_b,       (a-b)^2 V(a)=c_a,
   P_0'(a)(a-b)^2 V(a)=kappa,
   Q_0'(b)(b-a)^2 U(b)=-kappa.
   ```

   This slice has a compatible prefix: `a=0`, `b=1`, `P_1=s^2`,
   `Q_1=(s-1)^2`, `P_0'(0)=kappa`, `Q_0'(1)=-kappa`. The prefix is not a full
   pair and provides no source counterexample.

## First unresolved bridge and next discriminator

The exact missing implication is from these necessary fibre valuations,
residues, and H-row jets to either (a) incompatibility of the complete
same-pair coefficient system, or (b) a full nonzero-kappa array satisfying
the power identity, every Jacobian row, and all literal membership rows.
The first focused discriminator is to substitute the common ODE data
`R,Z` (and the single residual pair fixing their principal parts) and the
content divisors into every low-u coefficient of the factored H rows, then
couple those equations to `R_2,E_2` and continue through polynomial
termination. Keep both endpoints and the `Pi=1` case explicit; do not infer
critical points from Xi zeros or mix q>1 source and cover fields.

No controller status, proof-graph claim, queue input, or parent conclusion is
changed by this packet. A decisive mathematical exclusion still requires a
fresh independent Luna review before controller promotion.
