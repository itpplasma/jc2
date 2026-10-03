# Unsaturated extension: exact Yoneda class and a whole-plane purity countercontrol

2026-10-03. AUTHOR ARGUMENT / COMPLETED EXTENSION TEST.
Independent mathematical reconstruction NOT RUN. Unrestricted JC2 remains OPEN.
Read base: `c281ada3562dfb934209986158fd9f0d1509e0e2`.
Consumer: `B0_NEW_GLOBAL_INPUT`. Direct controller investigation requested by
user, not a dispatched worker or acceptance of any pending review gate.

## 0. Outcome and exact scope

The preceding filtered-gradient packet left open whether its UNSATURATED
extension, together with integrability of both source gradients, could supply
the marked conductor bound. This continuation computes its Yoneda class before
normalization, its generic normal form, and its point-supported second Ext.
It tests the proposed splitting/purity repair on actual polynomial plane
AUTOMORPHISMS, not only on non-Keller or Laurent controls.

The extension is generically the standard nonsplit extension of two cyclic
DVR modules. Its second Ext is the explicit sheaf associated to
`B/(Z^nu,w1,w2)(D-1)`. There are actual all-degree polynomial automorphisms,
with both gradient columns integrable and a full retained centre, for which
this point defect is nonzero of length `2m^2`. That control uses the NONCOPRIME
target exponents (r,s)=(2,4), and it does not refute a theorem restricted to the
coprime irreducible cusp. It refutes splitting or purity deduced from the Keller
condition and column integrability alone.

The first-order Hamiltonian observation is already in the repository's
22 September unconventional-mechanism audit. Its direct proof and formal
all-orders extension are reconstructed here as a safeguard, not a new discovery.
They do not give a finite polynomial deformation or a degree-preserving move.

No marked upper bound, source exclusion in the minimum-RNS scope, or universal
JC2 quantifier is discharged. In particular the second Ext must NOT be promoted
to a vanishing theorem merely because it has finite support.

## 1. The actual graded extension and its class

Use exactly the previous notation on the ORIGINAL source:

    S=C[x,y], R=C[P,Q], J(P,Q)=kappa!=0,
    B=C[X,Y,Z], p=deg P, q=deg Q, n=p+q-2,
    P0=P-a, Q0=Q-b, T=Q0^r-beta^r P0^s,
    D=max(rq,sp), d=deg T, nu=D-d.

Let A_h=P_h-a Z^p and C_h=Q_h-b Z^q, and retain the labelled matrix and vector

    M=[[P_h,X,Q_h,X],[P_h,Y,Q_h,Y]], g=(T_h,X,T_h,Y)^t,
    w1=-beta^r s A_h^(s-1) Z^(D-sp),
    w2= r C_h^(r-1) Z^(D-rq).

Then `M w=Z^nu g`, `det M=kappa Z^n`, and at least one entry of w is prime to Z.
As reconstructed in the parent, the exact extension and quotient resolution are

    0 -> I=(B/(Z^nu))(1-d) --1 maps to [g]--> G=coker M -> H -> 0,       (1)

    0 -> B(1-D) --v=(w1,w2,-Z^nu)^t-->
       B(1-p) + B(1-q) + B(1-d) --A=[M|g]--> B^2 -> H -> 0.           (2)

If nu=0, I=0 and the extension is trivial. Assume nu>0 otherwise.
The maps in (2) are exact: M is injective, the unique rational preimage of g
is w/Z^nu, and divisibility by Z^nu in a coefficient relation is forced by
the entry of w prime to Z. No hypothetical normalization action is used.

The Yoneda class xi of (1) is represented in Hom((2),I) by

    phi=(0,0,1): B(1-p)+B(1-q)+B(1-d) -> I.                         (3)

Indeed phi(v)=-Z^nu=0 in I. To identify its class, lift B^2 -> H to G by the
quotient map. The first two columns of A lift to zero; the last column lifts
to the specified generator of I. This is exactly the connecting construction
of the extension class. The ungraded/graded module distinction is retained.

For a homogeneous scalar h, annihilating the class by h is equivalent to the
existence of a polynomial row lambda=(lambda1,lambda2) in the corresponding
twists with

    lambda M=0 mod Z^nu,          lambda g=h mod Z^nu.                (4)

This follows because h phi is a coboundary precisely when it equals lambda A.
Equation (4) describes the class itself, not just the length of one normalized
image. Locally the same formula describes the sheaf extension. No assertion
is made that it has a solution for an arbitrary h.

Background convention: Stacks, tags 06XP/06XT/06XU, identifies Ext classes with
Yoneda extensions. The class and maps above are supplied explicitly.

## 2. Generic infinity: nonsplitting is forced, not a new sign

Localize at the generic point of the ORIGINAL infinity line. Its DVR V has
uniformizer t=Z and residue field C(P1). Some entry of M is a V-unit: a nonzero
positive-degree leading homogeneous polynomial has a nonzero X or Y derivative
in characteristic zero. Thus Smith reduction gives

    G_V = V/(t^n).

