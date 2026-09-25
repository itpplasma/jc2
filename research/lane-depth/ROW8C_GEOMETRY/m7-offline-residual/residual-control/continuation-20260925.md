# Wronskian capacity versus the complete m=7 residual

25 September 2026. **NARROWED: no-go for transferring the reviewed Wronskian
capacity to T_iB using the frozen identities alone.** This is not a
counterexample to an additional theorem using the global polynomial source.

## Frozen scope

This continues ROW8C_GEOMETRY/m7-offline-residual/residual-control from
checkout base 784e9df58475816e482952e86088ec9897f1a29b. Exact input digests
are in freeze-20260925.json. It incorporates the reviewed equation-level
4N family, the complete per-prime ledger, the m=7 two-output Wronskian and
its 25 September componentwise continuation, the independent first-coefficient
audit, and all existing residual controls. The degree-nine finite-cover
incidence audit is retained as a control only; it is not a Keller source.

Fix the hypothetical original m=7 polynomial Keller pair, its actual finite
normalizer, and the actual Gamma_3. Keep the full roster
Z=R ⊔ B of retained primes and missing primes over Gamma_3. For each Z,
retain its residue degree delta_Z, normal index rho_Z, and signed
a_Z=v_Z(xy). For every missing B and i=0,1, keep
  delta_B d_i = 3 I_iB + T_iB,
  T_iB = T^ret_iB + T^miss_iB + T^exc_iB >= 0.
Here T^ret sums every retained-source contact; T^miss sums every other
missing-prime contact; T^exc keeps every source-resolution exceptional
contact, including those created while resolving M_i. Off-line zeros stay
in these sums.

## What the Wronskian actually counts

The reviewed full-Jacobian calculation gives, at every actual prime,
  W_Z = u^(a_Z-1) L_Z(u),
  r_Z := ord_u L_Z = rho_Z - a_Z >= 0.
This is an index in the normal parameter. It is not the degree of the
coefficient divisor on the normalization of Z. At every finite resolved
point b, the coefficient divisor instead has the exact order
  ord_b Lambda_Z =
    chi_(Z,b)^Gamma3 + s_b - 1 + s_b nu_(xi_b),
  chi_(Z,b)^Gamma3 = sum_(D != Zhat) m_D I_b(Zhat,D).
The chi sum retains every other component over Gamma_3 and every
source-resolution exceptional divisor. The complete divisor also retains
singular/conductor and all infinity corrections. The polar identity
  deg(dQ_B)_0 = 3 n delta_B + k_B - 2,  1 <= k_B <= delta_B,
includes all finite zeros and the points above infinity, but grows with
delta_B. None of these formulas identifies a coefficient-divisor term with
an individual off-line zero of g_i(P_B,Q_B).

The complete scalar balances remain
  mu = sum_(Z in Z) rho_Z delta_Z,
  sum_(B in B)(T_iB + 3 I_iB)
    + d_i sum_(Z in R) rho_Z delta_Z
    + d_i sum_(B in B)(rho_B - 1) delta_B = d_i mu,
and
  C(P) >= 4 + 2 n sum_(B in B, a_B>0) a_B delta_B.
Thus the direct capacity rho_B T_iB <= d_i mu is source-valid but
mu-dependent. CAP has no upper bound on C(P) here and leaves every
a_B <= 0 term uncontrolled.

## Cheap finite-cover and ledger profile test

Use the fixed m=7 frame
  g_0=Y^2-X^3,  g_1=Y^2-(X-1)(X+1/2)^2,
  (p(z),q(z))=(z^2,z^3+z),  x_*=-1/3.
The equation restrictions are
  h_0(z)=z^2(2z^2+1),
  h_1(z)=2z^4+(7/4)z^2+1/4.
Their seven distinct root values are
  S={0, +/-sqrt(-1/2)} union {z: 8z^4+7z^2+1=0}.
All are off p=x_*; at each of the two line roots z^2=-1/3,
h_0=h_1=-1/9.

For N>=3, form a two-prime profile over Gamma_3. Let B_N have
normalization map z=t^N, degree delta_N=N. Let B_9 have a connected
degree-nine map phi_9:P1->P1 whose branch values are the seven points in
S and one additional generic finite point, with one ramification point
of index three and six unramified points over each branch value. Such a
cover exists: choose eight branch cycles
  (123),(132),(345),(354),(567),(576),(789),(798).
Their product is the identity and the generated group is transitive on
nine letters. Riemann existence gives the cover, and Riemann-Hurwitz gives
genus zero because the eight index-three points contribute
8*(3-1)=16=2*9-2. Infinity is unramified, with nine points above it.
The affine normalizations are obtained by deleting all points above
infinity, so both maps to A1_z are finite.

This is a complete branch/degree/ledger profile for the displayed curve
restrictions, not a claimed original-plane Keller source or a construction of
one global finite normal surface. The M_i,D_i rosters are formal incidence
assignments, not a gluing theorem. Over Gamma_3 the full formal roster is
  missing: B_N (delta=N), B_9 (delta=9);
  retained: none.
Set rho=1 and signed a=0 on both. The formal normalizer degree is
mu=N+9, and both Wronskian indices are r=rho-a=1. On each marked curve
Gamma_i the formal roster is the reviewed missing prime M_i with
(rho,delta,a)=(3,1,1) and one other missing prime D_i with
(rho,delta,a)=(1,N+6,0). Thus the generic degree mass on each of
Gamma_0, Gamma_1, and Gamma_3 is exactly mu. All other retained/missing
entries in these three rosters are absent. Within the displayed rosters, the
two M_i contribute exactly 4 to the CAP lower bound and B_N,B_9 contribute
zero because a=0. Positive-a primes over other target curves are outside
this formal profile and could only raise C(P); the global value of C(P) is
not assigned.

