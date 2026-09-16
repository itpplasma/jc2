# An all-degree original-plane extension obstruction

Status: AUTHOR-PROOF, independent review pending. No unrestricted JC2 conclusion. The proof is elementary and retains arbitrary polynomial degrees, all mixed terms, and repeated nonzero roots.

## 1. The actual chart and its missing components

Let T(z)=z L(z), where L(0)!=0 and deg L>=1. Put

    B=C[u,v,z]/(u v-T(z)),
    {u,z}=u, {v,z}=-v, {u,v}=T'(z).

In the ORIGINAL polynomial plane set

    u=x, z=xy, v=y L(xy)=T(xy)/x.

These are polynomials. Native differentiation verifies all three brackets, so this is a Poisson map with the original Jacobian convention. Over x!=0 it identifies the fields and rings B[u^-1]=C[x,x^-1,y]. At x=0 its image is the component E_0={u=0,z=0}, where v=L(0)y. The other components E_alpha={u=0,z=alpha}, for nonzero roots alpha of T, are missing. Repeated roots are retained, not discarded.

Every element of B[u^-1] has a unique finite Laurent form

    H=sum_k u^k h_k(z), h_k in C[z].

It belongs to B exactly when

    T(z)^(-k) divides h_k(z) for every k<0.          (1)

This follows either by reducing monomials using uv=T or by replacing every negative u-power satisfying (1) by a v-power. Thus the original ring and the larger surface ring are kept distinct.

## 2. An explicit global dual excludes even a sum of brackets

Give u,v,z weights 1,-1,0. Choose any nonzero root alpha of T. For H as above define

    Lambda(H)=[I(alpha)-I(0)]/alpha, I'(z)=h_0(z).    (2)

Polynomial antidifferentiation is meant; the value is independent of the integration constant. Then Lambda(1)=1 and

    Lambda({F,G})=0 for EVERY F,G in B.              (3)

Proof. For homogeneous terms,

    {u^k f(z),u^ell g(z)}
      =u^(k+ell)(k f g'-ell f' g).

Only ell=-k contributes to weight zero. If k=0 the bracket is zero. Otherwise the zero-weight term is k(fg)'. One of the two weights is negative, and (1) forces fg to be divisible by T^|k|. Hence fg vanishes at both 0 and alpha, so (2) kills this derivative. Finite bilinear expansion proves (3), without a degree cap. Consequently no global pair in B has nonzero constant bracket. This is a statement for u v=T(z), not for u^n v=T(z) with n>1.

## 3. Polynomiality plus transversality produces global extension

Let Pbar in B and let P=Pbar(x,yL(xy),xy). Suppose an actual polynomial Q(x,y) satisfies J(P,Q)=kappa!=0. Write

    p_alpha(v)=Pbar(0,v,alpha).

**Extension theorem.** If p_alpha is nonconstant for EVERY nonzero root alpha of T, then Q belongs to B, which contradicts (3). Thus such a P has no polynomial Keller mate, with arbitrary mate degree.

Proof. Q belongs initially only to B[u^-1]. Fix a missing E_alpha and use t=z-alpha at its generic point. The residue parameter v is a unit there and u=T(z)/v. Even if alpha is a root of multiplicity e>1, t is a uniformizer; u has order e and must NOT be mistaken for a uniformizer.

The Hamiltonian derivation D={Pbar,-} is regular there, and

    D(t)|E_alpha=-v p_alpha'(v)!=0.                 (4)

If Q=t^-N b(v)+higher, N>=1, b(v)!=0, then D(Q) has the nonzero leading term

    -N b(v) D(t)|E_alpha * t^(-N-1).

Derivatives of coefficient functions of v have no t-pole and cannot cancel it. This contradicts D(Q)=kappa. Q therefore has no pole at any missing E_alpha. At E_0 it is regular because y=v/L(z) is regular there and Q is an original polynomial.

Here is a literal descent proof, avoiding an implicit normality claim. Let e_alpha be the multiplicity of alpha in T. At E_alpha, a Laurent term u^k h_k(z) has order

    e_alpha*k+ord_alpha h_k.

If several terms attain the same least order, their leading coefficients are distinct powers v^-k times nonzero constants. They cannot cancel as rational functions of the transcendental residue parameter v. Thus absence of poles forces ord_alpha h_k>=-e_alpha*k separately for every k<0 and every root alpha. This is precisely the divisibility (1). Therefore Q is in B. The original Jacobian identity is the identity {Pbar,Q}=kappa in B, contradicted by Lambda. QED.

No equation for a rational mate has been confused with polynomial descent: original polynomiality supplies regularity on E_0, the actual differential equation supplies regularity on EVERY other E_alpha, and (1) explicitly performs the descent.

## 4. An effective criterion retaining all mixed terms

For an original polynomial P write its finite x-weight expansion

    P=sum_k x^k p_k(z), z=xy.

Assume P belongs to B, i.e. T^j divides p_-j for every j>=1, and put c_j=p_-j/T^j. Its component restrictions are exactly

    p_alpha(v)=p_0(alpha)+sum_(j>=1)c_j(alpha)v^j.    (5)

Therefore the extension theorem applies whenever

    gcd(L,c_1,c_2,...)=1.                            (6)

With only zero c_j the gcd is L and (6) deliberately fails. In particular, if the lowest-weight row is a nonzero constant times v^m, m>=1, the highest coefficient c_m is constant and (6) holds regardless of all other mixed rows. This is not a fixed-support computation.

## 5. Falsifiers and evidence

P=x,Q=y is a legitimate original-plane Keller pair. Every missing p_alpha is constant and y=z/u has a pole on the missing components; the extension hypothesis fails exactly where it must. When T is linear there is no second distinct root and the global dual does not exist; ordinary polynomial shears remain allowed. P=x+y^2 need not belong to B for a chosen nonconstant L; automatic surface coverage is not asserted.

The locally executed scripts/check_extension.py passed 769 exact assertions for the combined continuation package, including native-versus-abstract brackets, all-weight dual identities, original-ring divisibility, repeated-root uniformizers, pole increase, and four inverse controls. Finite tests calibrate the unbounded proofs above; independent mathematical review is still required. The script and its output are published in separate evidence checkpoints.
