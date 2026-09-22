# Two-pair Nori margins and the source polar-loss equality case

22 September 2026. Astra author packet. **AUTHOR-PROOF; independent review
required.** Initial base `c5eed1bc67e1af1e04afcd3d422cc601fa07a3bc`.
No universal special-infinity or JC2 exclusion is asserted.

This continuation adds finite source information to the reviewed Bridge-B
end package. Its main conclusions are:

1. On the actual complete irreducible two-pair target, the Nori margin is
   exactly `B_infty-E_fin`, where `B_infty=mr+beta-1` and `E_fin` is the
   full linear cost of resolving the finite nonnodes.
2. At the smooth one-prime residue-one source scope, the local index
   surplus is exactly the Milnor number of a generic inverse target line.
   The maximal source-index equality therefore forces rank one at every
   missing point.
3. If, in addition, finite singularities are ordinary nodes or isolated
   unibranch singularities, that equality case has the exact margin

       B_infty-e(I+h),                                  (0.1)

   where `h` counts singular analytic branches and `I` is their intrinsic
   excess. Positivity excludes this entire source class in every degree.

These are sufficient source conditions, not an assertion that all remaining
sources satisfy them. A polynomial target with compatible local finite germs
and the scalar source ledger has negative margin; that control does not
realize a global source action. The distinction is made explicit below.

## 1. Actual objects and the consumer

Retain `R=C[P,Q]` inside `S=C[x,y]`, its finite integral closure `A`,
`X=Spec(S)=A2`, `Y=Spec(A)`, and the actual finite map `pi:Y->A2` of
degree `mu>1`. The complete reduced nonproper divisor `C` is irreducible
with finite birational polynomial normalization. Assume `Y` is smooth,
`Y\X=M` is a single smooth affine line, and `M->C^nu` has residue degree
one. The normal index is `e>=2`. Keep the literal marked-cap hypotheses
when viewing this as a Bridge-B application; none is produced here.

The target normalization degrees and actual infinity data are

    n_1=mr<n_2=ms, gcd(r,s)=1, r>=2, m>=2,
    beta<ms, gcd(m,beta)=1,
    a=ms(r-1)+beta>0, J=C_(m,a)(T(r,s)),
    Delta=ms-beta>0,
    c_infty=m(r-1)(s-1)+(m-1)(a-1),
    B_infty=ma-c_infty=mr+beta-1.                       (1.1)

Exactly two characteristic stages are assumed, with the same marked
Puiseux/cable convention as the reviewed Bridge-B input. This is not a
claim that every special-infinity source has that description. The letter
`B_infty` is the signed cabling quantity, not the nonnegative source index
surplus and not the Keller-lift ring denoted `B` in the immutable target.

Resolve the actual projective closure at infinity until its strict
transform meets the full infinity divisor transversely at a smooth boundary
point. At finite points, leave ordinary nodes untouched and resolve every
other singular point until the strict curve is smooth there and transverse
to the full exceptional boundary. For the actual strict-curve multiplicities
at these finite blowup centers, including terminal multiplicity-one centers,
put

    E_fin=sum_(finite centers b) m_b.                    (1.2)

The literal consumer is the reviewed simultaneous Nori ledger, specialized
to this complete irreducible curve, followed by the abelian-complement
source consumer. A positive margin makes the full affine complement group
`Z`. Its actual end inclusion is then linking number. A transitive cyclic
action cannot have both the actual nontrivial missing meridian cycle and
retained fixed sheets, so it cannot be this Keller source. All maps use the
original affine pair; no source is assigned to a quotient or deformation.
Indeed the source ledger gives `mu-e=1+sum Delta_y>=1`, while a generator
of a transitive cyclic permutation group acts as one full `mu`-cycle.

## 2. Infinity resolution with both characteristic stages

The projective degree of the image is `d=ms`, since the normalization is
birational. At its unique infinity point use coordinates `(p/q,1/q)`.
Their orders in the reciprocal normalization parameter are

    m(s-r), ms.

Apply the subtractive Euclidean blowups to `(s-r,s)`, scaled by `m`,
including the equal-order blowup `(m,m)`. Since `gcd(s-r,s)=1`, the
linear and square multiplicity sums in this first block are

    S_1=m(2s-r-1), T_1=m^2*s(s-r).                      (2.1)

The elementary identities behind (2.1) are: for coprime positive integers
`u,v`, the Euclidean list including its final `(1,1)` blowup has linear
sum `u+v-1` and square sum `uv`. Subtract the smaller order from the
larger and induct; the terminal sums are both one.

