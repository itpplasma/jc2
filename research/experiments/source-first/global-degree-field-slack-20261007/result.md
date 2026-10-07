# Global degree-field slack from actual missing-prime mate gaps

2026-10-07. AUTHOR PROOF; independent reconstruction NOT RUN.
Read base: 72c5145e510a9fb9c2de8004ee07c15cacc15c91, itpplasma/jc2.
JC2 remains open. This packet combines only same-source identities for one
hypothetical noninvertible polynomial Keller map and strictly shrinks its
possible degree/field-degree/boundary profiles.

## 1. One common carrier

Let

    F=(P,Q): A2 -> A2,  J(P,Q)=kappa in C*,
    d=max(deg P,deg Q),  mu=[C(x,y):C(P,Q)]>1.

Use one common generic determinant-one linear source frame. Let E_i be all
actual affine missing primes of the full finite normalization, with

    q_i=-v_(E_i)(x)>0,
    e_i=normal ramification index,
    f_i=residue degree,
    Gamma_i=target image curve,
    g_i=deg Gamma_i.

Choose the generic source frame so no leading cancellation occurs at any of the
finitely many E_i. Then q_i is the maximal pole order M_i of a generic source
linear coordinate at E_i.

Let W_j be all primes over the target line at infinity, with ramification E_j,
residue degree F_j and source-coordinate pole m_j. Put

    eta=sum_j F_j (m_j-E_j).                              (1)

The reviewed actual-source infinity identities give

    d = sum_i q_i f_i g_i + sum_j F_j m_j,
    mu = sum_j E_j F_j,
    m_j >= E_j+1.                                        (2)

Hence eta>=sum_j F_j>=1 and, with

    S=sum_i q_i f_i g_i,

we have

    S=d-mu-eta.                                          (3)

No affine missing prime, target-infinity prime, residue degree or boundary image
is discarded.

## 2. Local strict mate gap in the common degree frame

Fix E_i. A constant linear source change adapted only to this prime preserves
ordinary total degrees and q_i, and gives coordinates X,Y with

    v(X)=-q_i, v(Y)=-n_i, n_i<q_i,
    delta_i=q_i-n_i>0.                                   (4)

Choose a constant target linear combination G_i of P,Q which has degree d and
nonconstant residue at E_i. Such a choice exists: nonconstant residue fails for
at most one target direction, and cancellation of the degree-d top fails for at
most one direction. A complementary linear combination is a polynomial Keller
mate.

Let r_i>=2 be the exact Y-multiplicity in the highest homogeneous form of G_i.
The proper-power conclusion follows from the polynomial mate by the usual
minimal-mate subtraction argument. The actual missing-prime Hamiltonian
calculation gives

    e_i <= q_i(d-2)-c_i,
    c_i=min{q_i,(r_i-1)delta_i}.                         (5)

For completeness, the key valuation step is
v((G_i)_Y)=-q_i-e_i. The degree-d derivative terms have pole at most
q_i(d-1)-(r_i-1)delta_i; lower homogeneous parts have derivative degree at most
d-2 and pole at most q_i(d-2). Comparing the exact pole with these two bounds
gives (5).

The preceding minimal-source packet adds the regularity inequality

    r_i delta_i >= q_i.                                  (6)

It does not require nonlinear source minimization for (6). Therefore

    c_i >= ceil(q_i/2).                                  (7)

Indeed for r_i=2, delta_i>=q_i/2. For r_i>=3,
(r_i-1)delta_i >= ((r_i-1)/r_i)q_i >= 2q_i/3.
The cap by q_i cannot decrease below ceil(q_i/2).

Define the positive correction

    C=sum_i c_i f_i g_i.                                 (8)

Then C>=sum_i ceil(q_i/2)f_i g_i>=1.

## 3. Euler characteristic forces the opposite weighted inequality

Let l be a generic target affine line. Its source preimage

    C_l={aP+bQ=c}

is a smooth connected affine curve. Smoothness is immediate from the Keller
Jacobian. Connectedness for generic l follows because g=aP+bQ is not composite:
if g=h(r) with deg h>1, then h' has a zero alpha and the nonconstant polynomial
r assumes alpha somewhere on A2, producing a critical point of g, impossible.

Compactify the same curve in the finite normalization. Riemann-Hurwitz and the
actual missing punctures give the exact identity

    chi(C_l)=mu-sum_i e_i f_i g_i.                       (9)

This is the same-source Euler identity already derived in the repository; here
is the terminal implication needed below. A connected smooth noncompact complex
curve has chi<=1. If chi=1, its smooth completion has genus zero and exactly one
puncture, hence C_l is A1. Its embedding in A2 is rectifiable by
Abhyankar-Moh-Suzuki. After a polynomial source automorphism the fibre is X=0;
because g-c has exactly that reduced zero fibre and grad g never vanishes,
g-c is a nonzero constant times X. Thus g is a polynomial coordinate.
A polynomial Keller mate then has derivative with respect to the complementary
coordinate equal to a nonzero constant, so F is an automorphism.

Therefore a hypothetical nonautomorphism has chi(C_l)<=0, i.e.

    mu <= A:=sum_i e_i f_i g_i.                          (10)

This is the point where nonproperness is consumed; automorphisms have no E_i.

## 4. Global slack theorem

Multiply (5) by f_i g_i and sum:

    A <= (d-2)S-C.                                       (11)

Use (3) and (10):

    mu <= (d-2)(d-mu-eta)-C.

Rearranging gives the exact integer slack inequality

    (d-1)(d-2-mu) >= (d-2)(eta-1)+C.                    (12)

The right side is positive because eta>=1 and C>=1. Hence

    mu <= d-3.                                           (13)

More precisely,

    mu <= d-2-ceil(((d-2)(eta-1)+C)/(d-1)).             (14)

Thus every additional target-infinity excess or local mate correction enlarges
the mandatory gap between polynomial degree and field degree.

This is a genuine new restriction on every hypothetical noninvertible Keller
source at this author-proof scope. It is not an inverse criterion: no new
premise is assumed beyond the actual source, its full normalization and the
previously proved local mate structure.

## 5. Some immediate profile exclusions

The equality mu=d-3 can survive (12) only if

    (d-2)(eta-1)+C <= d-1.                               (15)

Hence any profile with the left side >d-1 automatically satisfies mu<=d-4.
For example eta>=2 and C>=2 already give
(d-2)+2=d>d-1, so such a profile loses another field-degree unit.

Since C>=sum ceil(q_i/2)f_i g_i, large source pole orders, residue degrees or
boundary-image degrees directly force a larger degree-field gap. This is a
profile elimination statement, not a claim that every numerical profile is
geometrically realizable.

## 6. Controls and non-closure

Triangular and multi-shear polynomial automorphisms have no missing primes, so
(10) is outside their scope. Non-Keller finite-normalization controls can test
the degree and Euler bookkeeping but not the local strict mate bound (5), whose
proper-power input uses an actual global polynomial Keller mate.

The theorem does not finish JC2. Polynomial degree d can be arbitrarily larger
than field degree mu, so mu<=d-3 is compatible with an unrestricted hypothetical
counterexample. A closing continuation must force the right side of (12) so
large that no positive integer d-2-mu remains, or add another independent
same-source restriction on the profiles satisfying (12). A consumer such as
properness or formal-inverse termination is not that restriction.
