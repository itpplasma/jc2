# Independent audit: two-spare-degree certificate

VERDICT: PASS (scoped universal theorem)

## REVIEWED SCOPE

I froze research commit `f7dff68f4a36cd6c4003544d180d379a67e4b437` and
reviewed only the universal line-certificate argument in
`TEMPLATE-REPAIR/01-two-spare-degree-certificate.md`, together with §6 of
`03-conductor-member-adapter-and-uniform-delta-bound.md`.  I did not review
the conductor-profile/member-adapter §§1--4, and I did not use the finite
checker as proof.

Frozen SHA-256 values (the exact blobs at that commit):

* `01-two-spare-degree-certificate.md`:
  `4c54f7e54a126db9d3aa24c1b511e95dd235c9871a610a190e69304aa4a2f92b`.
* `03-conductor-member-adapter-and-uniform-delta-bound.md`:
  `6359066cb1c824fb5866e89fb56f0c841fd1e8eb14a4fad9d343ebd7440b7a84`.
* The cited repaired universal-space review C/125 at this commit:
  `2156ddbf99e70623a49dff7e118dab9e93c69fd8eedd6e2db3348dfd9b07d1b0`.

The primary topological import is A. Hattori, “Topology of C^n minus a
finite number of affine hyperplanes in general position,” J. Fac. Sci. Univ.
Tokyo 22 (1975), 205--219, DOI `10.15083/00039752`.  I use only its C^2
form: pairwise-intersecting affine lines with no triple concurrence have
complement group `Z^r` (and for `r=2` this is directly `(C*)^2`).

## FIRST BAD BRIDGE

None in the reviewed scope.

## EVIDENCE: UNIVERSAL LINE CERTIFICATE

Let `h` be the product of the prescribed point factors, `D=deg(h)`, and
`h C[t] subset I`.  For a squarefree fibre of `p-u0` with roots `x_i`
avoiding the zeros of `h`, write `h_i=h(x_i) != 0`.

1. If `D=s-2`, the displayed choices
   `m_T=(t+T)h` and `q_T=(t^2+T^2)h` lie in `L0` and `L`: their degrees
   are respectively `s-1` and `s`, and the latter is monic.
2. If `D<=s-3`, `m_T` still lies in `L0`, while
   `q_T=q_*+T^2 t^2h+T^4h` remains monic of degree `s` in `L`; both added
   terms have degree at most `s-1`.  This uses exactly the full affine
   monic jet space and no additional fixed high-coefficient condition.
3. The slope difference is
   `(x_i h_i-x_j h_j)+T(h_i-h_j)`.  It cannot vanish identically: if both
   coefficients vanished, `h_i=h_j != 0` would imply `x_i=x_j`.
4. For a triple, concurrence is equivalent (up to a harmless sign) to
   `det[1,m_T(x),q_T(x)]=0`.  Dividing rows by `h_i` gives, in the boundary
   case,
   `D0+T D1+T^2 D2`, where
   `D0=det[b,x,x^2]`, `D1=det[b,1,x^2]`, `D2=det[b,x,1]`, `b_i=1/h_i`.
   Since `1,x,x^2` is a Vandermonde basis and `b != 0`, these three
   coefficients are not all zero.
5. In the interior case the determinant is
   `C0+T C1+T^2D0+T^3D1+T^4D2`; the last three coefficients are not all
   zero, so this is a nonzero polynomial of degree at most four.

The product of all pair factors and triple factors is nonzero.  Its degree
is at most `binom(r,2)+2 binom(r,3)` in the boundary case and at most
`binom(r,2)+4 binom(r,3)` in the interior case.  It therefore cannot vanish
at all integers `T=0,...,N`.  One such `T` gives distinct slopes and no
triple concurrence simultaneously.  The `r=2` case has no triple factor.
The sharpness example `p=t^r`, `s=r+1`, `h=t^r` has `D=s-1` and all
allowed directions constant on a `p`-fibre, so the one-degree improvement
cannot be made universally.

