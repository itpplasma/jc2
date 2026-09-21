# Independent proof audit — conductor-member composition (§§5–7)

VERDICT: PASS (scoped to the frozen §§5–7 composition, conditional on the
separately reviewed §§1–4 profile adapter and the cited universal imports)

## REVIEWED SCOPE AND FREEZE

I reviewed with `git show` at research commit
`f7dff68f4a36cd6c4003544d180d379a67e4b437`:

* candidate `research/frontier-parallel-20260921/TEMPLATE-REPAIR/03-conductor-member-adapter-and-uniform-delta-bound.md`, SHA-256
  `6359066cb1c824fb5866e89fb56f0c841fd1e8eb14a4fad9d343ebd7440b7a84`;
* literal certificate `01-two-spare-degree-certificate.md`, SHA-256
  `4c54f7e54a126db9d3aa24c1b511e95dd235c9871a610a190e69304aa4a2f92b`;
* C/122 directional line lemma, SHA-256
  `ba1eedfdf366e9955625a3eee71b089608460f6fb077687e0f32b04c1e881528`;
* C/123 directional review, SHA-256
  `3eaf42c4038bf71df9661e0b1a9cf1bf5e99ae4c54f8efca2dc063aa9a619345`;
* C/125 universal fibre/H1 review, SHA-256
  `2156ddbf99e70623a49dff7e118dab9e93c69fd8eedd6e2db3348dfd9b07d1b0`;
* C/200 warning about the old member/universal implication, SHA-256
  `348e17d41000ffd48f5e28241125f7200fbf2c098f0f48195292f0d0f72e02c0`.

The separately supplied §§1–4 review is
`luna-review-conductor-local-profile.md`, SHA-256
`1ccdabd1e977ee59efee895ddeac75c9939eda718d99e879a1596d779c4ccc73`.
The supplied independent certificate-review receipt is retained as the
external dependency SHA `37dab2af0be73656a48105d6041da168e767b67d9d19dd1f9b747984aeb27938`.
I did not promote or edit any research file.

## FIRST BAD BRIDGE

None in §§5–7 after importing the exact §§1–4 local-profile result and the
scoped C/122 and C/125 repairs. In particular, the source does not silently
identify an arbitrary member with a universal space: it proves a fresh
directional slice at the actual member and uses a separate line certificate
only for the universal complement.

## EVIDENCE — ACTUAL MEMBER ADAPTER (§5)

1. The target change `w=v-lambda*u`, `ell=u` is invertible and, since
   `s>r` and `q` is monic, the actual resultant

       F(q,w,ell)=(-1)^s Res_t(q(t)-lambda*p(t)-w,p(t)-ell)

   is monic of fixed degree `s` in `ell`. Every `q in L` is birational:
   `[C(t):C(p,q)]` divides coprime `r,s`.

2. The generic direction is genuinely available. The dual rational functions
   `lambda=q_*'/p_*'` and `eta=q_*-lambda p` satisfy, in
   `K=C(lambda,eta)`, `d eta/d lambda=-p`; hence `p,q_* in K`, and
   birationality gives `K=C(t)`. Thus the dual parametrization is proper
   birational and has only finitely many singular/self-intersection lines.
   Tangents through a fixed singular point would put the dual curve in a
   line; the same identity would make `p` constant, impossible. The other
   exclusions (singular-point joins, flexes, derivative multiple roots) are
   finite. This is stronger than relying on the compressed C/123 wording.

3. Let `G=sum_(P,j)(m_(P,j)-1)`. The accepted local-profile adapter gives
   exactly the common derivative factor

       g=product_(P,j)(t-a_(P,j))^(m_(P,j)-1).

   The quotient derivative has degree `s-1-G`, fixed nonzero leading
   coefficient, and simple roots at the chosen member. The generic direction
   makes their projected values distinct from one another and from every
   retained singular value. The singular points/nodes and these smooth
   tangencies therefore give exactly

       N0=(number of finite singular points)+(s-1)-G

   support values. Roots cannot escape: the singular delta budget is already
   exhausted by §§1–4, and the residual derivative polynomial has fixed
   degree and nonzero leading coefficient.