The cubic ledgers retain the coefficient-three marked terms and every
residual, separately for each i:
  B_N: I_i=0, T^ret_i=0, T^miss_i=4N, T^exc_i=0;
  B_9: I_i=4, T^ret_i=0, T^miss_i=24, T^exc_i=0.
Here T^miss is the complete intersection with D_i. On B_N, D_i meets
every h_i-zero with its full order. On B_9, M_i accounts for the unique
index-three point over each root value, with I_0=2 at the double root
z=0 and I_i=1 at each simple root; D_i accounts for the other six
unramified points above each root. Hence the local contacts are fully
assigned and the total D_i contribution on B_N plus B_9 is
4N+24=4(N+6), the complete degree of D_i against Gamma_3.
For B_9 and i=0, its index-three points over z=0 and
z=+/-sqrt(-1/2) give h_0 orders 6,3,3. These are exactly 3I with
local I=2,1,1. The six unramified points at each value give residual
orders 2,1,1 respectively, totaling T^miss_0=24. For i=1, each of
the four simple roots has one index-three point of order 3, giving I_1=4;
the other six points at each root give T^miss_1=24. On B_N all roots are
assigned to other missing components: h_0 has order 2N at t=0 and 2N
other simple roots, while h_1 has 4N simple roots. No exceptional or
retained contact is silently folded into T. At these smooth off-line
points the profile has no source-resolution exceptional term.

The complete degree and all-prime ledgers hold:
  deg_0(h_i|B_N)=4N=3*0+4N;
  deg_0(h_i|B_9)=36=3*4+24;
  sum_(B over Gamma_3)(T_iB+3 I_iB)
    =4N+36=4(N+9)=d_i mu, with d_i=4.
The line divisor has degree 2N on B_N and 18 on B_9; every line
root is simple and both h_i are units there. Each h_i has its full pole
degree at infinity: 4N at the single B_N point, and total 36 at the
nine B_9 points. Thus the zero/pole balance and every finite/infinity
degree are kept.

The polar divisors are also complete. On B_N,
  dQ_N=N t^(N-1)(3t^(2N)+1)dt,
  deg(dQ_N)_0=3N-1;
its zeros are t=0 and z^2=-1/3, and its pole is at infinity.
On B_9, Q=q(phi_9) has nine poles of order 3, so dQ has total pole
degree 36 and zero degree 34=3*9+9-2. At every h_1-zero on B_N,
dQ is nonzero. At each of the six unramified h_1-preimages over each
root on B_9, dQ is also nonzero. The index-three point over each
h_1-root has dQ order 2. These branch and infinity terms are retained,
not charged to the unramified residual points.

At every unramified residual point just listed, for either i, Gamma_3 is
smooth, s=1, and a local source chart can have chi=0. The exact point
formula then gives ord_b(Lambda)=0, while h_i vanishes there (with order
one or two as assigned above). At an
index-three marked point on B_9, it gives ord_b(Lambda)=2, retaining the
curve-ramification term. At the B_N double-root point over z=0 it gives
the ramification contribution N-1, while h_0 has order 2N. The target
curve has a node over z=+/-i; its target-resolution order, all source
exceptional/conductor corrections, and every infinity correction remain
separate terms in the full coefficient divisor. None is used to erase or
reassign the off-line residual above.

The unramified local profile is compatible with the full Jacobian
differential identity. In volume coordinates (H,xi) with
dP wedge dQ=dH wedge dxi, take
  x=H^(-1),  y=-H-H^2 xi.
Then dx wedge dy=dH wedge dxi, v_B(xy)=0, rho=1, and the first
Wronskian index is r=1 with unit first coefficient. This local chart and
the finite-cover profile do not establish that all rows extend to one
polynomial Keller source. They test the displayed degree and ledger
identities, the polar, Riemann-Hurwitz, and pointwise Wronskian identities,
and the CAP contribution from the displayed rosters, without dropping a
marked, residual, exceptional, signed, or infinity term.

## No-go boundary and next source test

The profile falsifies the proposed transfer from normal Wronskian order,
polar zeros, or the local coefficient divisor to the complete T_iB: the
pointwise source identity permits an off-line cubic zero where Lambda_B
is a unit. The target resultant still controls only the common line scheme.
Riemann-Hurwitz and the polar divisor keep all infinity terms, but their
degrees scale with residue degree; the coefficient-divisor formula also
contains chi, target-resolution orders, and singular/conductor corrections
with no reviewed bound. Therefore those identities alone cannot improve
the complete ledger by allocating the off-line zeros.

The first invalid implication is “an off-line zero of h_i forces a zero
of Lambda_B” or any divisor bound that counts T_iB using only r_B, dQ_B,
and the line-root scheme. The local calculation above disproves that
implication. A repair needs a global polynomial-source incidence theorem
that forces such a zero to contribute to a controlled term, or directly
bounds the intersections of each B with the full pullback of g_i=0. It must
enumerate every actual B, retained and missing terms, all signed a_B,
source/target exceptionals, singular conductor defects, finite branches,
and infinity.

Disposition: no actual Keller source, global counterexample, or
source-uniform T_iB bound is supplied. The no-go is precise for the
reviewed Wronskian-capacity transfer from these identities; additional
global polynomiality may still constrain the formal profile. The next
distinct test is to derive the divisor of the original source coordinates
x,y on the actual normalizer and combine their polynomial source expansions
with J(P,Q)=1 at every off-line g_i=0 point. This is the extra original-plane
information missing from the local Wronskian route.