After the equal-order blowup the strict curve lies at a smooth point of
one boundary component. One local coordinate has order `m`; the other
is a unit ratio, translated by its value. A toric choice of the unit ratio
is `q^r/p^s`. To read its first new exponent, normalize `p=z^(mr)`:

    q=z^(ms)(1+terms of orders z^(-m*j)+b*z^(-Delta)
                  +lower terms), b!=0.

The first exponent not divisible by `m` in the translated ratio is
`Delta=ms-beta`, with nonzero coefficient `r*b`. The other toric
coordinate has order `m`. Making that coordinate a pure `m`th power
by a normalization-parameter change does not alter this first non-`m`
exponent. Subtracting the finitely many lower powers of the boundary
coordinate removes the intervening multiples of `m`; this analytic
coordinate change preserves the sole boundary component. The remaining
orders are `(m,Delta)`, with `gcd(m,Delta)=1`.

The second Euclidean block consequently has sums

    S_2=m+Delta-1, T_2=m*Delta.                          (2.2)

It ends after the terminal multiplicity-one blowups, at a smooth transverse
intersection with a single boundary component. Higher terms cannot change
that stopping condition for coprime orders. Adding the blocks gives

    S_infty=3ms-mr-beta-1,
    T_infty=m^2*s(s-r)+m(ms-beta),
    C_infty^2=(ms)^2-T_infty=ma.                         (2.3)

Here `C_infty` denotes the strict curve after infinity resolution only.
The genus formula, with rational normalization, also gives

    2 delta_fin=(d-1)(d-2)-(T_infty-S_infty)
                =ma-B_infty=c_infty.                   (2.4)

This derives the finite delta budget without identifying it with a source
defect or assuming nodality. If `n` is the number of ordinary nodes left
after finite resolution, the reviewed genus/intersection ledger yields

    C_final^2-2n=3d-2-S_infty-E_fin
                 =B_infty-E_fin.                       (2.5)

The blowups are performed on the actual curve and the boundary is complete.
The base complement is `A2` minus the finitely many resolved target points,
which is simply connected. This Nori criterion applies when the right side
of (2.5) is positive. In particular, `B_infty<0` can never pass this
full-resolution Nori test, regardless of the finite germ costs. Bridge B
has already excluded `B_infty=0`; no source theorem excluding every
negative `B_infty` is supplied here.

## 3. The source surplus is an inverse-line Milnor number

For a finite analytic target branch occurrence `gamma` of multiplicity
`m_gamma`, residue degree one gives exactly one missing point `z` above
that occurrence. Let `ell_z` be the actual local finite-map degree there.
The reviewed orbit adapter identifies it with the same local orbit size.
The missing part is one `e`-cycle, so the source index surplus is

    b_z=m_gamma(e-1)-ell_z+1>=0.                         (3.1)

There is an intrinsic analytic interpretation of (3.1). Choose a generic
target line through `pi(z)`, transverse to `gamma`, and let `H=0` be its
inverse-image germ in the smooth source surface at `z`. Set

    nu_z=dim_C O_(Y,z)/(H_u,H_v).

The function `H` is reduced and smooth away from `z`: off `M` the map is
etale, and the chosen target line meets the critical image only at the
origin in this germ. A repeated component would contradict that generic
smoothness. The Milnor number is therefore finite, with value zero for a
smooth inverse line. Complete the chosen target coordinate to write the
finite germ as `(H,G)`. Its Jacobian is a unit times a defining function
of `M` to power `e-1`, since this is the only critical divisor. Hence

    I(H,J(H,G))=(e-1)I(H,M)=m_gamma(e-1),
    I(H,G)=ell_z.                                       (3.2)

The plane polar identity is

    I(H,J(H,G))=nu_z+I(H,G)-1.                          (3.3)

For completeness, (3.3) has a direct local proof. In generic source
coordinates `(u,v)`, differentiate along each normalized branch of the
reduced curve `H=0`:

    J(H,G)=-H_v*(G along the branch)'/(u along the branch)'.

Orders and summation give
`I(H,J)=I(H,H_v)+I(H,G)-I(H,u)`. On every polar branch `H_v=0`,
counted with its divisor multiplicity, differentiating `H` instead gives
`I(H,H_v)=I(H_u,H_v)+I(u,H_v)`. One-variable differentiation gives
`I(u,H_v)=I(u,H)-1`. These equalities prove (3.3); generic coordinates
ensure all intersections are finite. The smooth case follows directly
with `H` as a coordinate. This is the classical polar formula, also
derived in the author-level T123 local packet; no quotient/cap hypothesis
from that packet is imported.

