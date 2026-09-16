# Complete classification in an arbitrary mixed polynomial subring

Status: AUTHOR-PROOF, independent review pending. Arbitrary polynomial degree in every variable and arbitrary mate degree. This strictly replaces the former three-exponent family restriction by arbitrary F; it does not assert coverage of every Keller component.

## Theorem

Let L in C[z] be nonconstant with L(0)!=0. Put S=y L(xy). For an ARBITRARY F in C[U,V], set P=F(x,S). If a polynomial Q has J(P,Q)=kappa!=0, then

    F(U,V)=a U+b, a in C*,
    P=a x+b, Q=(kappa/a)y+h(x), h in C[x].            (1)

Conversely all pairs (1) work. Thus no P genuinely depending on S has a polynomial mate. No support, homogeneity, parity, equivariance, or mate-degree hypothesis is imposed on F or Q.

## 1. The nonconstant boundary restriction

Use note 01 with T=zL and the actual surface uv=T(z). If F(0,V) is nonconstant, its restriction to EVERY missing E_alpha is the same nonconstant polynomial F(0,v). The produced extension theorem makes the actual polynomial mate global on the surface; the explicit global dual then contradicts its constant bracket. This is a transfer with supplied hypotheses, not an assumption that arbitrary plane maps extend to a Poisson surface.

## 2. The constant restriction, in the original polynomial ring

We give the required source-line lemma here so this continuation does not rely on an unpushed note.

**Lemma.** If P=sum_i a_i(x)y^i has positive y-degree and a polynomial mate of constant nonzero Jacobian, the positive-degree coefficients a_i, i>=1, have no common root.

Suppose they all vanish at x=c; translate c=0 and subtract P(0,y). Restriction of the entire Jacobian gives P_x(0,y)Q_y(0,y)=kappa. Both factors must be nonzero constants in C[y]. Hence each nonzero positive-degree coefficient has order h_i>=2 at zero, the constant coefficient has nonzero linear term, and Q(0,y)=lambda y+mu with lambda!=0.

Write min_i(h_i/i)=a/b in lowest terms and give x,y weights b,-a. The least part of P is F0(Z), Z=x^a y^b, where F0 is nonconstant and has weight zero. All other terms have strictly positive weight. After removing mu, let ell be the least weight of Q and H its nonzero least part. The affine restriction forces ell<=-a. Weighted Euler's identity gives

    J(F0(Z),H)=-ell*x^(a-1)*y^(b-1)*F0'(Z)*H.

This is nonzero and has weight ell+a-b<=-b<0. It is the unique lowest Jacobian weight, so cannot equal kappa. This proves the lemma, including all zero intermediate coefficients and all coefficient multiplicities.

Now if F(0,V) is constant but F depends on V, P(0,y) is constant and P has positive y-degree: P_y=F_V(x,S)(L(xy)+xy L'(xy)) is nonzero, since x,S are algebraically independent. The lemma excludes a mate.

Thus F is independent of V. Finally J(f(x),Q)=f'(x)Q_y=kappa makes both factors units, giving exactly (1).

## 3. All four inverse identities in the surviving class

Define

    A(U,V)=(U-b)/a,
    B(U,V)=(a/kappa)*(V-h((U-b)/a)).                  (2)

All denominators are nonzero constants. Direct substitution separately gives

    A(P,Q)=x, B(P,Q)=y,
    P(A,B)=U, Q(A,B)=V.

No unrestricted degree-one premise is concealed in this classification: it is proved exactly for the stated F(x,S) class.

## 4. Relation to the previous termination family

For m>=2, let L(z)=((1+z)^m-1)/z, so L(0)=m, and write w=1+xy, H=yL(xy). Then w^m=1+xH. Every former component

    a H^r+c H^s w^m

is F(x,H) with F(U,V)=a V^r+c V^s(1+UV), hence is excluded at once. More generally A(H)+C(H)w^m with arbitrary polynomial A,C, and EVERY arbitrary mixed polynomial F(x,H), are covered. Rational mates and finite formal slices from the previous packet are not forbidden: their failure of extension is the essential distinction.

## 5. Scope and exact evidence

The class is nontrivial even when F(0,V) has arbitrarily high degree, so the result is not simply another application of linear source-line rigidity. It allows arbitrary mixed lower terms in x and S. It does NOT license replacing a general polynomial P by an element of C[x,S], nor replacing S by a source coordinate; for nonconstant L it is explicitly not a coordinate.

The 769-assertion extension checker includes the polynomial image, native Poisson identities, the repeated-root pole argument, and twelve separate inverse identities for three surviving control pairs. Independent review and the repository promotion gate remain separate.
