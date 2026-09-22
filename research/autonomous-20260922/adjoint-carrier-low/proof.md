# A finite adjoint carrier on the unchanged plane

22 September 2026. AUTHOR-PROOF, fresh independent review required.
Owner: adjoint_carrier_low. Base revision is recorded in freeze.json.

## Exact statement and frontier

Put S=C[x,y], B=C[u], K=C(u), L=C(x,y), where u is a nonconstant
polynomial of total degree d, du is nowhere zero, and the generic fibre is
geometrically integral. Let C_K be its smooth projective completion and E
the reduced divisor of ALL points omitted from Spec(S tensor_B K). Markings
D below mean K-defined reduced effective subdivisors of E; equivalently,
Galois-stable subsets of geometric boundary points. Set

    H=Jac(u,-)=u_x partial_y-u_y partial_x,
    alpha=-dx/u_y=dy/u_x in Omega_(L/K),
    W_D={s in L : s alpha belongs to H0(C_K,omega_C_K(D))},
    V_d=span_C{x^i y^j : i+j<=d-2},
    A_d=image(B tensor_C V_d -> S).

For d=1 take V_d=A_d=0. The displayed differential uses either available
chart; it is globally defined, nowhere zero on the affine generic curve,
and alpha(H)=1. The theorem is

    W_D subset K A_d,
    (K A_d) intersect S=A_d,
    W_D intersect S=W_D intersect A_d.                 (1)

Furthermore A_d is free over B with the displayed monomial basis. Thus the
literal source intersection M_D=W_D intersect S is a finite free B-module,
is saturated in A_d, and is the kernel of a finite matrix over B. This
statement supplies a carrier for computing the full source lattice, not a
producer of its source unit ideal.

Original carrier: S itself. Information beyond quadratic/cyclic controls:
no restriction on either partial degree, genus, or singularities at infinity.
Consumer: the full canonical-space test, with any actual marking D<=E.
First meaningful checkpoint: lift the normalized logarithmic differential
through plane adjunction in the correct conductor direction. No mate,
rational slice, or inverse theorem is assumed or concluded.

## The generic coefficient lift

Write t for the generator of K=C(t), and let X be the plane projective
curve defined by F(X,Y,Z)=u^h(X,Y,Z)-t Z^d. Geometric integrality of the
generic fibre makes this a geometrically integral degree-d curve. Its affine
part Z!=0 is smooth by the hypothesis on du. Its finite normalization
nu:C_K->X is therefore an isomorphism on that affine part. In characteristic
zero the normal projective curve is smooth. Geometric integrality ensures
that its field of constants is exactly K; no extension of constants is
hidden in coefficient lifting.

Let T be the effective Cartier divisor cut out by Z on X. Every omitted
point has a strictly positive integral multiplicity in nu^*T. Consequently
D<=E<=nu^*T, including branches over singular infinity points.

Finite duality identifies

    nu_*omega_C_K = Hom_X(nu_*O_C_K,omega_X).

