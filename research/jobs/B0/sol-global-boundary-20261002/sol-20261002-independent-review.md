# Independent review: log Chern identity and positive-canonical controls

2026-10-02. Fresh Sol reviewer, distinct from the authors of these packets.
No review of my own source-chart theorem. No B0 or JC2 promotion.

## Frozen inputs

Exact base HEAD: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
SHA256 of `git diff HEAD --binary` at the initial freeze:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
The packets are untracked, so their individual content hashes are the
authoritative review freeze; the tracked diff digest alone does not include them.

* `sol-20261002-logforms.md`:
  `1360ca8cf5b177e601e1826c55e69fcaada30b4be513d0cb49d6b1cb37479481`.
* `sol-20261002-units.md`:
  `70fc90593d177e8e586cf0c28701d3d5e1dfe7aaf92f8156f600e7fe6fa13347`.
* Added control input `sol-20261002-controls.md`:
  `40a4f42819ef699fa689068997e996295366a65c9e6fd638145a3687618fc181`.
* Added topology input `sol-20261002-topology.md`:
  `870fb63504b3adc30a9a8905240bafb246f31bfe79d437efc5272d58fef9e137`.

Tracked diff SHA256 when the additional control was frozen:
`2c1daf885274705616ca5f1a723996227ab966d6da77bd7b0f12ff50136982af`.
Concurrent changes to unrelated shared files do not change the reviewed inputs.

## Verdict

**APPROVE EXACT NARROWING** for the frozen logarithmic identity and its
stated absence of a B0 conductor-allocation adapter.
**APPROVE SCOPED CONTROL** for both the smooth affine modification and its
same-source rank-three finite-normalizer realization. These are not Keller
sources, and no result retaining constant nonzero Jacobian is falsified.
No first invalid bridge occurs within the claimed identities or controls.
The authors correctly stop before canonical torsion, inversion, or B0-P.
**APPROVE (T1)-(T3) EXACT NARROWING**, including integral torsion-freeness,
for the subsequently supplied frozen topology packet. The conditional
(T4)-(T9) deductions also check under the stated QS hypotheses; this
review does not establish or promote QS itself.

## Independent logarithmic reconstruction

The differential map is injective as a map of locally free SHEAVES;
it need not be injective on every fiber. Locally the target normal parameter
pulls back to a unit times a monomial in the full SNC boundary equations,
which gives logarithmic extension. Its determinant divisor is

    R_log=R_f+D-H,    K_W+D=-2H+R_log.

For a finite-curve component the DVR different is a-1, H-order zero,
and the added source logarithmic equation contributes one: coefficient a.
For a finite-point contraction, target parameters have positive orders m,n,
and ordinary determinant order at least m+n-1, giving log order at least
m+n. For a component dominating target infinity the different order is
p-1, canceled by the source-log +1 and target-log -p. For a contraction to
an infinity point, orders p,q>=1 give remaining coefficient at least q.
These cases retain every component and include unramified missing primes.

**Target twist checked explicitly.** On the affine target with coordinates
r=X/Z,s=Y/Z use sections `dr tensor Z`, `ds tensor Z` of
`Omega_P2(log L_inf)(1)`. On the X!=0 chart put z=Z/X,w=Y/X. In the
local O(1) frame X the two sections are

    -dlog z,    dw-w dlog z.

They are a frame of the logarithmic cotangent bundle there. The analogous
Y!=0 chart covers the remaining infinity point. On Z!=0 they are dr,ds.
Thus the twist is globally trivial, rather than merely determinant-trivial.

The residue sequence gives

    c2(Omega_W(log D))
      =c2(W)+sum_i(K_W.D_i+D_i^2)+sum_(i<j)D_i.D_j
      =(3+n)-2(n+1)+n=1.

Twisting by H consequently gives `c1(E_bundle)=R_log` and
`c2(E_bundle)=1-mu+H.R_log`. Projection formula gives
`H.R_log=sum_j a_j f_j d_j`: contracted components have H-intersection
zero, infinity-dominating components have log coefficient zero, and the
finite-curve strict transforms are exactly the missing primes.

