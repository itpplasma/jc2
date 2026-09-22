# No zero companion edge in the nonzero-B branch

22 September 2026. Astra author continuation. **AUTHOR-PROOF; independent
reconstruction required.** Base:
`f0379938587ead71088bbc026b334365e7dacc1c`.

This packet removes the zero-denominator alternative in the reviewed
two-piece edge formula. It does not exclude the remaining nonzero-edge
branch, and it uses no transverse or Floer inequality.

## 1. Exact contract and notation

Use the original smooth one-prime residue-one marked cap, actual source
sphere, and supplied positive two-pair cable end from the independently
reviewed `../companion-b0-continuation/proof.md`. In particular

    N_source=E(K_cap), N_source(lambda)=S3_source,
    m_M=ell_K+n lambda,
    h_*=A_*m_M-N_*lambda,
    N_*=e/gcd(e,B), A_*=B/gcd(e,B).

`lambda` is the positive meridian of the marked attaching knot, `ell_K`
its preferred longitude, and `m_M` the positive normal meridian of the
missing prime. Do not interchange them. The target is

    J=C_(m,a)(T(r,s)), 2<=r<s, gcd(r,s)=1, m>=2,
    Delta=mrs-a>0, L=r+s, B=mL-Delta-1.

The ordered target edge basis is the positive meridian/preferred-longitude
pair `(m_0,ell_0)`. The regular fibres are

    h_0=rs m_0+ell_0, h_C=a m_0+m ell_0,
    h_C=m h_0-Delta m_0, det(h_C,h_0)=-Delta.

Keep every actual companion `Q_j` and its retained leaves. Use the reviewed
variables `D_j,delta_j,nu_j,rho_j,f_j=delta_j/rho_j,H_j,M_0,j`, with

    pi_*(H_j)=nu_j h_0, pi_*(M_0,j)=rho_j m_0,
    X_j=mrs delta_j-Delta D_j,
    (D_j/nu_j)[H_j]=rs f_j[M_0,j],
    h_*/N_*=X_j/(nu_j rs delta_j) H_j.                  (1.1)

The last equation is in the homology of the actual companion. Its
one-boundary base is planar; if its genuine cone orders are `alpha_jk`,
write

    chi_j=1-v_j+sum_k 1/alpha_jk,
    D_j L/(nu_j rs)=delta_j/nu_j+chi_j.                 (1.2)

All cone orders divide `r` or `s`. These equations were independently
reviewed in the preceding continuation, including their general `B!=0`
scope. The existing theorem already excludes `B=0`.

**Claim.** Under this literal contract and `B!=0`, every `X_j` is nonzero.
Consequently the reviewed formula

    S_edge=sum_j D_j delta_j/X_j,
    n=e S_edge/(B S_edge-me)                            (1.3)

has no zero-edge alternative at this scope. The present claim is a
reduction, not a contradiction for all values of `S_edge`.

## 2. A zero edge cannot be a solid-torus companion

Abbreviate `N=N_*` in the proof. If `X_j=0`, (1.1) makes `h_*` a rational
longitude of `Q_j`. It also makes `h_*` zero in `H_1(N_source;Q)`, so the
reviewed alternative is

    A_* n=N.

As `n` is an integer and `gcd(A_*,N)=1`, it follows that `|A_*|=1`.

First suppose `Q_j` is a solid torus. Its inherited fibration has no cone
or one cone of order `P_j`; take `P_j=1` in the cone-free case. Then
`chi_j=1/P_j`, and the primitive regular fibre has absolute coefficient
`P_j` in `H_1(Q_j;Z)`. Since the primitive `h_*` is the meridian of this
solid torus, the actual determinant gives

    N nu_j Delta/delta_j=P_j.

On the other hand, `X_j=0` and (1.2) give

    chi_j=(B+1)delta_j/(nu_j Delta).

Combining the last two equations gives `N(B+1)=1`, hence `N=1,B=0`,
contrary to this branch. Thus no solid-torus companion is a zero edge.
In particular every solid-torus companion filling is non-fibre.

