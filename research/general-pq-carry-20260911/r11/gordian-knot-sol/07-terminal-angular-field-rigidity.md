# Terminal angular-field rigidity: the contact polynomials generate C(z)

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH.

This note proves a field-theoretic rigidity consequence of the exact terminal Wronskian. It strengthens the interpretation of the H9 contact passport and the invariant-field descent problem, but does not by itself exclude the contact.

## 1. Abstract field theorem

Let `h,k in C[z]` be nonconstant polynomials and let `m,n` be positive integers. Assume

    n h' k-m h k'=C                                    (1)

for a nonzero constant `C in C^*`.

Put

    F=C(h,k) subset C(z).                               (2)

**Theorem 1.1.**

    F=C(z).                                             (3)

### Proof

The extension `C(z)/F` is finite and separable because h is nonconstant and characteristic is zero.

In Kahler differentials over C, (1) gives the exact identity

    C dz=n k dh-m h dk.                                 (4)

The right side belongs to the image of `Omega_(F/C)` inside `Omega_(C(z)/C)`; in particular `dz` itself descends from F with no coefficient from `C(z)\F`.

Let `sigma:C(z)->M` be any F-embedding into a normal closure M. Applying sigma to (4), and using that sigma fixes h,k and therefore dh,dk, gives

    d(sigma(z))=dz.                                     (5)

Hence

    d(sigma(z)-z)=0.                                    (6)

The algebraic function field M has constant field C because C is algebraically closed and M is algebraic over C(z). Thus

    sigma(z)=z+c_sigma                                  (7)

for some constant `c_sigma in C`.

But sigma fixes the nonconstant polynomial h, so

    h(z+c_sigma)=h(z).                                  (8)

If `c_sigma !=0`, the difference `h(z+c_sigma)-h(z)` has degree `deg h-1` and leading coefficient `(deg h)*(lc h)*c_sigma !=0`, contradiction. Therefore every F-embedding fixes z.

Since the extension is separable, it has exactly `[C(z):F]` embeddings into a normal closure. There is only one, so the degree is one and (3) follows. QED.

No polynomial-Luroth theorem, root separation or genericity assumption is used.

## 2. Terminal multiplicative characters generate the same field

At an H9 terminal contact choose Bezout integers a,b with

    a m+b n=1                                           (9)

and define

    R0=h^a k^b,
    psi=k^m/h^n.                                        (10)

The exponent matrix

    [[a,b],[-n,m]]

has determinant one. Its inverse gives

    h=R0^m psi^(-b),
    k=R0^n psi^a.                                       (11)

Therefore Theorem 1.1 implies

    C(R0,psi)=C(h,k)=C(z).                              (12)

So the radial target character R0 together with the invariant angular character psi is a birational coordinate system on the entire terminal boundary component.

This gives a conceptual explanation of why the terminal face is already maximally informative at function-field level: there is no additional angular parameter hidden beyond the two target characters.

## 3. Combine with the exact H9 passport

R9-02 proves under its exact terminal whole-face degree hypothesis that, after a nonzero scalar normalization of psi,

    psi:P^1_z -> P^1                                   (13)

has degree

    N=m n E                                             (14)

and passport

    0:        m^(nE),
    infinity: n^(mE),
    1:        ((m+n)E-1), 1^((mn-m-n)E+1).              (15)

Hence

    [C(z):C(psi)]=N.                                    (16)

For every positive integer q,

    [C(z):C(psi,R0^q)]<=q,                              (17)

because R0 satisfies `T^q-R0^q` over `C(psi,R0^q)`. Therefore

    [C(psi,R0^q):C(psi)] >= ceil(N/q).                  (18)

This lower bound is purely field-theoretic and exact.

## 4. Global V-constant field

Return to an actual polynomial Keller pair. Put

    K=C(P,Q),
    L=C(x,y),
    zeta=Q^m/P^n,
    V=mP dP+nQ dQ.                                      (19)

Let

    C_V={f in L : V(f)=0}.                              (20)

**Lemma 4.1.** `C_V` is exactly the relative algebraic closure of `C(zeta)` in L.

Proof. Since L/K is finite, every f in C_V is algebraic over K. Let its monic minimal polynomial over K be `T^r+sum a_i T^i`. The coefficient identity from 02 with eigenvalue zero gives

    V(a_i)=0.                                           (21)

The V-constants of K are C(zeta), hence every a_i lies in C(zeta). Thus f is algebraic over C(zeta).

Conversely any element of L algebraic over C(zeta) is killed by V: V is zero on C(zeta), and a derivation on a characteristic-zero field extends uniquely to a finite separable algebraic extension. QED.

Consequently

    [C_V:C(zeta)]<infinity.                             (22)

## 5. Constants reduce injectively at a terminal V-stable radial place

Let v be the supplied terminal radial valuation, with local parameter `tau=t^-1`. R10-07's triangular theorem gives

    V=-(tau/D)d/dtau + terms raising tau-order,          (23)

and V acts trivially on the residue field at order zero.

If `0!=f in C_V` had nonzero v-order q, write

    f=f0 tau^q+higher,
    f0!=0.                                               (24)

Then (23) gives leading term

    V(f)=-(q/D) f0 tau^q+higher.                        (25)

Since characteristic is zero, this can vanish only for q=0.

Therefore every nonzero global V-constant is a unit at v, and reduction defines an injective field map

    C_V -> kappa(v)=C(z)                                (26)

over the base invariant field

    C(zeta) -> C(psi).                                  (27)

Thus the global invariant field is a finite intermediate subfield

    C(psi) subset image(C_V) subset C(z).               (28)

This makes the terminal invariant-field descent problem completely concrete.

## 6. Consequence if the H9 formal negative eigenfunction globalizes

Let `Yhat` be the formal terminal solution

    V(Yhat)=-(H/D)Yhat,
    Yhat=t^-H+lower.                                    (29)

Avoid fractional powers by setting, with `r=P^a Q^b`,

    Phi0=Yhat^D r^H.                                    (30)

Formally

    V(Phi0)=0,                                          (31)

and its terminal residue is

    res_v(Phi0)=R0^H.                                  (32)

If Yhat were the expansion of a GLOBAL element of L, then Phi0 would belong to C_V, and (26) would force

    R0^H in image(C_V).                                 (33)

By (18), this would imply the quantitative lower bound

    [C_V:C(zeta)] >= ceil(N/H).                         (34)

This is not yet a contradiction. It turns polynomial/global descent of the H9 eigenfunction into an exact finite-field condition on the global V-constant field.

## 7. Exact boundary and next target

Theorem 1.1 removes one possible hiding place: the terminal residue field is exactly C(h,k)=C(R0,psi), not an unknown auxiliary extension.

The remaining obstruction is the mismatch between:

- the LOCAL horizontal constant field of the terminal V-adic completion, whose residue is all of C(z);
- the GLOBAL horizontal constant field C_V, a finite intermediate field over C(psi).

H9's formal correction globalizes precisely only if the required residue class (in particular R0^H for Phi0) lies in the reduction of C_V and the resulting lift obeys the literal source/descent marks.

A promising next theorem is therefore:

    complete U1/H10 source compatibility
        => R0^H lies in image(C_V),

while a separate source-minimality/degree argument might show

    R0^H cannot lie in any proper global intermediate field compatible with the original H6 marks.

If both are proved, either C_V=C(z) at the terminal place or the contact is impossible. The first alternative should then be tested against the global map degree/minimal-counterexample structure rather than declared contradictory without proof.