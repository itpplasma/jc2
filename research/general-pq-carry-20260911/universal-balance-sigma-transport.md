# Universal Sigma-transport identity for a balanced square core

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The balanced square equation has an exact transport identity before any
coefficient truncation. It packages the square defect `Sigma=N^2-HQ` and the
balanced bracket into one equation for

    Z=NQ-6HR.

The identity is valid for every primitive 2:3 balance and retains the full
remainder correction. It supplies a reusable scalar-depth bridge, but it does
not by itself prove two-ended defect vanishing or polynomial descent.

## 1. Normalized balanced system

Let `delta>0`, let `rho>=1`, and put

    k=5delta-3rho.

For an ordinary sub-scalar balance assume `k>0`. Use normalized functions
`H,N,Q,R` and define the exact square defect

    Sigma=N^2-HQ.                                      (1)

The normalized balanced bracket is

    B=(xN_x-(2delta-rho)N)Q_w
      -N_w(xQ_x-(3delta-2rho)Q)
      -2((xH_x-delta H)R_w
         -H_w(xR_x-(4delta-3rho)R)).                    (2)

Set

    Z=NQ-6HR,
    L_H(Z)=(xH_x-delta H)Z_w-H_w*xZ_x+k H_w Z.           (3)

In the fraction field where `H` is invertible, substitute
`Q=(N^2-Sigma)/H`.

## 2. Exact transport formula

Direct expansion gives

    **3H B=L_H(Z)+K,**                                  (4)

where

    K=1/H * (
      3xH N_w Sigma_x -3xH N_x Sigma_w
      -xN H_w Sigma_x+xN H_x Sigma_w
      +2x Sigma H_w N_x-2x Sigma H_x N_w
      +k HN Sigma_w-2k H Sigma N_w).                    (5)

No equation has been divided by a polynomial in the original coordinate ring:
(4) is an exact fraction-field identity, and `Sigma` is retained rather than
set to zero.

When `Sigma=0`, the correction vanishes and the balanced bracket is the
transport of the single normal coordinate `Z`. This explains the exact
bracket-zero tangent family found in the beta5 `a=15` pre-scalar analysis.

## 3. First remainder coefficient

Suppose

    H=G+O(x),  N=n+O(x),  Sigma=x^rho R,
    R=r+O(x),                                            (6)

with `G,n,r` polynomials in `w`. The first coefficient of the correction is

    **[x^rho]K
      =(3rho-2k)r n'+k n r'-rho*n*r*G'/G.**              (7)

The terms involving `N_x` or `H_x` carry one additional factor of `x`, so (7)
uses only the leading endpoint data. The displayed `G'/G` is a fraction-field
notation; equation (4), not a polynomial divisibility assertion, is the
primary statement.

## 4. Saturated factor form

On the primitive saturated leading locus write

    G=D T^3,
    r=D S^3,
    q=gamma D T S^2,
    n=(gamma^2/6)D T^2 S,
    gamma^3=36,
    gcd(T,S)=1.                                         (8)