4. Consequently the reduced global discriminant equation `d(q,w)` has
   generic `w`-degree `N0`; the actual parameter `q_*` has `N0` distinct
   roots, so its leading coefficient and `w`-discriminant are nonzero there.
   “No whole `w`-line” is literal: for each fixed member the degree-`s`
   polynomial `q-lambda*p` has finitely many critical/singular values.
   This also rules out parameter-only factors. These are precisely the
   exceptional-locus hypotheses of C/122, so its inclusion applies and gives

       pi_1(A^2 minus Gamma) ~= pi_1(Y_L).

   No genericity is inferred from the finite control; the analytic profile
   neighborhood plus the Zariski-generic point argument supplies it.

## EVIDENCE — UNIVERSAL SMALL-CONDUCTOR COMPOSITION (§6)

For `D=deg h<=s-2`, the literal two-spare-degree certificate applies to the
same homogeneous conductor space: `h*C[t]` is in its jet kernel, and it
produces `q0 in L`, `m in L0`, and a squarefree `p`-fibre avoiding `h=0`.
On the base `B=L x C_u`,

    f(q,u,v)=(-1)^r Res_t(p(t)-u,q(t)-v)

is monic in `v`. The C/125 fibre-surjection argument applies verbatim to this
affine base: every discriminant component has a nonempty connected principal
open vertical divisor because of monicity, so base meridians are fibre words.
The certificate line `Z={(q0+tau*m,u0)}` contains a whole generic `v`-fibre;
its complement is the arrangement of `r` lines with distinct slopes and no
triple concurrence. Hattori (with the direct two-line case) gives
`pi_1(Y_Z)=Z^r`, hence the fibre-surjection makes `pi_1(Y_L)` abelian.

The root-incidence map
`L x A^1 -> L x A^2`, `(q,t) |-> (q,p(t),q(t))`, is finite onto its image
because `p(t)-u` is monic. Its source is irreducible, so the resultant
support is an irreducible affine hypersurface. The standard meridian/H1
calculation imported in C/125 gives `H1(Y_L)=Z` (resultant multiplicities do
not alter the complement). Since the group is already abelian,
`pi_1(Y_L)=H1(Y_L)=Z`. This is a universal-space argument, not a member
shortcut.

## §7 CONTROLS AND CONDITIONAL SUFFIX

The exact replay of the frozen `check_conductor_adapter.py` and
`check_template_repairs.py` sources succeeded under Python 3.11/SymPy as
available in the environment. It confirms the displayed local conductor
jets, the A2-plus-node discriminant (`5` support values at `a=1`), the
certificate determinant identities, bounded witnesses, and mutation controls.
These are finite controls only; they are not used as the general proof.

The resulting theorem remains exactly scoped: coprime monic degrees,
birational polynomial members, fixed-p conductor space, and
`2*delta_bad<=s-2` for the cyclic conclusion. It does not cover
noncoprime/special-infinity members, reducible sources, arbitrary old
minimal-jet spaces, or Keller-source exclusion. The universal and member
claims must remain conditional if any of the frozen C/122, C/125, or §§1–4
interfaces changes.

## UNNECESSARY DEPENDENCIES / REOPENING

C/123 is useful as a cross-check but is not needed for the nonordinary
profile: the candidate supplies the conductor profile and the direct C/122
application. The finite controls likewise cannot certify topology. Reopen if
the conductor space is replaced by an exact-type open/nonlinear stratum, if
leading degrees or coprimality are relaxed, if the C/125 fibre/H1 lemma is
not imported in its literal affine-base scope, or if the claimed line slice
ceases to contain a whole generic fibre.
