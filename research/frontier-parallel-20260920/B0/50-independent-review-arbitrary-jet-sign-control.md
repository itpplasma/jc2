# Independent review: arbitrary-jet B0 adjunction-sign control

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed packet:
`research/frontier-parallel-20260920/B0/49-arbitrary-jet-adjunction-sign-control.md`.
Reviewed base: `03c34572284ad94cafc2b26a3f55d4e3a5732a3c`.

## Verdict

The construction is algebraically consistent and does what it claims:

- it gives honest polynomials `P_n,Q_n in C[x,y]`;
- the northeast support is literal RNS with `(r,s,beta)=(2,3,1)`;
- the cancellation polynomial `T_n=Q_n^2-P_n^3` has the claimed native
  central corner and contains the irreducible factor `f` with multiplicity one;
- for every prescribed finite `n`, the Jacobian satisfies
  `J(P_n,Q_n)=1 mod f^n`;
- nevertheless the normalized factor `f=0` has two finite missing points
  with positive adjunction defect
  `ord(eta_f)-ord(T_n/f)=1`;
- globally the pair is not Keller, since `J(P_n,Q_n)(0,0)=0`.

Therefore no proof of the live B0 sign can depend only on literal RNS support,
the allowed central corner, one selected global factor and any fixed finite
order of the Keller equation transverse to that factor.

The missing input must use the **global** identity `J(P,Q)=1` away from that
factor, or a genuinely simultaneous relation among all factors/source-boundary
components.

## Reconstruction

Let

    f=x^12 y^2/4-(1-x^2)^3,
    A=x^10 y^2/4+3-3x^2+x^4.

Then `x^2 A=1+f`.  With

    B_n=A*sum_{j=0}^n(-f)^j-1,

one has in `C[x,x^-1,y]`

    B_n-(x^-2-1) in f^(n+1).

The added polynomial `h_n` is itself divisible by `f^(n+1)`, so the
constructed `P_n,Q_n` agree to order `n+1` along `f=0` with the localized
exact-Jacobian pair

    p_0=x^-2-1,  q_0=-x^3 y/2,

for which `J(p_0,q_0)=1`. Differentiation loses at most one `f`-adic
order, proving `J(P_n,Q_n)-1 in (f^n)` after contraction because
`gcd(x,f)=1`.

The support calculation is also correct.  The northeast monomial of `h_n` is

    H_n=x^(12n+13)y^(2n+4),

while every term of `B_n` lies strictly southwest.  Hence

    (P_n)_NE=H_n^2,
    (Q_n)_NE=H_n^3.

Expanding `Q_n^2-P_n^3` gives northeast coefficient `5/4` on `H_n^4`,
so the central cancellation exponent lies in the permitted RNS interval.

On `f=0`, set `w^2=1-x^2`, `y=2w^3/x^6`, and `z=-w/x`. Then

    P_n=z^2,  Q_n=z^3,  z^2+1=x^-2.

The two projective normalization points over `x=infinity` have finite
`z=+-i`; with local parameter `t=1/x`,

    dz=(t/z)dt,
    eta_f=t^7 z^-3 dt,
    (T_n/f)|_(f=0)=t^6.

Thus each gives defect `7-6=1`, exactly as claimed.  The common-source
adjunction identity holds there.

## Scope

This is not a Keller counterexample and does not refute a theorem that uses
the full polynomial identity `J(P,Q)=1` globally.  It refutes only local or
finite-jet attempts to obtain the sign from one factor.

In particular, the primary B0 node remains OPEN.  Its statement should be
read more sharply:

> prove the adjunction sign using information that cannot be matched to
> arbitrary finite order along any one factor—necessarily global Keller data
> away from the factor, simultaneous interaction of all factors, or the full
> source boundary tree.

No B0 or JC2 closure follows.
