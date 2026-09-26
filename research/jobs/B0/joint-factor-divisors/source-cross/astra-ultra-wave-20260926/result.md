# B0 source-cross: the missing marked conductor bound

MODE / RESULT: FALSIFY -> REPAIR; exact narrowing and precise block.
Consumer: B0_NEW_GLOBAL_INPUT. No promotion or B0 closure.
Base: fee96b67c543684cac7a329bba8dca8c3d714fb7.

The useful conclusion is a complete same-source reformulation of the missing
sign as a conductor bound on the *marked finite-target source boundary*.
Affine disjointness and the cusp conductor are valid, but cannot supply that
bound. Two exact localized controls identify the missing polynomial-source
hypothesis. The conductor bound below is an unproved conditional input.

## Fixed carrier and established premises

Fix one actual generic-centred literal RNS pair in S=C[x,y]:
P=x^(ru)y^(rv)+U, Q=beta*x^(su)y^(sv)+V, with the prescribed closed
rectangles minus their northeast corners, gcd(r,s)=1, 1<r<s,
J(P,Q)=kappa !=0 and mu=[C(x,y):C(P,Q)]>=2. The chosen centre lies in the
finite-etale target open. Set T=Q^r-beta^r*P^s=product T_i, H_i=T/T_i,
M=(r-1)(s-1). Use only this factorization, its complete projective
normalizations Cbar_i, and the actual retained/missing marks.

Packets 25,26,29,42,43,52 supply the centring, squarefreeness, inherited
cusps, z_i with P=z_i^r and Q=beta*z_i^s, component degrees f_i with
sum f_i=mu, and H_i dz_i=kappa*beta^(r-1)*z_i^M eta_i. These are reused
premises, not new claims. No old/new-centre factor identification is used.

## 1. Affine factor and conductor lemma

Every affine singularity of T=0 is an inherited irreducible (r,s)-cusp.
Consequently two distinct global factors cannot intersect in A2: their
intersection would give at least two local analytic branches. Thus
(T_i,T_j)=S for i!=j, by the Nullstellensatz, and

    D=S/(T) = product_i S/(T_i).

In particular every H_i restricts to a unit on its affine component.
This is a statement in S, not merely in a localization of S.

The normalization algebra is explicitly

    E=S[z]/(P-z^r, Q-beta*z^s).

Indeed it is the base change of X=Spec(S)->A2 along the target cusp
normalization A1_z->A2. Hence E is etale over C[z], and is regular.
The map D->E is finite (z is integral) and generically an isomorphism
(the Bezout exponents recover z), so E is the normalization of D.
This does NOT say E is finite over C[z]: the map to A1 may omit points.

The conductor c_D={a in E:aE subset D} is exactly z^M E, as an ideal
contained in D. To see this, away from z=0 the normalization is an
isomorphism. At each retained point over zero, completed local rings are
C[[z^r,z^s]] subset C[[z]], with conductor z^M C[[z]]. The semigroup
conductor is M: residues 0,s,...,(r-1)s modulo r give the largest gap
rs-r-s=M-1. Faithful flatness of completion proves the ideal equality.
Thus the finite normalization sequence and its conductor have no affine
cross-factor gluing; all such gluing in a complete model occurs at infinity.

## 2. Complete projective conductor and exact absent inequality

Take the reduced closure Dbar of the SAME T in P2, d=deg T, with
normalization nu: disjoint_union Cbar_i -> Dbar. For every branch p let
ell_p=ord_p(nu^*L_infinity), and let c_p be its total conductor exponent.
These include every branch of every factor, and all mutual contacts.
The normalization sequence is

    0 -> O_Dbar -> nu_*O_Cbar -> Q -> 0.

