# Finite-family source adapter; the affine-base ruling is unnecessary

23 September 2026. AUTHOR-PROOF requiring independent source/topology review.
Base: `ec86ae62e6164044823bd934ef905a4466f1480e`.
This is a proposed scope extension, not an already-reviewed application of
a two-prime theorem to a selected pair of primes. All primes are kept.

## 1. Claim, unchanged carrier and dependencies

Take the original Keller pair F=(P,Q):X=A2_C -> T=A2_C and its actual
finite normalization pi:Y->T, with the original open immersion X->Y.
Assume Y smooth, Y\X exactly a finite disjoint union M_1,...,M_k of smooth
A1 curves, and the COMPLETE reduced nonproper divisor C irreducible with
one polynomial normalization of coprime end degrees 2<=r<s. Assume each
M_i -> C has normalized residue degree one. Its normal index e_i may be 1.
No condition on the finite excess I or on k is added.

**Adapter A (author claim).** At these source hypotheses and the reviewed
actual-source/end interfaces below, the compact core of Y is the SAME
B4 with k normal-disk 2-handles, and their marked peripheral curves satisfy
(T1)--(T3) of `proof.md`, with

    a_i=(r+s-1)/e_i in Z_(>0),
    h=a_i*m_i-lambda_i.                                  (A)

Thus k>=3 is excluded by Theorem T. The k=1,2 exclusions have separate
existing consumers and are not reproved here.

Paths below are relative to `research/frontier-prompts-20260921/R1-TUBE/`:
- `slack-one-445e31a3-astra/review-cap-contract-second-20260921-db811329/review.md`,
  sections 1--6: same-source completion, one end, exact corner and collar.
- `multi-prime-stein-e7d79aad-astra/proof.md`, sections 1--3, and
  `review-luna-multi-20260921/review.md`, sections 1--3: simultaneous target
  tube, signed normal handles, actual pair-level B4; reviewed for TWO primes.
- The C/201--202, C/126 and local-retention/Euler interfaces are taken only
  as used and reconstructed by those scoped reviews, not from a stale map.
- At the refreshed base, `research/coord-20260922/w7r2-r1-yside-fibration-cap/`
  and its review already remove the excess-I restriction from the one-prime
  adapter. The fibration part of that packet is not load-bearing.

The following construction extends the FINITE simultaneous collar, not a
componentwise one-prime exclusion. The exact new source scope needs review.

## 2. One completion and all missing ends together

Normalize P2_target in the original source function field and resolve only
over target infinity. Y is smooth, so it is unchanged. Embedded resolution
of the full source boundary, still outside Y, gives one smooth projective
surface V, a morphism pi_bar:V->P2_target, and an SNC divisor

    B=V\Y,       E_full=B union all Mbar_i=V\X,
    pi_bar^(-1)(A2_target)=Y.

The support B of pi_bar^*L_infty is connected by the reviewed nef-big
connectedness argument. E_full is the rational boundary tree of the
original plane, by the actual-source completion interface. Each Mbar_i
is P1; its one missing point is at infinity. In this SNC model it attaches
to B once transversally. The closures are pairwise disjoint: an edge
between two of them, each attached to the connected B, would make a cycle.
All their attachment points are distinct smooth points of B. This is a
single global model, not k unrelated one-prime compactifications.

Write Mbar_i^2=-b_i. Because the actual map is Keller on X, on Y its
pulled-back volume has divisor sum_i (e_i-1)M_i. At the i-th corner choose
u_i,w_i with B={u_i=0}, Mbar_i={w_i=0} and Q=u_i^(-s). Residue degree one
identifies u_i with the SAME normalized target end parameter for every i.
Thus P|Mbar_i=u_i^(-r)A0(u_i), with the same holomorphic unit A0.

The one-corner integration is unchanged by the number of other disjoint
corners: omega=u_i^(A_i)w_i^(e_i-1)U_i du_i wedge dw_i, U_i a unit.
Absorb an e_i-th root of a unit into w_i. Adjunction on Mbar_i, which meets
only its one B component and no other Mbar, gives

    A_i=e_i*b_i-2,
    P=u_i^(-r)(A0(u_i)+u_i^(k_i) w_i^(e_i)),
    k_i=e_i*b_i+r+s-1.                                  (B)

Projective regularity of P/Q gives k_i+s-r>=0. No other missing prime
contributes to this adjunction intersection because the closures are
disjoint. This is where singular Y or singular/intersecting M would
invalidate the argument.

## 3. One finite-family collar, not pairwise independent caps

Use the reviewed target deformation A_t=(1-t)A0+tA0(0) in the normalized
tube coordinates T_t(u,eta)=(u^(-r)(A_t(u)+eta),u^(-s)). Coprimality
separates the s root disks over a fixed Q. The SINGLE target vector field
with dQ/dt=0 and dP/dt=u^(-r)(A0(0)-A0(u)) on the inner disks preserves
the labelled eta coordinate. It is used for all inverse-image corners.
There are no separately chosen target twists.