Combining (3.1)--(3.3) proves the exact same-source identity

    b_z=nu_z.                                           (3.4)

It holds for arbitrary Puiseux depth at this smooth, sole-critical-axis,
residue-one germ scope. It does not hold with the Milnor number of the
target branch substituted for `nu_z`. Moreover

    nu_z=0 <=> rank(d pi_z)=1.                           (3.5)

Indeed a generic inverse line is smooth exactly when a generic target
linear combination has nonzero differential at `z`. Rank two is impossible
on the ramification divisor because `e>=2`.

## 4. Coupling to the original-source ledger

Write

    I=sum_gamma(m_gamma-1), P_pol=sum_z nu_z.

The reviewed source identities, on the complete original divisor, are

    Delta_y=mu-b_y e-#F^(-1)(y)>=0,
    mu-1=e+sum_y Delta_y,
    sum_y Delta_y=I(e-1)-sum_z b_z.

Here `b_y` is the number of target branches; it is not the surplus `b_z`.
Using (3.4), these become the exact polar-loss ledger

    mu-1=e+I(e-1)-P_pol,
    mu=(I+1)(e-1)+2-P_pol.                              (4.1)

In particular, the source-index equality

    mu=(I+1)(e-1)+2                                     (4.2)

forces `P_pol=0` and hence rank one at every finite missing point. This
deduces rank one from a literal original-source equality; it does not assume
that a smooth missing prime makes the finite map rank one.

At such a rank-one point the reviewed full-germ calculation applies.
Choose one target coordinate which is a source submersion and has order
`m_gamma` along the branch. In source coordinates the critical curve is
`u=v^(m_gamma)`, and the other target coordinate satisfies

    Q_v=(u-v^(m_gamma))^(e-1)*unit.

Integrating on the critical curve, after subtracting a function of `u`,
gives a nonzero leading term of order `m_gamma(e-1)+1`. The integral of
`(1-t^(m_gamma))^(e-1)` is nonzero, so cancellation of this coefficient
is not possible. Thus the entire branch has the single characteristic pair

    (m_gamma, m_gamma(e-1)+1).                           (4.3)

The two exponents are coprime, and its resolution to a transverse smooth
boundary point has exact linear multiplicity cost

    m_gamma+[m_gamma(e-1)+1]-1=e*m_gamma.                (4.4)

This calculation is local. It changes neither the original global target
coordinates nor the infinity data of Section 2.

## 5. A quantified uncovered special-infinity sector

Assume (4.2) and assume every finite singular point is either an ordinary
node or a unibranch singularity. Let `h` count the latter. Each is isolated
from all other branches at its target point, so its resolution costs add
without contact or shared-center corrections. Equations (4.3)--(4.4) give

    E_fin=e*sum_(singular gamma) m_gamma=e(I+h).

Therefore the exact Nori margin is (0.1). In particular this actual source
is excluded whenever

    B_infty>e(I+h).                                     (5.1)

Since `h<=I`, a condition expressed only in source degree and normal index
is

    B_infty(e-1)>2e(mu-e-1).                            (5.2)

Here (4.2) was used, so `I=(mu-e-1)/(e-1)`; (5.2) is not applied off
that equality case. The polynomial normalization also gives
`I=deg gcd(p',q')<=mr-1`. An all-degree sufficient infinity condition is

    beta >= (2e-1)mr-2e+2.                              (5.3)

Indeed (5.3) makes `B_infty>2e(mr-1)>=2eI>=e(I+h)`.
The degree range is unrestricted; it is nonvacuous as an infinity
inequality when `ms` exceeds the displayed threshold. There is no finite
source-degree enumeration or cutoff in this implication.

This removes the coprime-infinity hypothesis in this quantified source
sector: `m>=2` throughout. It does not reprove the already closed coprime
one-prime Stein sector. Neither the inequality nor the equality premise is
claimed for every actual source. Nonordinary multibranch points are not
admitted to (4.4) by summing independent branch costs; their actual shared
resolution must instead be used in (2.5).

### One multiplicity-two branch and at least one node

There is a sharper composition where (4.2) is forced. Suppose the finite
singularities are nodes and exactly one unibranch multiplicity-two germ,
with at least one node. Then `I=1`. At a node, smooth branches have zero
defect, so its actual source count is `mu-2e>=0`. Equation (4.1) says

    mu=2e-P_pol<=2e.

