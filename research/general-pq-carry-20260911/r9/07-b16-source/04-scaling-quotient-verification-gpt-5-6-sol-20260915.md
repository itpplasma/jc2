# R9-07 scaling quotient verification for the fixed source fibre

Status: AUTHOR PROOF of the finite degree-zero reduction, reconstructed from the registered residual-module theorem. This note does not assert source-fibre emptiness.

## Input actually used

The registered node `direct-resj-miner-exact-presentation-and-b-cubed`, round-6 Lemma 2, proves for every `d>=3` and both leading-root factors that the complete residual algebra

    B_d = R_d/I_d

is finite as a graded module over the image of

    K_d[b,m0],

where

    wt(b)=p=2d-1,
    wt(m0)=d.

This finiteness is an established input independent of the desired fixed-source exclusion. In particular the argument below does NOT assume finite colength, `(CI_d)`, `(Res_j)`, or source-fibre emptiness.

Work componentwise in a field factor of the leading-root algebra; the conclusion is then valid factorwise for both roots.

## Theorem 1: finite degree-zero algebra over one invariant

Localize only at the actual-source unit `b`:

    D_d = B_d[b^(-1)],
    C_d = (D_d)_0.

Set

    chi = m0^p/b^d.

Since `pd-dp=0`, `chi` lies in `C_d`.

Claim: `C_d` is a finite `K_d[chi]`-module.

Proof. Choose homogeneous `K_d[b,m0]`-module generators `v_1,...,v_N` of `B_d`, with degrees `e_i`. Since

    gcd(d,p)=gcd(d,2d-1)=1,

for each `i` there is a unique `n_i` with `0<=n_i<p` and

    e_i+d*n_i == 0 mod p.

Put

    a_i = -(e_i+d*n_i)/p in Z,
    w_i = b^(a_i) m0^(n_i) v_i in C_d.

Any homogeneous degree-zero term in `D_d` arising from `v_i` has the form

    b^a m0^n v_i,
    a in Z, n>=0,
    ap+nd+e_i=0.

Reducing modulo `p` gives `n=n_i+k p`. Since `0<=n_i<p` and `n>=0`, one has `k>=0`; the degree equation then gives `a=a_i-kd`. Therefore

    b^a m0^n v_i = chi^k w_i.

Thus the finitely many `w_i` generate `C_d` over `K_d[chi]`. QED.

No root of `b` is chosen and `m0` is not inverted.

## Theorem 2: exact fixed-source quotient and the m0 split

On `D(b)` define

    psi = c^p/b^(p-1),
    psi0 = (-3)^p xi^2

for the selected leading root. The actual-source target is

    C_d/(psi-psi0).

Because `C_d` is finite over `K_d[chi]`, this fixed-source quotient remains finite over `K_d[chi]`. This is a finite ONE-PARAMETER algebra, not automatically a finite-dimensional `K_d`-algebra.

The two source strata are now exact:

### `m0=0`

At a geometric point of `D(b)`, `m0=0` iff `chi=0`. Hence the special fixed-source algebra

    C_d/(chi, psi-psi0)

is finite-dimensional over `K_d`. This justifies an exact Artinian attack on the zero-source stratum without assuming the desired exclusion.

### `m0!=0`

After localizing at `m0`, equivalently at `chi`, one works in

    C_d[chi^(-1)]/(psi-psi0).

A determinant or relation matrix proved invertible only over the generic field `K_d(chi)` would remove only a Zariski-open subset of this stratum. Every zero of its denominator/minor must still be checked; generic rank alone is not a source-fibre proof.

## Covering consequence

Let `J` denote the fixed-fibre ideal in the residual algebra localized at `b`. To prove `J=(1)` it is sufficient to prove both

    V(J,m0)=empty,
    V(J) intersect D(m0)=empty.

The first is the Artinian `chi=0` problem above and the second is the localized `chi!=0` problem. This is a set-theoretic cover of every actual-source point; no source point is discarded. Over the finitely generated complex algebra, emptiness of the union gives the desired unit ideal by Nullstellensatz.

## What is NOT proved

- Finiteness over `K_d[chi]` does not imply `psi=psi0` has no point.
- Generic emptiness over `K_d(chi)` does not imply emptiness at exceptional `chi`.
- Freeness over `K_d[chi]` is not needed and is not asserted.
- No relation-module rank statement is promoted before its rank-drop fibres are handled.

## PERSISTENCE DECISION

FOLLOW THROUGH. The finite one-variable reduction is noncircular and survives the audit. Next executable step: attack `chi=0` (`m0=0`) at the FIXED value `psi0`, using the exact norm/differential identities and retaining both the coprime half-factor locus and every nonbranch common-root locus.