**The generic-section correction is legitimate.** Along finite-curve
components at least one tangential derivative is nonzero. Along infinity
components the pulled-back dlog z residue p is nonzero. Along finite-point
contractions both columns vanish in the source log frame. In fact, in local
target parameters their divisorial gcd order is `min(m,n)` in characteristic
zero. Hence G is precisely supported on finite-point contracted components.
Dividing by G leaves no common divisorial zero. For each of finitely many
boundary components the forbidden constant combinations form at most one
line in C^2; avoiding all of them gives a section with no divisorial zeros.
The two sections form a frame on X, so its zero scheme is finite and on D.
Smoothness of W makes the Koszul zero scheme regular of codimension two
when nonempty. Its length is therefore

    ell=c2(E_bundle(-G))=1-mu+H.R_log-G.R_log+G^2.

This reconstructs (L4), including its signs. No inequality on the exceptional
correction, and no identification with the marked B0 conductor, follows.

## Independent affine-modification and finite-control reconstruction

For `Y0: xz=y(y-1)`, the full-plane chart is
`x=a,y=ab,z=b(ab-1)`; the inverse formulas on x!=0 and y-1!=0 agree
and their union excludes exactly the line x=0,y=1. The global volume form
`Omega=dx wedge dy/x=dx wedge dz/(2y-1)` restricts to da wedge db.
At p=(0,1,0), x,z are regular parameters. Blowing up p and retaining the
x-chart deletes the strict boundary transform, leaving an exceptional A1.
The relative algebra generated by I/O(-D) inside O(*D) is finite type over
the affine base, so the asserted open is affine. In the local chart z=xv,
the pulled-back form is `x dx wedge dv/(2y-1)` and has divisor E.
There is no second zero divisor: the original form is nowhere zero and
the blowup adds precisely the exceptional divisor.

The control's coordinate w is DIFFERENT: `w=yz/x`, so z=xw/y near E.
The equation becomes `x^2 w=y^2(y-1)`. Differentiating gives

    y(3y-2)dy=2xw dx+x^2 dw,
    Omega=x dx wedge dw/[y(3y-2)].

Thus both packets' denominators are correct in their respective charts.
The y!=0 and y-1!=0 charts independently prove the four-generator
presentation is smooth and integral; they cover the whole scheme.
The inverse source formulas cover exactly the complement of
`E={x=0,y=1,z=0}`. There is one missing A1 and no omitted affine source prime.

For r=x+w,t=y, the multiplication matrices in basis 1,x,z are

    M_x=[[0,0,t(t-1)],[1,r,0],[0,-t,0]],
    M_z=[[0,t(t-1),r(t-1)],[0,0,-(t-1)],[1,0,0]].

They independently satisfy the three multiplication relations and commute.
The rational function `r=x+t^2(t-1)/x^2` has degree three over C(t), so
the generic basis is independent; spanning by the relations makes A free
of rank three. Smoothness, finiteness, and Frac(A)=C(a,b) identify A with
the actual integral closure, not a substituted cover.

Independent trace and determinant calculation gives exactly

    Tr(1,x,z) pairing=[[3,r,0],[r,r^2,3t(t-1)],
                      [0,3t(t-1),2r(t-1)]],
    det=(t-1)(4r^3-27t^2(t-1)),
    Norm(x-2w)=det(3M_x-2rI)=4r^3-27t^2(t-1).

Direct differentiation of the source P,Q gives
`J=a-2ab^3+2b^2=x-2w`, a nonconstant polynomial. Its irreducibility follows
from its primitive degree-one expression in a. E is not a component of
its divisor, since the restriction to E is -2w. Therefore the reduced
retained critical closure Hbar is the entire divisor of J and

    div(pi*(dr wedge dt))=E+Hbar.

At generic E, t-1=x^2w/y^2 has order two and r=w on E, proving e=2,f=1.
The retained component C of t-1 has order one, so div(t-1)=C+2E.
At r=0,t=1, the reduced finite fiber is only x=z=w=0 on E; the source
indeed misses that target point. Symbolic checks independently verified
the matrix identities, discriminant, norm, source J, and defining equations.
The geometric arguments above supply their interpretation.

## Independent integral topology audit

The subsequently supplied frozen topology packet gives the actual graph
and fibers, so the proof is now auditable rather than conditional on an
absent construction. Its duality applies only to smooth W0, not singular Y.
Either its compact-support cohomology sequence or the equivalent
Poincare-Alexander formula `H_k(W,W0)=H_(4-k)(D_inf)` gives the claimed
H2 kernel and vanishing H3. Connectedness of D_inf makes the orientation
map H4(W) to the relative top-dimensional group an isomorphism.
The full boundary strict-transform classes are an integral basis, by the
unit-triangular transformation from the usual total-transform basis.
Thus the restriction to D_inf is surjective, with no hidden finite index.