Consequently `mu=2e` and `P_pol=0`. The unique cusp is rank one, so its
full type is exactly `(2,2e-1)`. This sharpens the previously reviewed
divisibility `2e-1 | q` at the additional smooth-ambient/smooth-one-prime
scope: here the full exponent is `q=2e-1`, not an arbitrary multiple.
Its finite resolution cost is `2e`, and the exact margin is

    Nori_margin=B_infty-2e=B_infty-mu.                  (5.4)

Every such two-pair source with `B_infty>mu` is therefore excluded.
The first unresolved part of this subcase is `B_infty<=mu`; (5.4)
does not turn equality into a contradiction.

## 6. A target and local-ledger control with negative margin

The source-index equality alone does not bound finite resolution cost
below `B_infty`. The following actual polynomial target demonstrates
this while admitting all the listed local finite-map types and scalar
source counts:

    p(t)=t^4+t^3,
    q(t)=t^6+(3/2)t^5+(3/8)t^4-(1/16)t^3.              (6.1)

Its derivative gcd is `t^2`. At zero, `p` has order three and
`q+p/16` has order four with coefficient `7/16`, giving a single
`(3,4)` branch. Every other branch is smooth. Its off-diagonal pair
calculation gives the resultant

    -(t^6/4096)*(192t^4+480t^3+408t^2+168t+49).

After removing the diagonal cusp factor, the displayed quartic is
squarefree. The partner parameter is the unique value

    s=-144t^3-204t^2-85t-35

modulo that quartic. Substitution verifies that it is a fixed-point-free
involution, and the tangent wedge is nonzero at every root. Hence (6.1)
has exactly two ordinary nodes besides the `(3,4)` cusp and no triple
image. The finite pair scheme also proves birationality: a nontrivial
generic parameter degree would produce a positive-dimensional pair locus.
Finiteness follows from the polynomial `p`.

At infinity, `q` is the part of `p^(3/2)` of powers at least three.
Writing `z=p^(1/4)` gives

    q=z^6-(3/128)z^2+(3/128)z+lower terms.

Thus `(m,r,s,beta)=(2,2,3,1)`, `a=7`, `c_infty=10`, and
`B_infty=4`. The actual infinity resolution has five multiplicities two
and two multiplicities one, giving `C_infty^2=14`. The `(3,4)` cusp
has resolution multiplicities `3,1,1,1`, so

    E_fin=6, Nori_margin=4-6=-2.                        (6.2)

The local records fit `e=2`, `I=2`, `mu=5`, and `P_pol=0`. At the cusp,
the standard finite rank-one germ

    (u,v) -> (u,uv-v^4/4)

has sole smooth critical curve `u=v^3`, normal index two, local degree
four, and target branch type `(3,4)`. It has two retained sheets in its
missing orbit; adding the required single retained etale point gives the
degree-five local record. At each node there are two separate smooth-fold
missing germs of degree two and one retained etale point. Thus

    Delta_cusp=2, Delta_node_1=Delta_node_2=0,
    n_cusp=n_node_1=n_node_2=1,
    mu-1=e+sum Delta=4,
    mu=(I+1)(e-1)+2=5.

These are compatible local germs and the scalar source ledger on an actual
target. **They are not a representation of the full target complement, a
single global finite map, a source-sphere cap, or a Keller source.** No
independent basing of the local groups is used to pretend otherwise.
The control disproves positivity inferred from this stated conjunction
of target geometry, local types, and scalar equations alone. It does not
refute a positivity theorem that additionally derives a new relation from
the actual global action or original source. It is deliberately not called
an actual-action counterexample to the universal producer.

## 7. Exact remaining source adapter

For the full all-nonzero-edge Bridge-B residual, the missing implication is

    actual original source and its complete marked data
      => B_infty>0 and E_fin<B_infty,

or a different sufficient mechanism excluding the cases where this fails.
The reviewed end formulas do not supply either inequality. The original
source ledger now identifies its loss as a sum of actual inverse-line
Milnor numbers, but it does not control the complete finite resolution
cost. Even when that loss vanishes, Section 6 shows that target/local/
scalar compatibility alone does not force the required strict inequality.

The quantified sector in Section 5 is an actual-source exclusion with
explicit hypotheses. The remaining negative-`B_infty`, nonzero-polar-loss,
and nonordinary-contact sectors are not excluded here. The assertion that
their local records glue to one original source would itself require the
global map which the nine-sheet example lacked. No end connector, action,
prime marking, or retained leaf is changed anywhere in this packet.