Locally its conductor is Hom(O_Cbar,O_Dbar). For a plane hypersurface the
residue is a generator of the dualizing module; finite duality identifies
regular normalized differentials with conductor times that generator.
Thus a local dualizing generator has differential order -c_p on branch p.
One can obtain this directly from Hom(B,A)*omega_A=omega_B for the finite
birational normalization of the one-dimensional Gorenstein local ring A.
Finite duality background: [Stacks, 47.15](https://stacks.math.columbia.edu/tag/0A7A),
read at Lemma 47.15.8; the reduction here is to degree -1 of that statement.

Put alpha_i=eta_i/H_i=dx/T_y on component i, interpreted using the other
partial when necessary. In the projective chart x=1/u,y=v/u, with
F(u,v)=u^d T(1/u,v/u), one has

    dx/T_y = -u^(d-3) du/F_v.

Changing the infinity chart only changes the generator by a unit. Therefore

    Delta_p := ord_p(alpha_i) = (d-3)*ell_p-c_p.             (A)

This is the total-curve conductor: if c_self,p is the conductor exponent of
the single global component, then

    c_p=c_self,p+sum_{j!=i} I_p(branch_i,Dbar_j).

Indeed T=T_i*H_i implies the local residue changes by division by the
product of all other local component equations. All cross-factor terms
are retained; multiple branches of T_i are already in c_self,p.

Let B_fin be ALL boundary points with 0<|z_i(p)|<infinity, interpreted
algebraically as z_i(p) in C*. Let B_inf be all points over z_i=infinity.
There are no missing z_i=0 points in the chosen generic-centred actual
source. Keep every unramified missing point in B_fin (its contribution is
zero); being unramified does not make it retained.

The exact original-source theorem sufficient for the sign consumer is

    JF-CONDUCTOR (OPEN):
    sum_{p in B_fin} c_p >= (d-3)*sum_{p in B_fin} ell_p.    (B)

This is minimal for the aggregate zero-defect consumer because (A) and the
reviewed identity give

    R_fin=sum_{B_fin} Delta_p
         =(d-3)*sum_{B_fin} ell_p-sum_{B_fin} c_p.

Thus (B) is equivalent here to R_fin<=0. It is a precise replacement
hypothesis, not a proof of (B) or independent evidence that (B) holds.
The stronger pointwise c_p>=(d-3)ell_p would also suffice. Effectivity
c_p>=0 alone gives the opposite kind of estimate and is inadequate.

## 3. Why the complete unmarked conductor budget gives no sign

Write k=#factors, G=sum genus(Cbar_i), n_inf=#B_inf. The total conductor
length, affine cusp contribution M*mu, and projective genus formula give

    sum_boundary c_p=d*(d-3)+2k-2G-M*mu.                  (C)

For B_inf the reviewed adjunction identity gives
Delta_p=(M-1)e_p-1, while for B_fin it gives Delta_p=e_p-1.
Moreover sum_{B_inf} e_p=mu and sum_boundary ell_p=d. Substitution into
(A),(C) yields precisely

    R_fin=2G-2k+mu+n_inf,

the sum of component Riemann-Hurwitz identities. Projective Bezout adds
that all pairwise component intersections, of total d_i*d_j, occur at
infinity; its contributions are already in c_p. It does not assign enough
of them to B_fin. The first absent control is this *marked distribution*,
not a missing affine cusp, cross-factor term, or total degree.

## 4. First failure: one exact pair, both factors simultaneously

On U=Spec C[x,y,1/(xz)], z=x^2+1, take

    P=z^2, Q=z^3+y/(4*x*z), J(P,Q)=1,
    T= y*(y+8*x*z^4)/(16*x^2*z^2).

The two reduced U-factors f_+=y and f_-=y+8*x*z^4 are disjoint because
their difference is a unit on U. Both normalize to P1_x with precisely
x=0,+i,-i,infinity removed. Their target parameters are t_+=z,t_-=-z,
not the same signed parameter. Their residue forms and complements are

    eta_+=eta_-=dx,
    H_+|f_+= z^2/(2x), H_-|f_-=-z^2/(2x).

The complete missing-point table, separately on EACH component, is

| x | target stratum | e | ord eta | ord H | Delta |
|---|---|---:|---:|---:|---:|
| 0 | t_+=1 or t_-=-1 | 2 | 0 | -1 | 1 |
| +i,-i (each) | t=0 | 1 | 0 | 2 | -2 |
| infinity | t=infinity | 2 | -2 | -3 | 1 |

All ordinary points of U on the factors are retained and unramified.
This defeats an inference from simultaneous affine disjointness, etale
base change, and all-factor adjunction identities to the desired sign.
It is not generic-centred: the entire cusp fibre t=0 is deleted. Nor is it
a polynomial A2 source. In A2 the two polynomial carrier factors intersect
at x=0,+i,-i; the localization hides exactly those intersections.

## 5. Substantive repair: retain the full generic cusp fibre

A second, separate exact source is U=Spec C[x,x^-1,y],

    P=x^2-1, Q=y/(2x), J(P,Q)=1,
    T= f/(4x^2), f=y^2-4x^2*(x^2-1)^3.

Here mu=2, the nonproper target line is P=-1, and the centre (0,0) lies
in the finite-etale open. The irreducible factor f has normalization

    x^2=z^2+1, x!=0, y=2*x*z^3.

Both cusps over z=0, namely x=+1,-1, are retained. Its conductor on U is
z^2 E. Nevertheless x=0 gives two missing points z=+i,-i, each with e=2.
At either point eta_f=dx/(4xz^3) and H=1/(4x^2), so Delta=1.
The other boundary points are the two points at infinity on the conic;
each has a simple pole of z and Delta=0. There are no missing zero points. Each retained cusp has Delta=-2;
every other retained point has Delta=0.
This repairs the generic-centre defect of the first control, but has only
one global component. The two controls are never combined into one source.
The remaining failure is polynomial extension through x=0; the actual
polynomial-source version of (B) is untouched.

## Conditional suffix, evidence, and next distinct test

If (B) is proved for the full literal RNS source, R_fin<=0 contradicts the
reviewed R_fin>=(s-1)(mu-1)>0. That conditional suffix survives intact.
Neither the affine lemma nor the complete unmarked conductor sequence
proves (B). These controls do not refute (B) for Keller polynomial planes.

Next distinct test: on a common resolution of the actual RNS pair and all
T_i, derive a bound on the conductor allocated specifically to B_fin from
whole-source polynomial extension and the full Jacobian identity. A repeat
of total conductor length, projective Bezout, or one-factor jets is not new.

certificate.py checks both exact rational controls and their valuations;
certificate-output.json records results. It includes independent Jacobian,
factorization, normalization and residue calculations, a polynomial
positive calibration, and a deliberately mutated negative Jacobian control.
provenance.json freezes archive input hashes and all deliverable hashes.
Fresh independent Luna review remains required for any promotion.
