# R9-05: independent bottom affine source moment

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

This note independently reconstructs the bottom affine moment demanded by R9-05. It does **not** consume the unregistered R8 note `r8-terminal-bottom-affine-source-moment-gpt-5-6-sol-20260915.md` as an established theorem. That note, recovered at commit `0877255c5fda314caf7ba9a7c43d83a795671531`, is used only as an adversarial cross-check after the derivation below.

## Evidence inputs and exact scope

The registered/reviewed translated bridge supplies, on one global translated pair,

    F,G in C[u,t,t^-1],
    J_(u,t)(F,G) = -h*kappa*t^(rho-h-1),
    ord_t F = -h*m*V,
    [t^(-h*m*V)]F = tau_m != 0,

for `rho>h>=1`, `gcd(rho,h)=1`, `V>0`, and `kappa!=0` in the Keller application. The relevant source is

- `research/general-pq-carry-20260911/r7-jc2-bridge-constant-polar-endpoint-20260915.md`, equations (2)--(3), independently reviewed through proof-graph node `r7-jc2-universal-bridge-author-proofs` at current main;
- `research/general-pq-carry-20260911/r7-jc2-bridge-two-projections-20260915.md`, equation (10), for the diagonal deck action

      sigma_zeta(u,t)=(zeta^(-rho)u,zeta*t),  zeta^h=1,

  under which the actual translated `F,G` are invariant.

No H9/H10 emptiness statement is used.

The initial working-packet commit `7113095db6892ea9126913612d535daf1803209f` lacks the repository-required `Claude-Session` trailer. The first trailer-bearing attempt was blocked before GitHub accepted it; history is not rewritten or force-updated. All later commits use the required trailer.

## The formal bottom branch

Put

    a = rho-h > 0,
    d = h*m*V > 0,
    q = a/d.

At `t=0`, factor

    F = tau_m*t^(-d)*U(u,t),  U in C[u][[t]],  U(u,0)=1.

After adjoining one fixed nonzero scalar `tau_m^q`, define

    F^q := tau_m^q*t^(-a)*U^q,

where `U^q` is the unique formal binomial power with constant term one. This is an ordinary integer-power formal Laurent series in `t`: only the scalar exponent is fractional, while `d*q=a` is an integer. Every residue below depends on finitely many coefficients because `F,G` are Laurent polynomials and `F^q` is bounded below.

Thus there is no use of a global rational function `F^q`, no omitted algebraic pole, and no appeal to a global residue theorem.

## Lemma 1: exact residue derivative

Define

    M(u) := Res_(t=0) [ G F_t F^q ],

with `Res_(t=0)` the coefficient of `t^-1`.

For arbitrary scalar `q`, direct product differentiation gives

    d_u(G F_t F^q) - d_t(G F_u F^q)
      = (G_u F_t-G_t F_u)F^q
      = -J_(u,t)(F,G) F^q.                              (1)

The `q`-dependent terms cancel exactly. Coefficientwise formal differentiation is legitimate in the bounded-below Laurent series ring, and the residue of a `t` derivative is zero. Therefore

    M'(u)
      = -Res_t[J(F,G)F^q]
      = h*kappa*Res_t[t^(a-1)F^q].                       (2)

Since

    t^(a-1)F^q
      = tau_m^q*t^-1*(1+O(t)),

we obtain

    M'(u) = h*kappa*tau_m^q != 0.                        (3)

Consequently

    M(u)=h*kappa*tau_m^q*u+c0                            (4)

for one scalar integration constant `c0`.

This uses the complete pair and therefore automatically includes every negative and middle Laurent row. It is not a finite-window truncation.

## Lemma 2: deck character and the constant for h>1

Because `F` is invariant under `sigma_zeta`, differentiation gives

    F_t(sigma_zeta(u,t)) = zeta^-1 F_t(u,t).             (5)

The factor `U` above is invariant: both `F` and `tau_m t^-d` are invariant because `d=h*m*V`. Hence the fixed bottom branch has character

    F^q(sigma_zeta(u,t)) = zeta^-a F^q(u,t).             (6)

As `G` is invariant, the integrand in `M` has character `zeta^(-a-1)`. If

    G F_t F^q = sum_j c_j(u)t^j,

comparison of the `t^-1` coefficient after applying `sigma_zeta` yields

    M(zeta^-rho u)=zeta^-a M(u).                         (7)

Since `a=rho-h` and `zeta^h=1`, `zeta^-a=zeta^-rho`. Substituting (4), the linear term transforms correctly and the constant satisfies

    c0 = zeta^-rho*c0.                                   (8)

For `h>1`, choose a nontrivial `h`-th root `zeta`. Coprimality `gcd(rho,h)=1` implies `zeta^-rho != 1` for a primitive choice, hence

    c0=0.                                                 (9)

For `h=1` the deck group is trivial, so no such conclusion is available: `c0` remains a genuine constant.

## Scoped theorem

Under the registered translated-bridge hypotheses,

    M(u)=Res_t[G F_t F^( (rho-h)/(h*m*V) )]

satisfies

    M'(u)=h*kappa*tau_m^((rho-h)/(h*m*V)).                (10)

For `h>1`,

    M(u)=h*kappa*tau_m^((rho-h)/(h*m*V))*u.               (11)

For `h=1`, the same nonzero slope holds but an additive constant is retained.

This is an author derivation awaiting registration/review, not a promotion to `PROVED HERE`.

## Adversarial cross-check against the unregistered R8 lead

After deriving (1)--(11), compare with commit `0877255c5fda314caf7ba9a7c43d83a795671531`. Its equations (1)--(14) have the same sign, exponent, scalar power and deck-character conclusion. No discrepancy was found. The agreement is not used as provenance for the proof above.

## What this does NOT prove

It does not identify the finite-end source primitive with a particular endpoint coefficient variable; it does not show the source class is nonzero in the cokernel of the complete residual presentation; it does not prove H9 or H10 emptiness; and it does not justify any one-row source-lag argument when the native lag is nonpositive.

## Persistence decision

**FOLLOW THROUGH.** Reason: the demanded bottom source identity is now independently reconstructed from reviewed inputs with the `h=1` constant retained and `h>1` character elimination proved. The next executable step is to reconstruct the exact finite-end H10 source primitive and its coefficient variables from the retained H10/equality-operator notes, then place that source and the bottom moment in one complete coefficient-ring presentation before any rank or cokernel claim.
