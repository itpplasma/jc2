# Extra H-jets defeat first-row bracket transport

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This is a hostile control for the saturated 2:3 two-ended transport route. It
shows that the frozen-`H/R`, half-remainder calculation cannot be promoted to
arbitrary higher jets, even on a primitive zero-resultant and nonsquare-
remainder stratum. The first bracket row can be hidden by an extra `H`-jet;
the next defect-order row is then needed. This is not a Keller pair.

## 1. Exact square lift

Let `T=w`, `W=w^6+4`, `y=x^m`, and choose `gamma^3=36`. Set

    G=W*T^5,       r=W*T^2,
    q=gamma*W*T^3,
    n=(gamma^2/6)*W*T^4,

and define

    H=G+(gamma/4)y*W*T^2,
    U=n+y*W*T,
    Q=q+(gamma^2/12)y*W+(1/4)y^2*T^3-(gamma/16)y^3,
    R=W*T^2*(1+(gamma^2/64)y^2).                       (1)

Exact expansion gives

    U^2=H*Q+y^2*R.                                      (2)

The leading relations are `n^2=Gq` and `q^3=36G r^2`. Also
`Res_w(G,r)=0`, `r` is nonsquare because `W` occurs to odd multiplicity,
and `G` is primitive because the squarefree factor `W` occurs to exponent
one. The leading degrees `(deg G,deg n,deg q,deg r)` are `(11,10,9,8)`.

## 2. First row vanishes, next row does not

Use the normalized balanced bracket with `rho=2m` and arbitrary `delta`:

    B=(x U_x-(2delta-rho)U) Q_w
      -U_w(x Q_x-(3delta-2rho)Q)
      -2((x H_x-delta H)R_w
         -H_w(x R_x-(4delta-3rho)R)).                  (3)

Here `x*d/dx` is `m*y*d/dy`. Exact expansion gives

    [x^m]B=0                                           (4)

for every `m>=1` and every `delta`. At the cheapest specialization
`m=1,delta=2`, the scalar row is at `k=5delta-3rho=4`, but the next row is

    [x^2]B=(gamma^2/6)(w^6+4)(3w^12+2w^6+2) != 0.        (5)

Therefore the first bracket row is not a universal obstruction once extra
`H`/`R` jets are allowed; the relevant target is an unavoidable obstruction
at the first nonzero defect order after quotienting by the `H`-jet tangent
space.

## 3. Exact boundary

This family does not satisfy the full higher bracket rows, both endpoint jets,
source-equivariant higher jets, or original-plane descent. It does not refute
JC2. It refutes only the frozen-jet implication “the first intermediate row
must be nonzero.” The Sigma/Z transport identity, UFD factor lattice and
Kummer relation remain valid, but they do not supply the missing defect-order
transport theorem.

Replay:
`check_extra_h_jet_bracket_countercontrol.py`.
