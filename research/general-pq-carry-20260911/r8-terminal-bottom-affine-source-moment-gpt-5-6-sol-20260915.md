# R8 terminal: a universal affine source moment from the translated constant bottom

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This theorem uses only the reviewed translated endpoint interface and the exact
monomial Jacobian. It does not assume H9/H10 terminal emptiness. Its purpose is
to provide a universal opposite-source normalization when an H5-type second
plane face is unavailable.

## 1. Setup

Use the translated H6 spectral pair

    F,G in C[u,t,t^-1],
    J_(u,t)(F,G)=-h kappa t^(a-1),
    a=rho-h>0,       kappa!=0,                            (1)

with constant bottom face

    F=tau_m t^(-h m V)+higher t powers,
    tau_m!=0.                                             (2)

Here `1<m<n` are coprime and `V>0` is the standard top y-coordinate carried
by the bridge. Choose the formal bottom branch of the fractional power

    F^q,       q=a/(h m V),                               (3)

so that

    F^q=tau_m^q t^(-a)(1+O(t)).                           (4)

All statements may be made over the finite coefficient extension containing
the chosen scalar root `tau_m^q`.

Define

    M(u)=Res_(t=0) [ G F_t F^q ],                          (5)

where `Res_(t=0)` means the coefficient of `t^-1`.

## 2. Exact derivative

For any scalar q the product rule gives

    d_u(G F_t F^q)-d_t(G F_u F^q)
       =-F^q J_(u,t)(F,G).                                (6)

The residue of a Laurent t-derivative is zero. Hence (1),(4)--(6) give

    M'(u)
      =h kappa Res_(t=0)[t^(a-1)F^q]
      =h kappa tau_m^q.                                   (7)

Therefore

**Theorem 1 (bottom affine source moment).**

    M(u)=h kappa tau_m^q u+c0                             (8)

for one scalar `c0`. In particular the slope is nonzero.

This is an identity of the COMPLETE pair; no truncation of G, source row, or
negative block has been made.

## 3. Deck character fixes the integration constant when h>1

The translated chart retains the diagonal deck action

    (u,t)->(zeta^(-rho)u,zeta t),       zeta^h=1.          (9)

The complete F,G are invariant. Differentiating the invariance of F shows

    F_t(zeta^(-rho)u,zeta t)=zeta^-1 F_t(u,t).             (10)

The bottom branch (4) is uniquely characterized by its leading term. Since
`a=rho-h`, uniqueness gives

    F^q(zeta^(-rho)u,zeta t)=zeta^-a F^q(u,t).             (11)

Thus the integrand in (5) has character `zeta^(-a-1)`. Comparing its `t^-1`
coefficient on both sides gives

    M(zeta^(-rho)u)=zeta^-a M(u)=zeta^-rho M(u).           (12)

If `h>1`, coprimality `gcd(rho,h)=1` supplies a deck root with
`zeta^-rho!=1`. Substituting (8) into (12), the linear term has exactly the
required character while the constant term has trivial character. Therefore

    c0=0.                                                  (13)

**Corollary 2 (pure linearity for nontrivial deck).** For `h>1`,

    M(u)=h kappa tau_m^(a/(hmV)) u.                        (14)

For `h=1` the deck is trivial and the additive constant remains an honest
endpoint constant; it is not discarded.

## 4. Why this is useful

The universal H10 finite-place theorem supplies, after complete homogeneous
resonance subtraction, a polynomial source primitive

    C'-theta(H'/H)C=z^(a-1).                              (15)

Equation (14) is a second, opposite-end source primitive on the SAME global
pair, but one that exists for every translated corner and does not require an
H5-specific polar polygon. Any terminal completion must realize both (14)
and (15), together with the exact U1 high/low root projections.

Unlike a local rational contact inverse, (14) carries the original nonzero
Jacobian scalar and exact deck character. In the nontrivial-deck case it has
NO free additive constant. Thus it is a natural normalization for a stacked
source-cokernel or adjoint calculation when the one-row Lag invariant is
nonpositive.

The theorem alone does not yet identify which finite-place coefficient of C
is the same linear functional as (14); that coupling through the two U1 root
projections is the next step.

## Controls

- `kappa=0` removes the forced slope, as it should.
- For `h=1`, no false constant elimination is made.
- The root `tau_m^q` is a fixed nonzero scalar branch; changing it rescales the
  nonzero slope but cannot make it zero.
- Negative Laurent rows are part of the residue in (5); none are omitted.
- Deck invariance is used only for the character of a function already known
  to come from the translated polynomial pair. It is not used as a substitute
  for polynomial descent.
