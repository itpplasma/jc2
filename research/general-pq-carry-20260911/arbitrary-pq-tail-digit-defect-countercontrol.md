# Arbitrary-p,q countercontrol for canonical digit-defect production

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independently
audited by the Sol sidecar; independent paper review pending. Original
unrestricted JC2 remains OPEN.

The canonical pre-scalar tail boundary does not, by itself, force the
approximate-root digits onto their proper-power endpoint convolution locus.
This remains true in an infinite family of coprime pairs and even when the
polynomial scalar part has a nonzero Jacobian bracket with the required
source-linear carrier locally. The example is a countercontrol to a proposed
universal tail-to-digit-defect producer, not a Keller counterexample.

## 1. An infinite coprime family

Fix any integer `p>=2` and put

    q=2p-1,   beta=2,   D=t^2,   C_0=c(z)t,
    A=D^p+C_0=t^(2p)+c(z)t,                              (1)

with `c(z)` nonzero. Since `deg_t(C_0)=1<beta`, `D` is the monic
approximate `p`-th root and `C_0` is the only nonzero D-adic digit. Also

    gcd(p,q)=gcd(p,2p-1)=1.                              (2)

The `d=1` proper-power endpoint digit image therefore has no lower nontrivial
gcd-root digit, whereas this model has `C_0!=0`: it is a maximal digit defect
relative to that endpoint locus.

## 2. Exact canonical tail indices

Let

    lambda=q/p=2-1/p.

Use only the Magnus coefficient `a_q=1`, so the formal term is

    A^lambda
      =sum_(n>=0) binom(lambda,n)c^n t^n D^(q-pn).        (3)

After writing `t^n=t^(n mod 2)D^floor(n/2)`, define

    j_n=np-q-floor(n/2)
        =p(n-2)+1-floor(n/2).                            (4)

Then the `n`-th summand in (3) is

    binom(lambda,n)c^n t^(n mod 2)D^(-j_n).               (5)

The first indices are

    j_0=1-2p<0,  j_1=1-p<0,  j_2=0,  j_3=p,              (6)

and `j_n>p` for every `n>=4`. The sequence is strictly increasing. Hence the
polynomial part consists exactly of the `n=0,1,2` terms, while the canonical
negative tail satisfies

    R_1=...=R_(p-1)=0,
    R_p=binom(lambda,3)c^3 t
       =-(p-1)(2p-1)/(6p^3)c^3 t.                       (7)

Every subsequent indexed tail coefficient coming from `n>=4` is nonzero when
`c!=0`, because `lambda` is nonintegral and so
`binom(lambda,n)!=0` for every `n`. No later tail is set to zero; the sparse
indices `j_n` are simply retained.

Thus the exact universal boundary pattern `R_1=...=R_(p-1)=0` with a nonzero
scalar carrier at `R_p` coexists with a nonzero approximate-root digit.

## 3. The scalar bracket can also be nonzero

The polynomial part of (3) is

    B=t^(4p-2)+lambda*c*t^(2p-1)+binom(lambda,2)c^2.    (8)

For the coefficient-field bracket

    [A,B]=A_zB_t-A_tB_z,

direct differentiation gives

    [A,B]=-lambda(lambda-1)c^2c'
          =2p*d/dz(binomial(lambda,3)c^3).               (9)

Choose locally near any `z_0!=0` a branch satisfying

    binom(lambda,3)c(z)^3=eta*z,   eta in C*.             (10)

Then

    R_p=eta*z*t,
    [A,B]=2p*eta!=0,                                     (11)

so the scalar carrier has the source-linear `z` dependence while the digit
defect remains nonzero. This is a local coefficient-field model: the cube
root in (10) is not being promoted to a global source-root cover, Keller sheet,
or original-plane polynomial descent.

## 4. The global source chart rejects this one-digit model

The local tuning in (10) cannot be realized by a rational coefficient function.
For the only coprime source choice with `beta=2`, namely `alpha=1`, the global
source chart requires the carrier coefficient to be `sigma=eta*z`. Equation
(7) would therefore require

    binomial(lambda,3)c(z)^3=eta*z.                     (12)

If `c(z)` belongs to `C(z)`, take the valuation at `z=0`. The left side has
valuation `3*ord_z(c)`, while the right side has valuation one. This is
impossible because `ord_z(c)` is an integer. In particular no polynomial
coefficient, and no rational coefficient-field repair, realizes the locally
chosen cube root. The original-plane polynomial descent hypothesis is therefore
strictly stronger than the local model and rejects this exact one-digit family
once the required global carrier is imposed.

This closes the displayed hostile family as a possible global branch for every
`p>=2`; it does not supply the missing argument for arbitrary digit states or
for general `p,q`.

## 5. Exact boundary of the countercontrol

The coefficient-field family through Section 3 satisfies the canonical
pre-scalar tail boundary, retains all later formal tail coefficients, and can
carry a nonzero scalar bracket. It therefore refutes the local/formal
implication

    canonical zero pre-scalar rows + nonzero scalar carrier
      => global digit-defect divisibility or vanishing.   (13)

Section 4 shows that the required source chart rejects this particular
one-digit family globally. The first unsupported bridge for a general actual
producer is still the simultaneous coupling to both proper-power endpoints,
the global source-root action, and explicit original-plane polynomial descent
for arbitrary digit states. This control makes no claim about the unrestricted
JC2 target.
