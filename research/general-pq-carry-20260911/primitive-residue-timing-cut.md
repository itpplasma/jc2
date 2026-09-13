# No-gap primitive timing exclusion and doubled-factor cut

13 September 2026. **AUTHOR PROOF; independent review pending.** This is a
producer theorem for the stated primitive saturated 2:3 square core. It is
not unrestricted JC2, a proof of the signed-strip front end, or automatic
transverse regularity of the finite Magnus packet.

## 1. Result and provenance

Use exactly the hypotheses (S), (J), (L), (D) of
`balanced-scalar-invariant-factor-cut.md` at main
`b53fba7a9a942e976cedb0e2996642d5ff21f189`. For clarity, they are:

- `H,N,Q,R` belong to `C[w][[x]]`;
- `N^2-HQ=x^rho R`;
- the normalized bracket is `B=kappa*x^N0`, with `kappa!=0`, positive
  integers `delta,rho`, and `N0=5*delta-3*rho>0`;
- `H_0=G=D*T^3`, `N_0=n=(gamma^2/6)*D*T^2*S`,
  `Q_0=q=gamma*D*T*S^2`, `R_0=r=D*S^3`, with `gamma^3=36`, all factors
  nonzero, and `gcd(T,S)=1`;
- `G` is primitive: the gcd of its positive prime multiplicities is one;
- `g=deg G`, `deg H_i<=g`, and `deg N_i,deg Q_i,deg R_i<g`.

Here the subscript `N_0` on a coefficient denotes `n`; the scalar *order* is
written `N0` to keep the two uses separate. The bracket is

    B=(xN_x+(rho-2delta)N)Q_w
       -N_w(xQ_x+(2rho-3delta)Q)
       -2((xH_x-delta H)R_w
           -H_w(xR_x+(3rho-4delta)R)).

**Theorem. Every solution of these hypotheses satisfies**

    4*rho < 5*delta,                    (strictly pre-scalar square)
    T^2 divides D,
    5*deg(r)>2*g,  5*deg(n)>4*g,  5*deg(q)>3*g.            (1)

There is **no gap assumption on any of H,N,Q,R**, no squarefree assumption,
and no omission of intermediate or zero coefficients. Consequently:

1. every primitive scalar-before-square or scalar-coincidence balance is
   impossible, for arbitrary earlier moving jets;
2. every primitive balance with squarefree `D` is impossible;
3. every primitive balance with normal bound `deg N_i<=s<=4*g/5` is
   impossible, at every scalar timing.

This strengthens the previous early `3*g/4` normal-degree cut and removes the
entire late/coincident scalar-timing queue. The surviving primitive range has
`4*rho<5*delta`, a repeated common factor `T^2|D`, and `deg(n)>4*g/5`.
The previous half-step-gap exclusion remains valid inside that range.

The new input is the polynomial residue identity in section 2. The only
upstream calculation used is the full free-function transport identity and
its first forced-square completion in sections 2--3 of the cited note. No
unproved tangent absorption or polynomial change of the original plane is
used. The `max` branch's first-order cokernel and second-bracket notes motivate
the moving-jet question, but none of their unmerged claims is a premise.
Historical novelty is not certified.

## 2. A residue identity that retains moving and repeated roots

Define, for arbitrary polynomial-coefficient series,

    C=N^2-HQ,     F=2HR-NQ/3.

Product differentiation gives the exact identity

    F*H_w/H - (N*C_w-2*C*N_w)/(3H)
      = 2R*H_w + (N*Q_w-2Q*N_w)/3.                       (2)

Its right side has polynomial `w` coefficients. Therefore every
`x`-coefficient of the left side has zero residue at every finite `w=a`.
Everything is interpreted in `C(w)[[x]]`, where `H_0=G!=0` makes `H`
invertible. This is coefficientwise formal residue, not an assertion that a
fixed point remains a root of the moving polynomial `H`.