Let H=log(f composed with pi_bar), with the reviewed target exhaustion f
chosen to equal |Q|^2 in the common infinity cone. Choose ONE plumbing
exhaustion H0 with the same positive logarithmic pole coefficients along
B and H0=H=-2s log|u_i| on every full missing corner. The corners are
pairwise disjoint and FINITE, so these prescriptions patch simultaneously.
For a common boundary radial field V0 with d(H0+t(H-H0))(V0)>0 on the
small collar, the reviewed vector field

    Z_t=-(H-H0)*V0 / d(H0+t(H-H0))(V0)

identifies the large levels and vanishes identically on ALL missing
corners. Shrinking finitely many neighbourhoods gives one uniform collar
and one cutoff. Hence all markings are fixed by the same source flow.

Choose N>max(0,k_1,...,k_k), one sufficiently small epsilon, and a common
target radius delta=c*epsilon^N. In corner i put
rho_i=(delta*epsilon^(-k_i))^(1/e_i). The actual missing solid tori are

    |u_i|=epsilon, |w_i|<=rho_i,
    eta=u_i^(k_i) w_i^(e_i).                            (C)

Every rho_i tends to zero. Properness of the finite map near the compact
target core circle and the disjoint inverse-image components allow one
choice of c for every missing AND retained torus. Restore all retained
neighbourhoods before capping. Their finite intersections with M_i lie
inside its full disk neighbourhood, not in deleted punctures.

The k disjoint truncated complex curves Delta_i=Mbar_i\N(B) are disks.
Their full normal bundles can be chosen disjoint and to agree with (C)
on the fixed collars. Taking their union with N(B) is a neighbourhood of
E_full. A common boundary-only resolution with the source P2 identifies
its complementary core with standard B4, with the complex orientation.
Restoring the k disk bundles attaches k ordinary 2-handles to this SAME
B4. This uses the reviewed local boundary-blowup core comparison; its
induction has no dependence on the number of marked disks. Their attaching
link may be nonsplit; no pairwise linking number is set to zero.

## 4. Fibre degree, sign and the actual Seifert link

The outer torus-knot exterior surjects onto pi1(A2-C) by the reviewed
complete-coprime-end interface. Thus the cover is connected, and the
image z of its regular fibre is central in the transitive sheet action.
The reviewed retained-set argument preserves the actual generic retained
set R0 and the source-fibre set over every finite singular point. It does
not identify R0 with the meridian fixed set: an e_i=1 missing sheet stays
missing. With o=ord(z), all z-orbits have length o, so o divides mu, the
retained degree d and every n_p. The SAME source Euler identity

    1=mu*chi(A2-C)+d*chi(C-Sing C)+sum_p n_p

forces o=1 for any number of missing primes. Consequently every regular
fibre lifts with degree one.

In each of the simultaneously fixed corners use the positive w_i circle
m_i and positive u_i circle d0_i. The unchanged signed calculation of the
reviewed two-prime adapter gives

    h=(k_i/e_i)m_i-d0_i,
    lambda_i=d0_i-b_i*m_i,
    h=((r+s-1)/e_i)m_i-lambda_i.

Here lambda_i is the positive meridian of the oriented attaching core in
the SOURCE S3, not an arbitrary meridian chosen in a filling. The normal
frame w_f,i=u_i^(b_i)w_i and the inward-to-the-disk boundary orientation
are precisely the signed product-bundle calculation in the cited review.
All corners have that same complex orientation; adding other disjoint
corners does not introduce a sign choice.

The degree-one lift makes h an integral primitive slope; the displayed
(d0_i,m_i) basis then gives e_i|k_i, hence a_i=(r+s-1)/e_i positive integral.
The Seifert fibration on the exterior extends over retained meridian
fillings (multiplicity one) and over these missing fillings (multiplicity
a_i). The result is the actual source S3, and K_i are its corresponding
Seifert core fibres, with the orientation and framed parallels just
specified. This supplies (T1),(T2). The constructed trace lies in the
smooth affine surface Y, which is Stein, supplying (T3).

This completes the author-level finite-family adapter. No use was made of
an A1-fibration Y->A1, a common regular source coordinate, a detached cap,
a guessed longitude, or a homology-sphere substitute for the source S3.

## 5. Exact remaining work and handoff

The topological consumer in `proof.md` is simpler than the two-prime
Chern-vector arithmetic: two regular caps produce a +2 sphere directly;
the only remaining three-cap pattern is decided in BOTH Hopf orientations.
A review must reconstruct the finite-family adapter separately, especially
(C), the same signed lambda_i, and the actual B4/Seifert-core identification.
Existing reviews cover the predecessor with one/two primes; they are not
an independent review of this all-k extension.

Within complete irreducible coprime support, composition with the existing
one-/two-prime consumers would leave only sources outside smooth
residue-one admission (singular Y, a non-smooth/non-A1 missing curve, or
some f_i>=2). Special infinity and reducible support remain outside scope.
Do not call this all of R3, R4/R5 closure, or a proof of JC2.

Controls: a punctured-plane source fails the literal B4/source Euler input;
a threefold fails the surface normal-disk and boundary-tree construction;
a non-Keller finite map can have extra retained zero divisors in omega,
changing (B) and the slope. The genuine affine non-Keller control in the
two-prime predecessor is therefore not contradicted. A general A1-ruled
surface provides none of these marked source interfaces by itself.
