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

## 4. Exact boundary of the countercontrol

This family satisfies the canonical pre-scalar tail boundary, retains all
later formal tail coefficients, and can carry a nonzero scalar bracket. It
therefore refutes the implication

    canonical zero pre-scalar rows + nonzero scalar carrier
      => global digit-defect divisibility or vanishing.   (12)

The first unsupported bridge for an actual producer is the additional coupling
to both proper-power endpoints, the global source-root action, and explicit
original-plane polynomial descent. Those hypotheses may still force a defect
to vanish; this countercontrol does not address them and makes no claim about
the unrestricted JC2 target.

## 5. Global source audit of this sparse model

The local choice (10) is deliberately weaker than the actual global
source-compatible polynomial problem. For `beta=2`, coprimality forces
`alpha=1`, so the source-root action is

    (z,t) -> (-z,-t).

Invariance of (1) then requires

    c(-z)=-c(z).                                      (13)

If the displayed bracket is required to be one global nonzero scalar
`kappa`, (9) integrates to

    binomial(lambda,3)c(z)^3
      =kappa*z/(2p)+c_0.                               (14)

Here `binomial(lambda,3)!=0` for every `p>=2`. The left side is an odd
polynomial by (13), so (14) first forces `c_0=0`; it then asks a polynomial
cube to equal a nonzero affine linear polynomial, which is impossible by
degree. Therefore this sparse family has no global source-compatible
polynomial realization with a nonzero constant bracket.

This audit does not promote the local model to a Keller pair or close the
arbitrary-`p,q` producer. It records exactly how the actual source-root and
global polynomial hypotheses kill this particular coefficient-field
countercontrol; the endpoint coupling and general digit-defect producer
remain open. Exact replay:
`check_arbitrary_pq_beta2_global_source_obstruction.py`.
