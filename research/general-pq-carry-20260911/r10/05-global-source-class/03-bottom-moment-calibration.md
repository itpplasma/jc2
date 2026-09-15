# Bottom moment: a nonhorizontal residue, not a polynomiality obstruction

Decision: FOLLOW THROUGH with the marked object; reject the unmarked
Gauss-Manin identification. Status: AUTHOR PROOF; no project promotion.

## Source provenance

R9-05 note `01-bottom-affine-moment-independent-gpt-5-6-sol-20260915.md`,
blob `cd3e2daf85956f7fc5a666eb824cbc991dcd653a`, independently reconstructed
below. Its `06-single-sheet-global-residue-transfer-gpt-5-6-sol-20260915.md`,
blob `ed0e536ff45583b3379a2e7191394e1783893e15`, supplies a useful global
root-cover construction, not an infinity-vanishing theorem. Both were read
on worker/r9-05-h10-universal-20260915, not silently promoted.

## 1. Exact residue calculation with the right base

Let F,G be Laurent polynomials in t with polynomial coefficients in u,

    J_(u,t)(F,G)=-h*kappa*t^(rho-h-1),
    a=rho-h>0, d=h*m*V>0,
    F=tau*t^-d U, U in k[u][[t]], U(u,0)=1.

Choose the scalar tau^(a/d) after finite scalar extension. Put

    q=a/d, F^q=tau^q*t^-a*U^q,
    M(u)=Res_(t=0)(G F_t F^q dt).

Only finitely many coefficients contribute. Formal differentiation gives

    partial_u(G F_t F^q)-partial_t(G F_u F^q)
      =(G_u F_t-G_t F_u)F^q=-J(F,G)F^q.

The residue of a t derivative is zero, so

    M'(u)=h*kappa*tau^q.                                (1)

For the exact H6 deck action sigma(u,t)=(zeta^-rho u,zeta*t), zeta^h=1,
F,G are invariant and the chosen F^q has character zeta^-a. Consequently

    M(zeta^-rho u)=zeta^-a M(u).

With gcd(rho,h)=1, this eliminates the additive constant for h>1, but
not for h=1. Thus

    M=h*kappa*tau^q*u+c0,   c0=0 if h>1.                (2)

This proof uses no global rational interpretation of the formal F^q.

The geometric base here is u, NOT P. On the algebraic root cover making
F^q rational, the ambient one-form lambda=G F^q dF satisfies

    d lambda=-J(F,G) F^q du wedge dt.                    (3)

Its t-residue changes because of this curvature. Along a fibre of F, dF=0;
lambda does not become the source form dQ on that fibre. Therefore (1)
is not a nonzero derivative of the zero class [dQ] on the P-generic fibre.
Conflating those two relative projections would be an invalid step.

## 2. Homogeneous additions do not eliminate the slope

For a homogeneous addition G -> G+c F^lambda with c independent of u,
whose chosen branch is a legitimate Laurent series, the added residue is

    c Res(F_t F^(lambda+q) dt).

If lambda+q+1!=0, it is the residue of an exact derivative and is zero.
At the resonance lambda+q+1=0 it is

    c Res(dF/F)=-c*d,

which is constant in u. Thus every such mode preserves M'. In particular,
adding any polynomial in F leaves M itself unchanged, since q>0.
This invariance alone is not a contradiction: the forced affine moment
can be produced by an actual polynomial mate.

## 3. Exact plane-automorphism controls

For every N>=1 use the ACTUAL Keller automorphism

    P=x+y^N, Q=y, kappa=1.

Under the same source substitution x=1+u*t^rho, y=t^-h,

    F=1+u*t^rho+t^(-hN), G=t^-h,
    J(F,G)=-h*t^(rho-h-1), tau=1, q=(rho-h)/(hN).

Direct coefficient extraction gives

    M=rho*u-h*N*[t^(hN+rho)]
             (1+t^(hN)+u*t^(hN+rho))^q
     =h*u+c0.                                           (4)

The coefficient linear in u is q, and no higher u power reaches the
selected order. The constant can occur only if hN divides rho. For
h>1 and gcd(rho,h)=1 this is impossible. For h=1,

    c0=-N*binom((rho-1)/N,1+rho/N) if N divides rho,
    c0=0 otherwise.

Exact independent checks give

| h | rho | N | M(u) |
|---|---|---|---|
| 1 | 2 | 2 | u+1/4 |
| 2 | 3 | 2 | 2u |
| 3 | 5 | 2 | 3u |
| 1 | 3 | 3 | u+1/3 |
| 1 | 5 | 2 | u |

These controls satisfy the displayed bottom/deck/source hypotheses.
They do NOT satisfy the nontrivial coprime m,n common-power corner
hypotheses, and are not counterexamples to a theorem retaining those
extra marks. They refute the narrower inference

    polynomiality => M'=0.

The affine bottom moment is therefore a necessary source statistic, not
by itself a nonzero obstruction class modulo every allowed completion.

## 4. How it fits the replacement

The invariant M' is a linear functional of the full Jacobian equations
(after adjoining the selected formal root coefficients). It can be used
as a row in a marked source complex, but must be paired with an independent
restriction on the realizable M-vector from the opposite endpoint.
No such universal restriction is proved by (1).

The unweighted global residue theorem can annihilate the relevant deck
character. R9-05 correctly retains it through a finite jet sheet selector.
The companion `03a-sheet-selector-pole-budget.md` proves a lower bound on
that selector's required pole divisor. This explains a concrete cost of
replacing a chart residue by a genuine global residue without assuming
that all infinity contributions vanish.