No numerical roots, finite enumeration, monodromy, coprimality, or
member-level assertion enters this proof.  The contrapositive “failure on
every admissible fibre implies `D>=s-1`” follows because admissible
squarefree fibres exist outside a finite set.

## EVIDENCE: EXACT UNIVERSAL `pi_1(Y_L)=Z` HYPOTHESES

The universal application is valid under these precise hypotheses:

* `L` is the nonempty full affine space of monic degree-`s` members of the
  homogeneous linear jet kernel; `L0` is its translation space and the
  constructed `m` is genuinely in `L0`.
* `B=L x C_u` is the full affine base, not an exact-type open subset.  Set
  `f(q,u,v)=(-1)^r Res_t(p(t)-u,q(t)-v)` and
  `Y_L=(B x C_v) setminus V(f)`.
* Since `p-u` is monic of degree `r`, `f` is monic of degree `r` in `v`.
  The root-incidence map
  `(q,t) |-> (q,p(t),q(t))` is finite onto its image (`t` satisfies the
  monic equation `p(t)-u=0`).  Its irreducible source has irreducible image
  of dimension `dim(L)+1`, hence an irreducible hypersurface; the image is
  exactly the resultant support.  Passing from `f` to its reduced support
  does not change `Y_L`.
* The certificate line is explicitly
  `Z={ (q0+tau*m,u0) : tau in C } subset B`.  On the two-plane
  `Z x C_v`,
  `f=prod_i (v-q0(x_i)-tau*m(x_i))` up to the chosen resultant sign.
  Distinct slopes and no triple concurrence make these `r` lines Hattori
  general-position.  Although `tau=0` may be a line intersection, a
  generic `tau_*` avoids the finitely many pair intersections, so the fibre
  over `(q0+tau_*m,u0)` lies in the reduced-discriminant complement and is
  the required whole `r`-punctured-line fibre.

For completeness, the fibre-surjection step has the needed hypotheses and
does not assert anything about arbitrary physical members.  Over the
reduced discriminant complement `U subset B`, projection is a locally
trivial bundle with fibre `C` minus `r` points.  The base `B` is simply
connected, so `pi_1(U)` is normally generated by component meridians.  For
each irreducible discriminant component `Delta`,
`(Delta x C_v) setminus V(f)` is nonempty (monicity) and connected (a nonempty
principal open of the irreducible variety `Delta x C`).  A meridian can be
filled in `Y_L` at a point of this vertical divisor; every lift differs from
the generic fibre image by a fibre element.  Thus the generic fibre group,
and hence the Hattori slice group, surjects onto `pi_1(Y_L)`.

The Hattori slice gives an abelian quotient source `Z^r`, so `pi_1(Y_L)` is
abelian.  Finally, the reduced irreducible affine hypersurface above has
`H_1(Y_L;Z)=Z`: the relative `H_2` of the contractible ambient affine space
and its complement is generated by a meridian of the connected smooth locus.
The singular locus has real codimension at least four and does not affect
this degree-two calculation; irreducibility makes the smooth locus
connected.  The long exact sequence identifies this relative group with
`H_1(Y_L)`.  Therefore
`pi_1(Y_L)=H_1(Y_L)=Z`.

## CONDITIONAL SUFFIX THAT SURVIVES

The reviewed result proves only the universal affine-incidence conclusion.
The separate member adapter and its source/geometric hypotheses remain
conditional exactly as stated in §4/§6; no conclusion about an arbitrary
member, all ordinary members, Keller maps, or JC2 follows here.

## UNNECESSARY DEPENDENCIES / NON-CLAIMS

The finite checker is a secondary consistency oracle, not evidence for the
universal theorem.  No conductor-profile calculation, member transport,
monodromy, or exact-singularity open condition was used.

## REOPENING CONDITION

Reopen if `L` is replaced by a nonlinear/exact-type open stratum, if extra
leading-coefficient/infinity conditions remove the displayed `h`-directions,
if the base is not the full affine `L x C_u`, or if a downstream use omits
the generic-shift/whole-fibre hypothesis for the certificate line.