If `F=O(x^m)` and `C=O(x^m)`, extracting the first coefficient yields

    Res_a [ F_m*G'/G - (n*C_m'-2*C_m*n')/(3G) ] dw = 0.   (3)

This holds for every finite point, with arbitrary root multiplicity. It uses
no discriminant inversion, simple-root assumption, convergence, or generic
rank argument.

Two consequences are needed.

**Before the square row:** if `C_m=0`, then

    Res_a F_m*G'/G dw = 0.                                (4)

When `F_m` is polynomial and `a` is a root of `G` of multiplicity `e`, this
residue is `e*F_m(a)`. Hence `rad(G)|F_m`.

**At the square row:** `C_rho=r=n^3/(6G^2)`. Put `K=n^4/G^3`. Directly,

    (n*r'-2*r*n')/(3G) = K'/72 - (5/72)*K*G'/G.

Thus with the same completed invariant as the upstream theorem,

    Phi=F_rho+(5/72)*n^4/G^3,

(3) gives

    Res_a Phi*G'/G dw = 0.                                (5)

The derivative `K'` has zero residue even when `K` has a pole. If `Phi` is
polynomial, (5) says `rad(G)|Phi`. This is a **produced** restriction from the
full polynomial tuple, not a regularity hypothesis attached to a consumer.

## 3. Normalize only the one permitted exceptional F mode

Let `m=min(rho,N0)`. The exact transport identity from the upstream note
implies, at a first nonzero `F_j` with `0<j<m`,

    delta*G*F_j' + (j-N0)*G'*F_j=0.                       (6)

A nonzero rational solution is `c*G^a`, where `a=(N0-j)/delta>0`.
Primitivity forces `a` to be an integer: each `a*ord_pi(G)` is integral and
the multiplicities have gcd one. Since `deg F_j<2g`, necessarily `a=1`.
Only `j*=N0-delta=4delta-3rho` can occur, with `F_j*=cG`.

If this positive order lies below `m`, replace

    R -> R-(c/2)*x^j*.

The bracket changes by

    -c*(j*+3rho-4delta)*x^j* H_w = 0.

The change in `F` is `-c*x^j*H`, which kills that leading coefficient. The
same first-nonzero argument cannot produce a different order below `m`, so
now `F=O(x^m)`. No arbitrary earlier `H,N,Q` jet has been removed.

This is a **jet normalization only**: it leaves the square equation through
order `rho` unchanged, but not necessarily later square rows. Keep
`C=N^2-HQ` literally; it still starts at `rho` with coefficient `r`. Both
(2) and the free-function transport identity remain valid. The normalization
is not asserted to be a source or target polynomial transformation.

## 4. All scalar-before-square timings are impossible

Suppose `N0<rho`. With the preceding normalization, the scalar bracket row is

    delta*F_N0'=kappa.

Therefore `F_N0` is affine with nonzero slope. But `C_N0=0`, so (4) forces
that affine polynomial to vanish at every root of `G`.

There are at least two distinct roots of `G`. Indeed `deg r<g` gives
`deg T>deg S`, so `T` is nonconstant and `g>=3`. A polynomial of degree at
least three with only one root is a proper power, contrary to primitivity.
An affine polynomial with nonzero slope cannot vanish at two distinct points.
This contradiction excludes every `N0<rho` timing with all moving jets kept.

## 5. Scalar coincidence is also impossible

Suppose `N0=rho`, equivalently `4rho=5delta`. The full first forced-square
calculation, with lower `F` coefficients normalized as above, is

    B_rho=delta*Phi'+(4rho-5delta)*(G'/G)*Phi.

At coincidence this is `delta*Phi'=kappa`. A rational function with constant
nonzero derivative is affine, so `Phi` is affine with nonzero slope. Formula
(5) forces it to vanish at the same two or more distinct roots of `G`.
This is impossible.

Together sections 4--5 prove `N0>rho`, or `4rho<5delta`, without a gap
assumption. The argument does not merely show that a test matrix is full rank.

## 6. Double the forced common factor in the surviving strict region

Now `rho<N0`. The forced-square row is homogeneous:

    delta*Phi'+(4rho-5delta)*(G'/G)*Phi=0.

Either `Phi=0`, or `Phi=cG^a`, where
`a=(5delta-4rho)/delta>0`. Primitivity again makes `a` a positive integer.
In both cases `Phi` is polynomial and divisible by `G`. Since `F_rho` is
polynomial and

    n^4/G^3=gamma^2*D*S^4/T,

we first recover `T|D`.

Now retain the other polynomial minor

    W=Q^2-6NR.

There is another exact identity, before any truncation:

    H*W+3*N*F+C*Q=0.                                     (7)

Because `F=O(x^rho)` and `C=O(x^rho)`, it implies `W=O(x^rho)`. Its first
coefficient is `G*W_rho+3*n*F_rho+q*r=0`. Substitution of the completed
invariant and the saturated factors gives

    W_rho=-(gamma^2/2)*(S/T)*Phi+(gamma/4)*D*S^5/T^2,

or, with no denominator,

    4*T^2*W_rho=gamma*D*S^5-2*gamma^2*S*T*Phi.             (8)

`T*Phi` is divisible by `T^2`, since `Phi` is divisible by `G=D*T^3`.
The left side of (8) is also divisible by `T^2`. As `gcd(T,S)=1`, (8)
therefore forces `T^2|D`. This includes all repeated factors and `Phi=0`.

Write `D=T^2 E`. Primitivity forbids constant `E`, since that would make
`G=E*T^5` a proper power. If `t=deg T`, `s0=deg S`, `e0=deg E>=1`, then

    5deg(n)-4g = e0+5s0 > 0,
    5deg(q)-3g = 2(e0+5s0) > 0,
    5deg(r)-2g = 3(e0+5s0) > 0.

This proves all assertions in (1).

## 7. Next proof step and what has actually been removed

Do not allocate further work to primitive scalar-before-square,
scalar-coincidence, squarefree-D, or normal-degree `<=4g/5` branches. These
are now excluded by the full equations, not merely by a chosen jet ansatz.
The previous half-step-gap theorem also remains available.

The remaining primitive producer must use `4rho<5delta`, `T^2|D`,
`deg(n)>4g/5`, and genuinely earlier moving `H,N,Q` jets. An efficient next
attack should extend (2) to the first later scalar coefficient while retaining
the lower `C` and `F` convolutions, or produce a polynomial saturated-factor
absorption theorem for this repeated-factor stratum. It must not simply reuse
(3) after lower coefficients have become nonzero.

The nonprimitive and arbitrary-p:q producers, literal signed-strip coverage,
and finite-packet transverse regularity are not settled by this theorem.
There is no claim that all remaining steps are routine or that JC2 is proved.

## 8. Verification

Run

    python research/general-pq-carry-20260911/check_primitive_residue_timing_cut.py

The recorded run passes 17 symbolic/control checks, 1,376 finite
primitive-exponent cases, and 360 degree cases. It verifies (2), (7), (8),
the quartic residue completion, moving-root coefficient extraction, and
repeated-root residues, and the upstream full moving-jet bracket identity. It retains a one-root proper-power control on which
the affine-residue contradiction does not apply.

These are self-audit checks, not independent review or Lean certification.
The universal result rests on the argument above, not the finite counts.
