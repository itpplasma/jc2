# Generic target translation closes the invariant field; terminal passport forbids a global negative Euler eigenfunction

2026-09-16. Evidence: AUTHOR PROOF relative to the independently written R10-05 theorem that `C(P)` is relatively algebraically closed, plus one explicitly quoted published theorem of Petravchuk--Iena. Independent review pending.
Decision: FOLLOW THROUGH. This proves a strong local-to-global obstruction but not yet that H10 compatibility forces globalization.

## 1. Published closed-rational-function input

A. P. Petravchuk and O. G. Iena, *On closed rational functions in several variables*, Algebra and Discrete Mathematics 2 (2007), 115--124, arXiv:math/0701588v2.

The exact facts consumed are:

1. a rational function `f/g` is **closed** when `C(f/g)` is algebraically closed in `C(x,y)`;
2. Remark 5: a nonconstant polynomial p is closed iff `p-lambda` is irreducible for all but finitely many constants lambda;
3. Example 1 after Theorem 3: if p,q are irreducible algebraically independent polynomials and the positive integers ell,m are coprime, then `p^ell/q^m` is a closed rational function.

No converse beyond the stated facts is used.

R10-05 `06b-generic-fibre-constant-field.md` supplies an author proof that for every polynomial Keller pair

    C(P) is relatively algebraically closed in C(x,y),                 (1)

and symmetrically the same is true for C(Q). The proof there reconstructs the finite relative closure and kills it using the Keller identity; it does not assume JC2. This note does not promote its review status.

## 2. Generic target translations make both components irreducible

By (1), P and Q are closed polynomials. Petravchuk--Iena Remark 5 therefore gives finite exceptional sets `E_P,E_Q subset C` such that for

    alpha notin E_P,
    beta notin E_Q,                                      (2)

the polynomials

    P0=P-alpha,
    Q0=Q-beta                                             (3)

are irreducible.

Target translation preserves

    J(P0,Q0)=kappa.                                      (4)

It also preserves every positive terminal maximum-radial face because subtracting a constant changes only the radial row t^0, while a terminal contact has top rows in strictly positive degrees `mD,nD`.

Hence if the original pair has a supplied terminal contact

    F=h t^(mD)+lower,
    G=k t^(nD)+lower,                                    (5)

the translated pair has the SAME h,k,D,H,R contact data. Its lower/global marks are of course the translated pair's marks; no claim that a fixed coefficient-zero mark is unchanged is needed.

## 3. The weighted target invariant is closed

Fix one generic translation (2)-(3). Put

    zeta=Q0^m/P0^n.                                     (6)

Because P0,Q0 are irreducible, algebraically independent and `gcd(m,n)=1`, Petravchuk--Iena Example 1 implies

    C(zeta) is algebraically closed in L=C(x,y).         (7)

Define the translated lifted Euler derivation

    V0=m P0 dP+n Q0 dQ.                                  (8)

Exactly as in R11 note 07, the V0-constant field is the relative algebraic closure of C(zeta) in L. By (7), therefore

    L^(V0)=C(zeta).                                      (9)

This removes the global invariant-field ambiguity after a generic target translation.

## 4. The terminal face is unchanged and still has a non-Galois Belyi passport

Choose Bezout integers a,b with

    a m+b n=1                                            (10)

and put

    r=P0^a Q0^b.                                         (11)

At the terminal face

    r=R0(z)t^D+lower,
    R0=h^a k^b,                                          (12)

while zeta has residue

    psi=k^m/h^n                                         (13)

up to the nonzero normalization scalar used in the R9-02 passport.

R11 note 07 proves

    C(R0,psi)=C(z).                                      (14)

R9-02 `004-terminal-contact-passport.md` proves that after normalizing the value 1, the map

    psi:P^1_z -> P^1                                    (15)

has degree

    N=m n E                                             (16)

with fibre passport

    0:        m^(nE),
    infinity: n^(mE),
    1:        rho, 1^I,                                 (17)

where

    rho=(m+n)E-1>1,
    I=(mn-m-n)E+1>0.                                    (18)

Thus the cover `C(z)/C(psi)` is NOT Galois: in a finite Galois cover over an algebraically closed field, all points above one branch value have conjugate inertia and hence the same ramification index, whereas the fibre over 1 in (17) contains one point of index rho>1 and I unramified points.

## 5. No positive power of R0 belongs to C(psi)

**Theorem 5.1.** For every integer q>0,

    R0^q notin C(psi).                                  (19)

Proof. Suppose `R0^q=f(psi)` were in the base field. By (14),

    C(z)=C(psi)(R0).                                    (20)

The minimal polynomial of R0 over C(psi) divides

    T^q-f(psi).                                         (21)

Since C contains all q-th roots of unity, every root of (21) is a scalar multiple of R0 and lies in C(z). Therefore every C(psi)-embedding of C(z) into a normal closure has image C(z); the extension is normal. Characteristic zero makes it separable, so it is Galois (indeed a subgroup of a Kummer cyclic extension).

This contradicts the mixed ramification indices above 1 in (17). QED.

The proof uses the exact passport, not a generic statement that a Belyi cover is non-Galois.

## 6. Consequence: the terminal formal negative Euler eigenfunction can never globalize rationally

Reduce the positive rational number `H/D` to lowest terms:

    g=gcd(H,D),
    H0=H/g,
    D0=D/g.                                             (22)

Suppose there existed a NONZERO global rational function `Y in L` satisfying

    V0(Y)=-(H/D)Y                                       (23)

whose terminal expansion begins with

    Y=t^-H+strictly lower radial rows.                   (24)

Then

    Phi=Y^D0 * r^H0                                     (25)

has

    V0(Phi)=0.                                           (26)

By (9),

    Phi in C(zeta).                                      (27)

Its terminal radial order is zero and its residue is

    res(Phi)=R0^H0.                                     (28)

Reducing a rational function of zeta at the terminal divisor gives a rational function of its residue psi, so (27)-(28) imply

    R0^H0 in C(psi),                                    (29)

contradicting Theorem 5.1.

**Theorem 6.1 (no global terminal Euler eigenfunction).** After a generic constant target translation, no nonzero global rational function of terminal leading term `t^-H` can solve the negative Euler equation (23) at a terminal positive contact.

Since a polynomial is rational, polynomial termination of R10-07's formal homological correction is impossible under the contact hypothesis; any proof that the correction must terminate would therefore itself exclude the contact.

## 7. Why this does not yet close H9

R10-07 constructs a formal solution of (23) in the terminal completion. Theorem 6.1 proves that this formal solution cannot be the Laurent expansion of a global rational source function.

There is no contradiction in having a local formal horizontal/eigen solution which does not globalize. Therefore the missing implication is now extremely precise:

    complete globally marked Keller/U1/H10 compatibility
       => the terminal formal Euler eigenfunction globalizes rationally

or an equivalent descent statement.

If this implication is proved, Theorem 6.1 kills every terminal contact and closes universal H9 (and likely H10 simultaneously).

Theorem 6.1 also shows that the unresolved obstruction is not merely integrality: even global RATIONAL descent is impossible.

## 8. Connection to H10

R10-09 reduces the entire collapsed residual source to one final angular rational-primitive condition after `I_2`. R11 notes 03 and 06 reduce the terminal H9 homological solution to one angular invariant/logarithmic class after the radial V0 direction is solved.

The two reductions now have identical logical form:

    local radial equations solve;
    leading face is compatible;
    one global angular descent condition remains.

The next target is to prove that H10's final `I_1` compatibility is exactly the rational-globalization condition ruled out by Theorem 6.1.

If that identification succeeds, H9 and H10 fall together.