## 3. The source sphere leaves one nontrivial companion

Restore all solid-torus companions and the actual missing cap to the
distinguished cable block. Since `A_*!=0` and no solid companion has a
zero edge, all these fillings are non-fibre fillings. The resulting
central piece `V` is Seifert, with one remaining boundary for each
non-solid companion.

Here only elementary Seifert group facts are needed. A one-boundary
orientable Seifert piece with planar base and at most one cone is a
solid torus. With at least two cones its boundary injects into its
fundamental group: modulo the infinite central fibre, the boundary is
the product of cone generators in their free product, a cyclically
reduced word of infinite order. Similarly, every boundary of a Seifert
piece with at least two boundary tori injects; the boundary word is
nontrivial in the free base group, and the fibre remains infinite.
Positive base genus only strengthens the same assertion.

If at least two non-solid companions remained, `V` and all those
companions would have injective boundary groups. The normal-form theorem
for their tree amalgam would then inject an edge `Z^2` into
`pi_1(S3_source)`, impossible. If exactly one remained and `V` were not
a solid torus, the same argument would apply. Since a zero edge is
non-solid by Section 2, there is therefore exactly one non-solid
companion `Q_0`, and `V` is a solid torus.

The filling of `Q_0` supplied by `V` gives the actual source sphere. It
cannot be a fibre filling: killing the fibre would leave a free product
of at least two nontrivial finite cyclic groups. A non-fibre filling
extends its Seifert structure. The trivial sphere group forces its capped
base to have at most two genuine cones. Thus `Q_0` has exactly two cones
of coprime orders `A,C>=2`, and its actual sphere meridian is a regular
filling. Splitting the filled sphere between the two cones identifies it
as a torus-knot exterior with those orders, at a sign not yet chosen.
Put

    P=AC, L_0=A+C, k=P-L_0=2g(K_0)-1>=1.                (3.1)

The coprimality also follows from the integral Seifert presentation and
`H_1(Q_0;Z)=Z`.

The zero-edge fibre `h_*` is the primitive preferred longitude of `Q_0`,
up to sign. It is therefore a primitive core class in the complementary
solid torus `V`. A regular Seifert fibre in a solid torus has homology
multiplicity equal to its cone order; consequently `V` has no genuine
cone. None can have disappeared during the non-fibre fillings. Thus the
distinguished block has no cones or handles, every solid companion
filling is regular, and the cap is regular. Removing the cap's regular
core from `V` gives a product torus collar. In particular

    K_cap=K_0 up to knot orientation,
    N_source=(torus collar) union Q_0.                  (3.2)

This is a conclusion inside the actual sphere, not a choice of unmarked
fillings for independent companion passports.

## 4. Signed zero-edge equations

For `Q_0`, (1.2) and `X_0=0`, together with the primitive longitude
determinant, give

    N(B+1)=P chi_0=-P+A+C=-k.

Hence `B=-p` with `p>=2`, and

    A_*=-1, e=Np, n=-N, h_*=-ell_K,
    N(p-1)=k=P-L_0, Delta=mL+p-1.                       (4.1)

Let `nu=nu_0`, `delta_0` denote the main companion's fibre and edge
degrees. With the actual positive `(lambda,ell_K)` basis, the source
fibre has the form

    H_0=epsilon ell_K-P lambda, epsilon in {1,-1},
    delta_0=N nu Delta/P.                              (4.2)

Indeed `det(h_*,H_0)=det(-ell_K,H_0)` is its meridional coefficient,
and the actual edge map says this determinant is
`-N nu Delta/delta_0<0`. Its absolute value is `P`. The longitudinal
coefficient is `epsilon=+/-1` because the actual sphere meridian is a
regular Seifert filling. Both signs are retained. The positive-torus sign
would be `epsilon=-1`; the mirror sign would be `epsilon=1`.

Let there be `u` solid companions, so `t=u+1`. For each define its cone
order `P_i` as in Section 2 and the positive rational number

    c_i=D_i P_i/(nu_i rs), C_sum=sum_i c_i.