The generator of I_V has exact annihilator t^nu by (1); consequently, after
multiplying generators by units, (1) becomes

    0 -> V/(t^nu) -- multiplication by t^(n-nu) --> V/(t^n)
      -> V/(t^(n-nu)) -> 0.                                      (5)

For 0<nu<n,

    Ext^1_V(V/(t^(n-nu)),V/(t^nu)) = V/(t^min(nu,n-nu)),            (6)

and the class (5) is a unit generator. Proof: use the length-one free
resolution of V/(t^(n-nu)); lifting its generator to V/(t^n) sends the relation
t^(n-nu) to the generator of I_V. Equivalently, any proposed section would
lift 1 to 1+t^(n-nu)a; multiplication by t^(n-nu) cannot kill this element
in V/(t^n). At nu=n the generic H is zero; at nu=0 I is zero. These endpoint
cases are not called nonsplit.

There is also a global unsaturated statement. If d>1 and nu>0, the SHEAF
extension (1) cannot split on P2. The sheaf G is generated by its quotient
O^2 -> G, whereas

    Hom(O^2,O_(nu L)(1-d)) = H^0(O_(nu L)(1-d))^2 = 0.

The last equality follows from the standard sequence
O(1-d-nu) -> O(1-d) -> O_(nu L)(1-d) and H^1(P2,O(k))=0.
A retraction G -> I would therefore be zero, contradicting its restriction
id_I. This proves NONSPLITTING, not a contradiction to the actual source.

For example, the genuine automorphisms P=x+y^m, Q=y+P^k (m,k>=2), with
r=1,s=k,beta=1 and centre zero, have n=m+mk-2, nu=mk-1 and n-nu=m-1>0.
Their extensions already have the nonzero generic class in (6). This r=1
control does not address the minimum-RNS coprime r>1 scope.

## 3. The exact point-supported defect

Apply Hom(-,B) to (2). The final map has image (w1,w2,Z^nu), so

    Ext^2_B(H,B) = (B/(Z^nu,w1,w2))(D-1).                         (7)

After sheafification, (7) is the second sheaf Ext on P2. For nu>0 its support
is finite: it lies on Z=0, while at least one w_i restricts to a nonzero
homogeneous polynomial there. This is a FINITE-SUPPORT SHEAF. Its homogeneous
coordinate module need not be finite-dimensional over C; those notions are
not conflated.

At a closed point of the regular source surface, local duality identifies
this Ext^2 with the Matlis dual of the maximal finite-length submodule of H.
Thus nonzero (7) detects embedded point torsion in H. One may also use (7)
without this interpretation; the presentation computation is sufficient.

Degree cancellation nu>0 requires rq=sp: otherwise only one summand has degree
D, so it cannot cancel. For coprime r,s>1 in that balanced case, the top forms
satisfy Q_q^r=beta^r P_p^s. Unique factorization gives

    P_p=c L0^r,       Q_q=c' L0^s,

