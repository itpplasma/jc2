# Independent proof audit: C/29 -> C/32

Date: 2026-09-21.  This is a fresh review of the mathematical packet, not an
author edit, promotion, or repository commit.

VERDICT: PASS

REVIEWED SCOPE:

* C/29's split presentation of `B4`, the all-modulus puncture-homology
  extension, the central-involution averaging, and the character killing all
  contained ambient half-twists.
* C/32's invariant-lattice calculation, arbitrary crossed cocycle (including
  even moduli), the fixed-point dichotomy, and restriction of the C/29
  character to an arbitrary finite-index `H` with `phi(H)=B3`.
* The exact conditional consequence: under the standard marked-half-twist
  input, C4 implies
  `ab(H intersect ker(B4 -> B3)) = Z^2`, without assuming that `H` contains a
  chosen `B3` section.

FREEZE AND COORDINATION:

The candidate is frozen to research commit
`9d31431809138eac0a7aee10e07fcb833bc45c7e` (title: “Prove conditional
all-action exclusion for nilpotent braid fold images”).  The research
worktree was dirty; I read the candidate only with `git show` at that commit.
The relevant SHA-256 values are:

```
C/29-affine-family-universal-obstruction.md  028e91ebdffd518793ec188c57d644cf73d7a642cf95791f6e7e967ed9eb2245
C/32-braid-abelian-quotient-reduction.md     51de3da5d28a0a12b90900f010b1d6fe1be984b4e744995a121fe8f6b200d446
docs/proof-graph.yaml                         83ab144427e90cde606d4701b35571ab69ee9fc8cfd4f7df9563cacd965a137d
frontier COORDINATOR.md                       a880d6b3c73d6bf3587357aab23a29fdbd62b5a25dab4210a43fe3065777a04f
C/22 source used only for the fold application 205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9
C/23 review of that C/22 source             ded6efc1dba1a12a90824d0cbee0466b626390238f7157952f0c385ba4eb35ab
```

At this pin the graph entry `C_20260920_AFFINE_B4_ALL_MODULUS_OBSTRUCTION`
is `AUTHOR-PROOF` with `review: pending`; the coordinator says to review C/29
before its C/32 corollary.  No C/29/C/32 review file or active assignment was
found.  C/25 is explicitly only the independent p=3,5 review of C/24 and does
not review C/29.  Thus this packet is not a duplicate review.

RECONSTRUCTION AND EVIDENCE:

1. Split presentation.  With `x=ca^{-1}`, `z=(bxb^{-1})x^{-1}` and
   `c=xa`, the B4 relations give
   `alpha(x)=x`, `alpha(z)=x^{-1}z`, `beta(x)=zx`, `beta(z)=z`.
   These are automorphisms of the free group on `x,z`; their braid relation
   follows by checking both free generators.  Conversely these formulas make
   `c=xa` satisfy the three B4 relators, and the two maps are inverse on
   generators.  Hence the displayed `F(x,z) semidirect B3(a,b)` is a genuine
   split presentation, not an assumed free-kernel theorem.

2. C/29's character.  Let `K=ker(F -> (Z/n)^2)` and `V=H1(K;Q)`, for the
   affine action at modulus `n`.  The commutator-boundary word
   `D=x^{-1}z^{-1}xz` is fixed exactly by `alpha` and `beta`.  Attaching the
   `n^2` lifted D-cells to the finite abelian cover of the rose gives the
   torus cover, so the relative cellular homology sequence gives, equivariantly,
   `0 -> P -> V -> Q^2 -> 0`, with
   `P=Q[(Z/n)^2]/Q(sum_v e_v)`.  The class of `e_v` is the class of a lifted
   conjugate `tDt^{-1}`; changing `t` by an element of `K` changes it only by
   K-conjugacy.  Thus B3 permutes the labels linearly.

   The functional `f(e_0)=n^2-1`, `f(e_v)=-1` for `v != 0` descends to `P`
   and is B3-invariant.  On `V`, put `T=(ab)^3`.  Direct free-word
   calculation gives `(alpha beta)^6=Inn(D)`, hence `T^2=1` on `V`; on the
   quotient `Q^2`, `T=-I`.  Therefore
   `E=(1+T)/2` maps `V` into the embedded `P` and is B3-equivariant.  Since
   `T` fixes the distinguished class `[D]=e_0`,
   `L(v)=f(E(v))` is invariant and `L([D])=n^2-1 != 0` for `n>=2`.

   Writing `h=ks` in `H_n=K semidirect B3`, `chi(h)=L([k])` is a homomorphism
   to Q, vanishes on the B3 section, and has `chi(D)=n^2-1`.  For a conjugate
   `gag^{-1}` in `H_n`, conjugating by its B3 component reduces to
   `f' a f'^{-1}`.  Its membership in the stabilizer is equivalent to the
   z-coordinate of `ab(f') mod n` being zero, so `f'=kx^r`; since `x` commutes
   with `a`, this is `kak^{-1}`, killed by `chi`.  The standard `b,c` are
   ambient-conjugate to `a`, so all contained ambient half-twists are killed.
   The character therefore descends nontrivially to the all-fixed quotient.

