# Universal affine-family C4 obstruction

AUTHOR-PROOF, UNREVIEWED. 20 September 2026. Astra discovery packet;
no promotion, source-geometric claim, or JC2 conclusion.
Base HEAD/main/origin-main after fetch:
`f6628facc38a5dc4f98817000eb36a937b0d0e82`.
Read-only C/24 SHA-256:
`537385863b64a7858f72b2534fe6e8b4776ee31dd68c53867f807c0303891f81`.

## Claim

For every integer n >= 2 let B4 act on (Z/n)^2 by

    a(X,Y)=(X,Y+X), b(X,Y)=(X-Y,Y), c(X,Y)=(X,Y+X-1).

Let H be the stabilizer of (0,0). Let N be the normal closure in H of
all G-conjugates of a,b,c that lie in H. Then there is an explicit nonzero
homomorphism H/N -> Q. In particular the all-fixed C4 condition fails.
For odd n the pure image is transitive by the argument already in C/24;
the obstruction itself requires neither primality nor oddness.

The reusable mechanism is a central-involution splitting of a puncture
homology extension. Counting puncture orbits alone would not prove this.

## 1. Exact semidirect presentation

Put x=c a^-1 and z=(b x b^-1)x^-1. Then

    B4 = F(x,z) semidirect B3(a,b),
    alpha(x)=x,       alpha(z)=x^-1 z,
    beta(x)=z x,      beta(z)=z,

where alpha and beta are conjugation by a and b. Here is a presentation
check, rather than an assumed free-kernel theorem.
From ac=ca get alpha(x)=x. Substitute c=xa in bcb=cbc, and use bab=aba:

    beta(x) = x alpha(beta(x)).

Thus alpha(z)=x^-1 z. Applying alpha beta alpha=beta alpha beta to x gives

    x^-1 z x = (zx)^-1 beta(z) (zx),

hence beta(z)=z. Conversely these formulas imply all three B4 relators
with c=xa: the middle relation reduces exactly to
beta(x)=x alpha(beta(x)). The displayed alpha,beta are automorphisms
(inverse substitutions are immediate), and direct substitution on x,z
gives alpha beta alpha=beta alpha beta. Consequently the maps in both
directions between these presentations are inverse, proving the asserted
semidirect product and freeness, without any additional kernel relation.

On the specified affine action, x translates by (0,-1) and z translates
by (1,0). Therefore the F2 action is abelianization modulo n followed by
the invertible coordinate map (r,s) -> (s,-r). Let

    K = ker(F(x,z) -> (Z/n)^2),   V=H1(K;Q).

Since a,b fix the base state, H=K semidirect B3. In particular the folded
kernel acts transitively for every n.

## 2. Puncture module, with its extension retained

Set D=x^-1 z^-1 x z. Direct substitution gives alpha(D)=beta(D)=D.
Start with the rose on x,z, and attach one 2-cell along D to obtain a
torus. Its abelian cover of degree n^2 has 1-skeleton with fundamental
group K and is again a torus (the lattice is nZ^2). The relative homology
sequence for adjoining all n^2 faces gives the equivariant exact sequence

    0 -> P -> V -> Q^2 -> 0,
    P = Q[(Z/n)^2] / Q(sum_v e_v).

The diagonal relation is the boundary of the oriented fundamental class
of the covering torus. The image of e_v is the class of t D t^-1 for
any word t with abelianization v modulo n. Changing t changes this by
K-conjugation, hence leaves its class unchanged. Since alpha,beta fix D,
their actions on these classes permute the labels by their linear actions
on abelianization. The map to Q^2 is induced by abelianization into nZ^2.
These observations also give a direct cellular proof of equivariance.

Define the invariant linear functional f:P -> Q by

    f(e_0)=n^2-1,       f(e_v)=-1 when v != 0.

It descends because these values sum to zero. Every invertible linear
action on (Z/n)^2 preserves zero and its complement, so f is B3-invariant.

## 3. The central element removes the extension obstruction

Let T be the action of (ab)^3 on V. This element is central in B3: if
Delta=aba=bab, then Delta interchanges a,b under conjugation and
Delta^2=(ab)^3. A free-word substitution gives

    (alpha beta)^6 = Inn(D).

For complete local checks, its values on the free generators are

    x -> x^-1 z^-1 x z x z^-1 x^-1 z x = D x D^-1,
    z -> x^-1 z^-1 x z x^-1 z x       = D z D^-1.

Since D belongs to K, its inner action on V is trivial. Thus T^2=1.
On the quotient Q^2, T=-I, as follows by multiplying the two 2x2
abelianization matrices. Hence for every v in V,

    E(v)=(v+T(v))/2

belongs to the embedded P. Since T commutes with B3, E is equivariant.
Define L:V -> Q by L(v)=f(E(v)), using the injective identification
of P with its image in V. This is a B3-invariant functional.
T fixes e_0, so L([D])=n^2-1 != 0.

This construction, not a puncture-orbit count, controls possible extension
or transgression loss. It works because the central involution is negative
on the filled-torus quotient and positive on the distinguished puncture.

For h=k s in the unique decomposition H=K semidirect B3, define

    chi(h)=L([k]).

Invariance of L makes chi a homomorphism. It vanishes on the entire B3
section, and chi(D)=n^2-1. This is an explicit rational character, specified
by finite word reduction, homology, and the displayed central averaging.

## 4. Every fixed meridian is killed

First consider g a g^-1 in H. Write g=f s with f in F2 and s in B3,
and put f'=s^-1 f s. Since s belongs to H, it suffices to consider
f' a f'^-1. Write the abelianization of f' modulo n as (r,t).
The affine action of a fixes precisely X=0, so this conjugate belongs
to H exactly when t=0. Then f'=k x^r for some k in K, and x commutes
with a. Therefore

    f' a f'^-1 = k a k^-1.

Thus every G-conjugate of a lying in H is H-conjugate to a, and chi
kills it. The generators b and c are G-conjugate to a, directly from
the adjacent braid relations. Hence their G-conjugates add no further
elements to this set. It follows that chi kills N and descends to H/N.
Its nonzero value on D proves the claim for every n >= 2.

## Verification and exact boundary

The free substitutions for (alpha beta)^3 and its square were executed
with a short independent free-word reducer during discovery. No finite
prime enumeration, group fingerprint, rank extrapolation, or numerical
homology result enters the argument. The proof's decisive review scopes
are the presentation equivalence, the equivariant torus relative-homology
sequence, the central square, and the fixed-conjugate reduction.

No equality H1(H/N;Z)=Z is asserted for general n; the nonzero rational
character is enough for this obstruction. No theorem about all finite
B4 actions or any geometric realization is asserted. The first remaining
application gap is an actual-source adapter: this excludes this explicit
affine action family from C4, not arbitrary Keller monodromy.
Independent Luna review is required before load-bearing use.