Then (7) becomes the polynomial expression

    [x^rho]K=(5gamma^2/6) * (
      (rho-delta)D D' T^2 S^4
      +(3rho-4delta)D^2 T T' S^4
      +delta D^2 T^2 S^3 S').                            (9)

At the special scalar-depth coincidence `k=rho`, equivalently
`rho=5delta/4`, this factors as

    [x^rho]K=(5gamma^2 delta/24)DTS^3
      (D'TS-DT'S+4DTS').                                (10)

For beta5 `delta=4,rho=5`, the odd saturated core has `S=1` and `T=U^2`.
Equation (10) then contains the factor

    D U^3(D'U-2DU'),                                    (11)

which is the correction used in the separate full a=15 closure. There the
pre-scalar tangent mode lies in the kernel of `L_H`, and the scalar row turns
(11) into the impossible divisibility `U^3 | D'U-2DU'`.

## 5. Conditional scalar-depth factor criterion

At the coincidence `k=rho`, write

    K_rho=[x^rho]K,
    L_rho=[x^rho]L_H(Z),
    B_rho=[x^rho]B.

If the pre-scalar transport contribution satisfies `G|L_rho`, then (4) gives

    K_rho=3G B_rho-L_rho,

so `G|K_rho`. On the saturated factor form, (10) then implies

    T^2 | E,
    E=D'TS-DT'S+4DTS',                                   (12)

because `gcd(T,S)=1`. Put `d=deg(D)`, `t=deg(T)` and `s=deg(S)`. Each term
of `E` has degree at most `d+t+s-1`. Consequently, if

    t>=d+s,                                             (13)

then `deg(E)<2t`, so `T^2|E` forces `E=0`. But

    d/dw(D S^4/T)=S^3 E/T^2,                             (14)

and therefore `D S^4/T` is constant. Coprimality of `T,S` then makes `S`
constant and `T` proportional to `D`, giving `G=D T^3` proportional to the
fourth power `D^4`. Thus, in a primitive non-fourth-power branch, the
G-divisibility hypothesis is impossible whenever (13) holds.

### 5.1 Valuation refinement at repeated transport factors

Dividing the exact polynomial expression (9) by `G=D*T^3` gives, up to the
nonzero constant `5*gamma^2/6`,

    K_rho/G = D*S^4/T * (
        (rho-delta)D'/D
        +(3rho-4delta)T'/T
        +delta*S'/S).                                  (15)

Assume `gcd(T,S)=1`. At a prime `pi|T`, write

    d_pi=ord_pi(D),  t_pi=ord_pi(T),
    c_pi=(rho-delta)d_pi+(3rho-4delta)t_pi.

In characteristic zero, the logarithmic derivative residues give

    ord_pi(K_rho/G)=d_pi-t_pi-1,   if c_pi != 0,
    ord_pi(K_rho/G)>=d_pi-t_pi,    if c_pi = 0.          (16)

Every prime outside `T` has nonnegative valuation in (15). Consequently, if
`G|K_rho`, every nonresonant factor of `T` satisfies `d_pi>=t_pi+1`; in other
words,

    T_nr * rad(T_nr) | D,                                (17)

where `T_nr` is the product of the nonresonant prime powers of `T`. Repeated
factors and resonant primes are retained explicitly.

This is conditional because the pre-scalar equations do not universally imply
`G|L_rho`; the beta5 `a=15` tangent normal form supplies the stronger kernel
statement in that special branch.

At the scalar coincidence `rho=5delta/4`, (15) simplifies to

    K_rho/G = (5*gamma^2*delta/24) * (D*S^4/T)'.       (18)

Since `gcd(T,S)=1`, a factor of `T` whose multiplicity exceeds its multiplicity
in `D` produces a genuine pole in this derivative. Hence, at this scalar
coincidence,

    G|K_rho  iff  T|D.                                  (19)

The equivalence retains repeated factors and remains valid on the
zero-resultant stratum; it is a conditional factor-lattice cut because the
premise `G|K_rho` still comes from the missing transport divisibility.

The scalar equivalence cannot be extended naively to arbitrary `rho`. For
`a>=1`, `L>=4a+1`, and `gcd(L,28a)=1`, take

    delta=28a,  rho=36a,
    T=w^(8a),  D=w^(4a)(1+w^L),  S=1.                  (20)

Then the `w`-prime is resonant, `T` does not divide `D`, but the exact
expression (15) is the polynomial

    (20*a*L/3) * w^(L-4a-1)

after restoring the nonzero factor `gamma^2` (and so `G|K_rho`). The family is
source-compatible with `beta=L+28a`, `alpha=L`, `x=z^beta`,
`w=z^(28a)t`, and has marked and pure-monomial endpoint data. It is only a
leading hostile family, not a full Keller branch; it records why the resonant
non-scalar case must remain separate.

## 6. Scope and exact frontier effect

The identity and valuation refinement are uniform in `delta,rho` and keep the zero strata and all later
tail coefficients. It does not assert that `L_H(Z)` vanishes, that `K` is
divisible by `G`, or that the leading factor form lifts through both endpoint
charts. Those are precisely the remaining transport/descent questions.

The first unsupported implication after (4) is therefore not the algebraic
transport identity itself, but the global assertion that the scalar row and
the opposite endpoint force the polynomial correction to lose enough degree to
kill the bounded defect. The beta5 `a=15` theorem is one special successful
instance, not a universal closure.