3. C/32 without a section.  Let `H<B4` be finite index with
   `phi(H)=B3`, `F=ker(phi)`, `L=H intersect F`, and `M=ab(L) <= Z^2`.
   The full phi-image supplies lifts in H of `a` and `b`; their conjugation
   on `F_ab` is the section action because an inner F-conjugation is trivial
   on abelianization.  Thus M is invariant under
   `A=[[1,-1],[0,1]]` and `B=[[1,0],[1,1]]`.  Subtracting the A/B images of
   `(r,s)` gives both coordinate-axis components in M.  Finite index makes M
   finite index, so the gcd argument gives exactly `M=n Z^2`.

   Reduce modulo n.  The image `q(H)` in `(Z/n)^2 semidirect B3` projects onto
   B3 and has trivial intersection with the translation subgroup, because an
   element above the identity lies in L and has abelianization in `n Z^2`.
   Hence `q(H)` is the graph of a crossed homomorphism `tau`.  If
   `u=tau(a)`, `v=tau(b)`, the braid relation is
   `(I+AB-B)u+(A-I-BA)v=0`, i.e.
   `u_2=v_1=epsilon` and `2 epsilon=0` in `Z/n`.  Conjugation by a translation
   removes `u_1,v_2`, leaving `u=(0,epsilon)`, `v=(epsilon,0)`; this uses no
   division by 2 and is valid for even n.

   The action `(f,s)*w=f+s*w-tau(s)` has graph(tau) as the stabilizer of zero.
   The element `(0,a)` has fixed-point equation `(A-I)w=u`; its second
   coordinate is zero.  Thus epsilon nonzero means no conjugate half-twist
   can lie in H.  In that case the braid exponent, restricted to H, is a
   nonzero character (a finite-index H contains a positive power of `a`),
   while the half-twist normal closure is empty.

   If H contains an ambient half-twist, epsilon must be zero.  After the
   translation conjugacy, q(H) is the zero section, so for some `f in F`
   `H <= f H_n f^{-1}`.  Conjugate C/29's `chi_n` to this overgroup.  Every
   ambient half-twist in H is killed.  The element `f D f^{-1}` has a positive
   power in H by the finite-coset pigeonhole argument, and the restricted
   character takes that power to `k(n^2-1) != 0`.  Therefore the quotient by
   all contained ambient half-twists has a nonzero rational character.

   Consequently, for finite-index H with `phi(H)=B3`, C4 is impossible when
   `n>=2`; hence C4 forces
   `ab(H intersect F)=Z^2`.  No containment of a B3 section in H was used:
   only arbitrary lifts, the resulting cocycle, and a translation conjugacy
   were used.

FIRST BAD BRIDGE: none within the reviewed algebraic scope.

The essential application hypotheses not proved by C/29 or C/32 are
`phi(H)=B3` and containment of the actual retained meridians in the ambient
half-twist class.  The separate C/22 -> C/23 fold/link argument supplies the
first only under its reviewed meridian-preserving marked-cover context; the
source-to-B4 marked adapter supplies the second.  The C/22 source header still
says “independent review pending”, but at this pin C/23 reviews exactly the
C/22 blob hash above and the proof graph records the scoped independent PASS;
this audit does not broaden that result.  Without these inputs, the statement
“C4 alone forces full fold-kernel abelianization” is unsupported, not a
consequence of C/32's lattice argument.

REPLACEMENT ARGUMENT: none.  The central-averaging construction is a complete
repair of the possible extension/transgression issue in the affine family;
no puncture-orbit count or finite-prime extrapolation is being substituted.

CONDITIONAL SUFFIX THAT SURVIVES:

The C/32 Section 4 characteristic A5-kernel construction is algebraically
consistent and shows only that solvable quotient iteration cannot see every
proper finite-index fold kernel.  It does not compute its half-twist quotient.
The downstream C/41 nilpotent-image exclusion is therefore valid only after
this C/29--C/32 result and its `phi(H)=B3` application hypothesis are accepted.
Likewise, the monotonicity used by the later C/42 block argument is valid:
`H intersect F <= K intersect F` implies the full abelianization image for H
also holds for K; that step does not require C4 to descend to K.  I do not
review C/41 or C/42 here.
No conclusion about arbitrary B4 actions, a Keller source, or unrestricted JC2
follows.

UNNECESSARY DEPENDENCIES:

The full ordinary strand image `pi(H)=S4`, C/24's p=3,5 computations, and
C/32's Section 4 perfect-quotient example are not needed for the implication
`C4 + phi(H)=B3 => M=Z^2`.  A chosen B3 section is also unnecessary.

NON-CLAIMS:

This is not a source-to-B4 marked adapter, not a proof that `phi(H)=B3` for an
unmarked geometric source, and not a universal half-twist non-generation
theorem in the remaining `M=Z^2` sector.  It does not promote the graph node.

REOPENING CONDITION:

Reopen if the marked meridian/fold quotient does not justify the C/22
hypothesis `phi(H)=B3`, if the retained meridians are not contained in the
ambient half-twist normal closure, or if the exact split presentation,
equivariant relative-homology sequence, or central-square identity changes.