The trace is evaluation at 1. It is injective: at the generic point nu is
an isomorphism, and its source is torsion-free. More explicitly, after
trivializing the invertible dualizing module omega_X over a local domain R,
write R' for its finite normalization in the common fraction field. Every
R-linear homomorphism R'->R is multiplication by q in that fraction field.
Evaluation at 1 identifies these q with

    {q : q R' subset R} subset R,

which is the conductor ideal. Thus normalized regular differentials embed
into plane dualizing differentials, rather than the reverse. Tensoring this
injection by O_X(T) and using the projection formula gives

    nu_*omega_C_K(D) subset nu_*omega_C_K(nu^*T)
                         subset omega_X(T).           (2)

All inclusions are the identity on rational differentials, fixed on the
smooth affine locus. No smoothness of X at infinity is used.

Adjunction for the plane hypersurface gives omega_X=O_X(d-3); hence the
last sheaf in (2) is O_X(d-2). In the exact restriction sequence

    0 -> O_P2(-2) -> O_P2(d-2) -> O_X(d-2) -> 0,

H1(P2,O(-2))=0, so every resulting section lifts to a homogeneous form G
of degree d-2 over K. For d=1 the same sequence says there are no sections.
On Z=1, the adjunction generator can be normalized as the residue of
(dx wedge dy)/(u-t): with the convention d(u-t) wedge alpha=dx wedge dy
it is precisely -dx/u_y=dy/u_x. Twisting by T has trivialization 1 on
this chart. Thus the image of G is exactly G(x,y,1) alpha. The coefficient
of any differential in H0(C_K,omega(D)) therefore has total-degree <=d-2
in x,y over K. This proves the first assertion in (1), including d=1.

The imported ingredients were checked at the primary Stacks sources on
22 September 2026: [finite duality, Section 48.11, Lemma 48.11.4 and Remark
48.11.5](https://stacks.math.columbia.edu/tag/0AWZ), including the proof and
trace description; [Koszul adjunction, Lemma 48.15.5]
(https://stacks.math.columbia.edu/tag/0BQZ), full statement and proof; and
[plane-curve restriction sequence, Section 53.9]
(https://stacks.math.columbia.edu/tag/0BYA), through the cohomology argument
in Lemma 53.9.3. Their application here is to a finite normalization of a
projective integral hypersurface over a characteristic-zero field, and to
its rank-one regular immersion in P2. Equivalently adjunction follows by
applying Hom(-,O_P2(-3)) to the two-term resolution by F; the Ext^1 module
is O_X(d-3). The affine residue computation above fixes its normalization.

## Literal source saturation, including every special fibre

For each c in C the map V_d -> S/(u-c) is injective: a nonzero polynomial
of total degree <=d-2 cannot be divisible by u-c, whose degree is d.
This argument permits reducible and nonreduced fibres.

First suppose a B-linear relation between the monomials is zero in S.
Reduce it modulo u-c. Injectivity says every coefficient polynomial in B
vanishes at c. This holds for every c, so all coefficient polynomials are
zero. This proves freeness of A_d.

Next suppose f in S lies in K A_d. Clear coefficient denominators:

    q(u) f = sum_m b_m(u) m,

where q,b_m are in C[t] and m runs over the monomial basis. For each root
c of q, reduction modulo u-c and the same injectivity force every b_m to
be divisible by t-c. Cancel u-c in the domain S and repeat, including all
multiplicities. All factors of q cancel. Thus f is in A_d. This is literal
intersection in L, not an intersection in a chosen relative extension.
It proves the remaining assertions of (1).

For completeness identify K A_d with K^N, N=d(d-1)/2. W_D is a K-linear
subspace. Choose any finite K-matrix R with kernel W_D and clear its
entries' denominators to obtain a B-matrix R0 with the same K-kernel.
Then

    M_D=ker(R0:B^N -> B^r).

It is finitely generated and free because B=C[t] is a PID. Its quotient
in B^N is torsion-free since it embeds into B^r. Clearing denominators
in any vector of W_D also proves K M_D=W_D. The existence of R0 is not an
algorithm for determining the marking or the adjoint conditions.

## Scope and controls

The plane-specific step is the degree-d plane-curve adjunction followed by
H1(P2,O(-2))=0 and the exact Hamiltonian differential. The three-dimensional
control in docs/control-normalization.md has surface fibres instead of
these plane curves and supplies no instance of this differential statement.
Even a higher-dimensional carrier theorem would not imply invertibility.

This result does not say W_D=K A_d, that A_d alpha is logarithmic, that
M_D has positive rank, or that S M_D=S. For u=x+y^d with d>=2 the generic
curve is A1 with one boundary point, so W_E=0 although A_d is nonzero.
For d=1 the generic affine line likewise has zero W_E. These checks guard
against replacing the proved containment by an equality. No computational
experiment or independent review is claimed. The unrestricted source-unit
producer and JC2 remain open.
