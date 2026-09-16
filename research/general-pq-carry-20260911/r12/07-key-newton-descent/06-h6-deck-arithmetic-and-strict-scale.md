# R12-07: H6 deck symmetry forces a strict smaller arithmetic scale

16 September 2026. AUTHOR PROOF; independent review pending.
This note proves a new universal arithmetic consequence of the actual H6 source
extractor. It does **not** yet identify the smaller integer below with a complete
next marked Keller state; that state-realization step remains separate.

## 1. H6 source data

Use the actual prepared H6 starting face

    x=c+u t^rho,   y=t^(-h),
    rho>h>=1, gcd(rho,h)=1,
    p=rho-h-1,

with common face polynomial

    M(u)=u^r prod_i (u^h-lambda_i)^e_i,
    r>s>=0,
    at least one lambda_i !=0,

and positive common weight

    W=rho*r-h*s>0.

Let `(U,V)` be the upper endpoint of the same native common face. Since all
monomials lie on the primitive line `rho*i-h*j=W`, the endpoint difference is
an integral multiple of `(h,rho)`. Writing `E=sum_i e_i`, the displayed
factorization gives

    U=r+hE,
    V=s+rho E,
    deg M=U,
    W=rho U-hV.                                      (1)

These are merely the two descriptions of the same native face; no new corner
is introduced.

The reviewed H6 source-face theorem supplies a polynomial `S(u)` with

    W S'-(rho-h)(M'/M) S=C,       C!=0,
    rad(M) | S.                                         (2)

At the toric root,

    (rho-h)r-W=h(s-r)<0.                               (3)

Because M has the root 0 and at least one nonzero root, `deg rad(M)>=2`, so

    N:=deg S >=2.                                      (4)

## 2. Polynomial homogeneous uniqueness

**Lemma 2.1.** The homogeneous equation

    W H'-(rho-h)(M'/M)H=0                              (5)

has no nonzero polynomial solution.

**Proof.** Let `a=ord_0 H>=0`. Comparing the lowest power at u=0 in (5) gives

    W a=(rho-h)r.                                      (6)

But (3) says `0<(rho-h)r<W`. No nonnegative integer a satisfies (6). QED.

This is the same toric obstruction used in note 05, isolated here because it
also makes the deck action rigid.

## 3. Deck character of the source extractor

Let zeta be any h-th root of unity. Since

    M(zeta u)=zeta^r M(u),
    M'(zeta u)/M(zeta u)=zeta^(-1) M'(u)/M(u),          (7)

define

    S_zeta(u)=zeta^(-1) S(zeta u).

A direct substitution into (2) shows that S_zeta obeys exactly the same
inhomogeneous equation (2) with the same constant C. Hence S_zeta-S solves
(5), and Lemma 2.1 gives

    S(zeta u)=zeta S(u)                                (8)

for every zeta^h=1.

Therefore every exponent of S is congruent to 1 modulo h. In particular

    N=1+h q                                             (9)

for an integer q>=0. Since N>=2, q>=1.

This conclusion retains repeated roots and every coefficient-zero stratum. It
uses the actual H6 deck symmetry, not a generic-root assumption.

## 4. Leading degree equation

Since N>=2, the coefficient of u^(N-1) on the left of (2) must vanish: the
right side is a nonzero constant. Using `deg M=U` gives

    W N=(rho-h) U.                                     (10)

Subtract W from both sides and use (1):

    W(N-1)
      =(rho-h)U-(rho U-hV)
      =h(V-U).                                         (11)

With (9), cancel h:

    W q=V-U.                                           (12)

Thus the H6 source extractor determines an exact integral slope quotient q.

## 5. Primitive arithmetic and the strict smaller integer

Write

    d_T=gcd(U,V),
    U=alpha d_T,
    V=beta d_T,
    gcd(alpha,beta)=1,

and put

    w0=W/d_T=rho alpha-h beta.                         (13)

Equation (12) becomes

    beta-alpha=w0 q.                                   (14)

Since `gcd(alpha,beta-alpha)=1`, (14) implies

    gcd(alpha,w0)=1,     gcd(alpha,q)=1.               (15)

Now divide (10) by d_T:

    w0 N=(rho-h) alpha.                                (16)

By (15), w0 divides rho-h. Define the positive integer

    g=(rho-h)/w0.                                      (17)

Then (16) gives

    N=g alpha.                                         (18)

Combining (9), (14), and (17) yields the unimodular identity

    g alpha-h q=1.                                     (19)

Equivalently the primitive data admit the exact parametrization

    rho=h+g w0,
    beta=alpha+q w0,
    det [[alpha,q],[h,g]]=1.                           (20)

Finally the front-end starting-corner inequality gives `W>=rho`, while
`rho>rho-h`. Hence

    d_T w0=W>rho-h=g w0,

and therefore

    0<g<d_T.                                           (21)

This is the desired strict, well-founded integer decrease at the **arithmetic
level**. It is not guessed from Newton area, conductor size, or H-R; it is
forced by the literal H6 source equation and deck character.

## 6. Interpretation and exact remaining obligation

The degree of the source extractor is

    deg S=N=alpha g,                                   (22)

whereas the upper x-coordinate of the original common face is

    U=alpha d_T.                                       (23)

Thus the extractor has exactly the x-degree expected from replacing the common
source scale d_T by the strictly smaller integer g while retaining the same
primitive alpha.

This is highly suggestive of the lexicographic descent

    (d_T, deg_x K),                                    (24)

because:

- note 01 gives legal target moves that keep d_T and strictly lower deg_x K on
  every resonant key degree;
- equations (17)--(23) produce a canonical integer g<d_T from the unique H6
  source extractor on the nonresonant/high-centre side.

But (22) alone is **not** a legal next-state theorem. To complete A-DESC one
still must prove that the actual polynomial S is the common face of an allowed
next complete marked Keller state, with the second endpoint, source constant,
zero strata and polynomial descent transported, and that re-running the radial
machine cannot restore the previous d_T before the key coordinate drops.

No such state-realization is asserted merely from the degree identity. This
note therefore proves the strict arithmetic scale producer, not universal
A-DESC/H9/H10/JC2.

## 7. Useful base consequences

Equation (21) immediately excludes any actual H6 source satisfying the above
hypotheses with d_T=1. If the reviewed H6 preparation already supplies
d_T>2, this is consistent and gives at least one strict arithmetic step before
a possible low-scale boundary. A terminal proof still needs the exact marked
interpretation of that step and the low-scale base theorem; neither is silently
assumed here.
