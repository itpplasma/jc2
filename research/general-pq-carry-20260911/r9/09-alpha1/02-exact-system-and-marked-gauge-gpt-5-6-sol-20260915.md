# R9-09 lemma A: exact alpha=1 coefficient system and marked-pair-preserving target gauge

Status: AUTHOR PROOF on this worker branch; not registered and not promoted to repository PROVED HERE.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## Provenance and notation

I independently reconstruct the formulas advertised in the unregistered note `r8-alpha1-gauge-slice-gpt-6-astra-pro-20260916.md`, rather than consuming its self-status. To avoid the mission's notational collision, write

- `B` for the chart/depth parameter called `b` in R4/R8 alpha=1 notes;
- `beta` is reserved for any later scalar GGV variable called `b` elsewhere.

Let `P,Q,R,m,n` satisfy `R=P+BQ`, let `chi!=0`, and fix an actual alpha=1 face/profile pair. For `d=m,n` define

    S_d = {(d,Bd)} union
          {(i,h): 0<=i<d, 0<=h<=Bd-1, Ri-Qh<=Pd}.

The coefficient at `(d,Bd)` is the prescribed leading scalar to power `d`; coefficients on `Ri-Qh=Pd` are tied to the face/profile, including tied zeros; all other allowed coefficients are variables.

## Lemma A1: exact finite Jacobian rows

For the coefficient polynomials `F,G`, the identity

    J(F,G) = chi*(r+sigma*v+tau)^(B-2)

is equivalent to all coefficient equations

    E_{u,w} =
      sum_{i+j=u+1, h+k=w+1}
        (i*k-h*j) f_{i,h} g_{j,k}
      - chi*C_{u,w} sigma^w tau^(B-2-u-w) = 0,          (A1)

where

    C_{u,w}=(B-2)!/(u! w! (B-2-u-w)!)

if `u,w>=0` and `u+w<=B-2`, and `C_{u,w}=0` otherwise. It is enough to take

    0<=u<=m+n-1,  0<=w<=B(m+n)-1.                       (A2)

The physical alpha=1 completion is the fiber `sigma=tau=1` (up to the fixed sign convention in `chi`).

### Proof

Differentiate monomials. The coefficient of `r^u v^w` in
`F_r G_v-F_v G_r` has `i+j-1=u` and `h+k-1=w`, with determinant coefficient `i*k-h*j`, giving the first term of (A1). The multinomial expansion of the source gives the second term exactly. The support bounds on F and G bound a Jacobian monomial by `u<=m+n-1` and `w<=B(m+n)-1`; outside (A2) both sides vanish. No finite-prefix approximation is used. QED.

This derivation keeps every lower source row, every tied zero and both translation/source variables.

## Lemma A2: the target gauge preserves the same unmarked coefficient problem

Put `q=floor((n-1)/m)`. For arbitrary scalar `A` and polynomial

    H(T)=sum_{j=0}^q h_j T^j,

the transformation

    F -> F+A,
    G -> G+H(F)                                             (A3)

preserves the full support envelope, every prescribed face coefficient, and the complete Jacobian system (A1). It therefore preserves the same ORIGINAL UNMARKED completion pair, not merely the tangent equations.

### Proof

A constant has strictly lower face weight than `Pm` and is an allowed coefficient. Every monomial of F has r-degree <=m, v-degree <=Bm and rho-weight `Ri-Qh<=Pm`. Hence for `j<=q`, every monomial of `F^j` has r-degree <=jm<n, v-degree <=Bjm<Bn and rho-weight <=Pjm<Pn`; it lies strictly below the G face and so cannot alter a tied face coefficient. Finally

    J(F+A, G+H(F+A)) = J(F,G)

by the chain rule. This is an exact polynomial transformation; no fractional power or formal composition is used. QED.

### Boundary

This proves preservation only for the UNMARKED coefficient system. Any additional inverse-polynomial/descent mark must either be proved gauge invariant or pulled back through (A3) with all gauge variables retained. It is forbidden to delete gauge variables from a noninvariant marked system.

## Lemma A3: unique polynomial gauge slice

The conditions

    [1]F=0,
    [r^(jm) v^(Bjm)]G=0,  0<=j<=q,                         (A4)

meet every gauge orbit (A3) in exactly one point.

### Proof

First translate F to kill its constant. Then eliminate the displayed G coefficients in descending j. The coefficient of `r^(jm)v^(Bjm)` in `F^j` is the nonzero prescribed leading scalar to power `mj`; lower powers `F^k`, `k<j`, have r-degree `km<jm` and cannot affect that pivot. Thus the triangular elimination exists and is unique and uses only powers of the fixed nonzero leading scalar in denominators. QED.

Consequently any later rank/module calculation should be performed on the sliced variables, but any marked descent consumer must be transported explicitly.

## Consequence for this mission

A `tau=0` certificate and an all-`tau` certificate live in genuinely different source fibers of (A1). A zero-shift calculation cannot be renamed all-shift. Also, the exact allowed gauge does NOT include source-variable translations that set `tau=0`; (A3) changes target coordinates only and leaves `sigma,tau` untouched.

## Persistence decision

FOLLOW THROUGH. The corrected source system and legitimate target gauge are now explicit. Next executable step: reconstruct the complete homological kernel from (A1) directly, retaining every collision/P-divisible block, then compare the two b=8 calibrations using this exact common system.