Each contracted complete curve is another element of that same basis,
disjoint from D_inf, so its class lies in the kernel. The subgroup generated
by these classes is primitive even INSIDE the kernel: its quotient embeds
in the free quotient of the whole H2(W). This proves the asserted lack
of torsion after contraction. Connected vertical graph components map
to one finite target point and, through the finite map, one Y point;
the actual connected-fiber argument identifies them as full contraction
fibers. Properness gives the topological quotient. Algebraic triangulation
and the pair sequences give H2(Y)=Z^r and vanishing higher homology.

Loop general position into X proves pi1(W0)=0. Collapsing the complete
connected trees preserves simple connectivity. Hurewicz then represents
the H2 basis by spheres; the simply connected homology Whitehead theorem
gives the claimed wedge equivalence. No singular affine-CW theorem is
needed. The already established disjoint A1 homeomorphisms give chi_c(M)=r.

The QS-dependent singular correction is explicitly conditional and is
consistent. The Thom calculation for the smooth pair (Y_reg,X) gives
H2=Z^r, H3=Z^s and the divisor Chern classes as the H2-cohomology basis.
Coning off the lens links yields the finite Z/n quotient in (T5)-(T6).
The boundary divisor's faithful normal character generates the local
cyclic group, so the image lattice is exactly direct sum n_i Z delta_i.
The same local Cartier obstruction gives Pic(Y) as direct sum n_i Z[M_i].
The c1 comparison is then justified by this explicit diagram, rather than
by identifying algebraic and analytic Pic through Stein theory. In
particular the finite quotient in (T5) is not torsion in H2(Y).
Neither the unconditional wedge topology nor these conditional local
corrections force the canonical class to vanish.

## Bounded supplement: frozen allocation packet

Reviewed `sol-20261002-allocation.md`, SHA256
`6bcdcff25e0be2715a9ce3d926961e2dbd41f741dd06f3ecd3527e6b18fb3102`.
Base remains `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
**APPROVE its stated exact narrowing**, with (1)-(5) explicitly conditional
on the inherited actual-source QS/tree hypotheses. No independent QS proof
or B0 marked allocation is supplied by this supplement.

For (7), let the COMPLETE reduced plane germ be `T=product_alpha f_alpha`,
with each f_alpha one irreducible analytic branch. Choose a generic local
projection x for which the derivatives below are not identically zero,
and let tau be its normalization parameter on branch alpha. The plane
complete-intersection dualizing/conductor calculation is

    c_alpha=ord_tau(T_y|alpha)-ord_tau(dx/dtau),
    c(f_alpha)=ord_tau((f_alpha)_y|alpha)-ord_tau(dx/dtau).

On this branch, `T_y=(f_alpha)_y product_(beta!=alpha) f_beta`.
Subtracting the two equalities proves (7), since
`ord_tau(f_beta|alpha)=I(f_alpha,f_beta)` for distinct branches.
Thus c(f_alpha) is the INTERNAL branch conductor, while c_alpha includes
all contact with every other LOCAL branch; replacing local branches by
global factors would be invalid. This requires a reduced germ on the
smooth original plane chart, as the packet states, not an arbitrary
singular surface Y chart.

The generic-order/flag distinction is correct within its stated scope.
For example smooth branches `y=0` and `y-x^N=0` have internal conductors
zero and contact N. Along the ambient divisor x=0 both branch equations
have generic order zero, for every N. Their point contact therefore is
not encoded in those generic divisor orders or divisor classes. This is
a local information-loss control, not a Keller realization; the full
equations or an embedded flag record can recover the contact.

The additional Pic/c1 proof also checks. Tree support duality makes
Pic(V) and H2-cohomology(V) the same quotient of their W groups. Vanishing
R1 rho_*Z identifies the pullback image with zero exceptional degrees.
Under QS, rational singularities and a small Stein quotient neighborhood
make an algebraic zero-degree bundle analytically trivial on its resolved
inverse image. Proper coherent analytification comparison and faithful
flatness then make rho_*L invertible algebraically, with pullback L.
This supplies the descent step rather than assuming it. It agrees with
the already approved conditional lattice calculation (T4)-(T9).
The rational coefficients `(e_j-1)/n_j` in (5) are consequently correct;
they do not define an integral line-bundle Chern class unless K is Cartier.
Read the cited [Stacks Lemma 31.30.2](https://stacks.math.columbia.edu/tag/0EBK)
and its proof for the rank-one reflexive/Weil-class interface only.