Their `X_i` are negative. To see the sign without a filling convention,
combine (1.2) with `chi_i=1/P_i` to get

    X_i=(nu_i rs/L)[(B+1)(delta_i/nu_i)-Delta/P_i]<0.

The regular filling from Section 3 consequently gives in their homology

    H_i=-P_i h_*, f_i M_0,i=-c_i h_*.

Substitution in (1.1)--(1.2), or direct elimination, gives the individual
edge equation

    delta_i/N=m+(p-1)c_i.                               (4.3)

This sign is essential. The positive quantity `c_i` is not discarded
when a companion is restored as a solid torus.

The distinguished block now has planar cone-free base with `u+2`
boundaries, hence Euler characteristic `-u`. Its reviewed Euler equation
and actual degree partition give

    D_*=mN(p-u),
    delta_0+sum_i delta_i=D_*.

Using (4.2)--(4.3), the partition becomes

    nu Delta/P=m(p-2u)-(p-1)C_sum.                      (4.4)

There is one more equation from the same cable cover. Transfer in that
cover gives

    f_0 M_0,0+sum_i f_i M_0,i=m m_M,
    f_0 M_0,0=m m_M+C_sum h_*.

These equations hold in the product remaining after the solid
companions are restored, before `Q_0` is glued. As
`lambda=-(m_M+h_*)/N`, transport through that actual collar gives on the
main edge

    pi_*(lambda)=-delta_0/(mN) m_0+(C_sum/m-1)h_C,
    pi_*(ell_K)=-N h_C.                                 (4.5)

Apply the covering map to (4.2), then compare the `ell_0` coefficients
in (4.5). This gives the signed companion equation

    nu=m(P-epsilon N)-P C_sum.                          (4.6)

Eliminating `C_sum` between (4.4) and (4.6) now gives

    nu L=P(1-2u)+epsilon(P-L_0).                        (4.7)

Equations (4.4) and (4.6) share the same collar and retained companions.
Dropping their common `C_sum` prematurely is the false independent-
passport inference that would leave a spurious chirality choice.

## 5. Both signs are impossible

The left side of (4.7) is positive. If `u>=1`, its right side is at most
`-P+(P-L_0)=-L_0<0`. Therefore `u=0`, so `C_sum=0`.

We also have `L>=L_0`. If the two cone orders divide different target
orders, this is immediate. If they divide the same target order, their
coprimality makes their product divide that order, and
`A+C<=AC<=max(r,s)<L`.

For `epsilon=-1`, (4.7) says `nu L=L_0`. Thus `nu=1` and `L=L_0`.
But (4.6) says `nu=m(P+N)>1`, a contradiction.

For `epsilon=1`, (4.7) and (4.6) say

    nu L=2P-L_0, nu=m(P-N).

From `N(p-1)=P-L_0` and `p>=2` we have `P-N>=L_0`. Since `m>=2` and
`L>=L_0`, it follows that

    nu L=m(P-N)L >= 2 L_0^2.

On the other hand `P=AC<=L_0^2/4`, giving
`2P-L_0<=L_0^2/2-L_0<2L_0^2`, again a contradiction. This excludes the
zero edge for either chirality and proves the claim.

## 6. Evidence and remaining branch

The proof uses the actual source sphere, primitive fibre degrees, edge
lattices, and simultaneous companion fillings. Its contradiction is
all-degree. It introduces no assumption that a retained fixed sheet is
missing, that local fibres are central in the full target group, or that
the cap can be independently rewhiskered.

`check_zero_edge.py` checks the signed elimination by solving for the
retained-companion term, verifies the two contradictions on an explicitly
bounded scalar family, and rejects sign and omission mutations. It is
arithmetic support only. The group-injection and marked collar arguments
are mathematical review obligations, not computational certificates.

The remaining branch has every `X_j!=0`. Formula (1.3) applies, but it does
not by itself exclude a simultaneous action satisfying the transverse
bound. An explicit action or an actual-source constraint on that branch
is still required. No full special-infinity exclusion, source entrance,
general cable recognition, or unrestricted JC2 theorem is claimed.