with a nonconstant homogeneous L0 and (c')^r=beta^r c^s. Hence the reduced
support of (7) is EXACTLY the zeros of L0 on the infinity line. At each such
point all three generators in (7) lie in the maximal ideal, so the sheaf is
nonzero there. This is a conditional necessary consequence of that degree
profile, not a proof the profile is impossible.

In particular a hypothetical minimum-RNS source with this degree cancellation
would force point torsion in H. To obtain a contradiction one would need a
separate SOURCE theorem prohibiting it at the precise coprime, complete-cusp
scope. The existence and support of (7) do not supply that theorem.

## 4. Whole-plane countercontrol to integrability-implies-purity

The proposed repair must not assert that the Keller condition and two exact
gradient columns make H pure. The following all-degree actual source refutes
that stronger assertion, while exposing the remaining coprimality distinction.

For every m>=2 put

    P=x+y^m,       Q=y+P^2,       J(P,Q)=1.

The polynomial inverse is y=Q-P^2, x=P-(Q-P^2)^m; both compositions are identities.
Choose the full retained centre (a,b)=(1,0) and exponents r=2,s=4,beta=1. Then

    T=Q^2-(P-1)^4
     =4P^3+(2y-6)P^2+4P+y^2-1,
    p=m, q=2m, D=4m, d=3m, nu=m, n=3m-2.

The two highest-degree terms cannot cancel for m>=2 since 3m>2m+1.
The COMPLETE T is reduced: in target coordinates it is the product of the
two distinct smooth factors Q-(P-1)^2 and Q+(P-1)^2; an automorphism preserves
that squarefreeness. Those factors meet at the retained centre. They are NOT
an irreducible coprime cusp, since gcd(2,4)=2.

Write U=P_h=X Z^(m-1)+Y^m. Then Q_h=Y Z^(2m-1)+U^2 and, up to nonzero constants,

    (Z^nu,w1,w2)
     =(Z^m,(U-Z^m)^3,Q_h)
     =(Z^m,U^2).                                             (8)

For the second equality use 2m-1>=m and reduce modulo Z^m in both directions.
There is one projective support point [1:0:0]. In the chart X=1 its local
algebra is

    C[[Y,Z]]/(Z^m,(Z^(m-1)+Y^m)^2).

It has length 2m^2. A direct proof avoids numerical inference: modulo Z^m,
the second equation is a monic degree-2m polynomial in Y. The quotient is
free of rank 2m over C[Z]/(Z^m), with basis 1,Y,...,Y^(2m-1). All its support
is at (Y,Z)=0, so completion changes no length.

Thus the unsaturated extension is globally nonsplit, its point torsion is
nonzero with arbitrarily large length, BOTH columns are actual gradients,
the whole source is A2, the map has no retained ramification, and the centre
is fully retained. It is still an automorphism.

This does not defeat a purity theorem using gcd(r,s)=1 and r,s>1: the control
fails exactly that target-curve premise, with retained cross-factor contacts.
It DOES rule out dropping that premise and deriving purity from integrability,
constant Jacobian, finite-support Ext, or whole-plane polynomiality alone.
No noncoprime control is combined with an unrelated coprime Laurent control.

## 5. Infinitesimal integrability: a pre-existing trap, made explicit

The 22 September unconventional audit already records the Hamiltonian tangent
space. It must not be rediscovered as a new source restriction. Here is its
exact adapter, including the limit of what it proves.

For a first-order deformation (P+epsilon U,Q+epsilon V) keeping kappa fixed,

    delta J=J(U,Q)+J(P,V)=0.

The polynomial one-form V dP-U dQ is closed, hence equals dK for a polynomial
K. Its coefficient degrees give deg K<=max(deg V+p,deg U+q), unless K is constant.
One explicit primitive is obtained by integrating its dx coefficient and then
the remaining dy coefficient; closedness makes the latter independent of x.
Consequently

    U=J(K,P)/kappa,        V=J(K,Q)/kappa.                       (9)

Conversely every such K gives delta J=0. The resulting source field is
X_K=(-K_y,K_x)/kappa and is divergence-free. This is an exact theorem on the
original polynomial source. It neither preserves an arbitrary fixed degree
bound nor supplies an algebraic-time polynomial flow.

Indeed exp(t X_K) acts on S[[t]] coefficient by coefficient. Its inverse is
exp(-t X_K), and it preserves the bracket, so every Hamiltonian tangent
integrates to a formal deformation with polynomial coefficients at each
finite t-order. More generally, any formal constant-kappa deformation of a
fixed F is formally right-equivalent to F: remove its first nonzero t-term
using (9), compose with exp(-t^j X_K), and iterate t-adically. At each order
only finitely many previous corrections contribute. This is an unrestricted
formal assertion, not a statement in S[t] or a uniformly bounded degree class.

An explicit boundary is K=-x^2 y, kappa=1:

    Phi_t(x,y)=(x/(1-tx), y(1-tx)^2),       J(Phi_t)=1.          (10)

It is the formal Hamiltonian flow of (x^2,-2xy). Every parameter jet is
polynomial, but for any fixed nonzero t its first component has a genuine
pole on x=1/t. It is not a polynomial plane automorphism at that parameter.
For P_N=sum_(j=0)^N t^j x^(j+1), Q_N=y(1-tx)^2 one has exactly

    J(P_N,Q_N)=1-(N+2)(tx)^(N+1)+(N+1)(tx)^(N+2).              (11)

Thus every chosen finite jet order can pass, while no truncation is an exact
Keller pair over C[t,x,y]. This falsifies a formal-to-polynomial inference,
not JC2. It also does not refute a theorem requiring an a priori uniform
source-degree bound in the deformation.

## 6. Disposition and actual remaining problem

Before: the unsaturated extension and joint integrability were a possible
repair after normalized lifting lost the marked conductor information.
After: its Yoneda class, generic nonsplitting, exact point defect, and an
all-degree whole-plane automorphism countercontrol are explicit. Unrestricted
infinitesimal/formal Hamiltonian deformation is already known not to provide
polynomial completion; the maps above make that distinction concrete.

Neither splitting nor general purity can be imposed as a consequence of the
Keller gradients alone. Finite Ext support is not vanishing. The coprime-cusp
point-torsion exclusion remains UNPROVED; it is a terminal-strength candidate,
not an accepted next lemma or evidence of proximity to a full proof. Moreover,
(7) has no intrinsic B_fin versus B_infinity marking. A length-only argument
would still need to restore that distinction at the SAME centre.

The remaining useful research question is whether irreducibility/coprimality
of the target cusp, absence of retained cross-factor contacts, and the FULL
polynomial source equations constrain this point defect or its marked
restriction beyond (1)-(11). No such implication has been obtained here.
A further proposal must define the map using those additional premises and
explain why (8) and (10) no longer satisfy its hypotheses. Do not commission
another generic extension, formal-flatness, purity-by-integrability, or finite
jet calculation under a new name. Keep the construction/sign consumers blocked
and preserve all independent reviews and other legitimate global routes.

The whole comparison family has not proved R_fin<=0 or I*T=0. No accepted
mathematical gate, source class, or unbounded JC2 quantifier is removed.
