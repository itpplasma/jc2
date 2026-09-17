# R12-05 hostile referee report: Sol no-global-eigenfunction theorem

Date: 2026-09-16.
Reviewed main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Worker: `worker/r12-05-review-sol-no-global-eigenfunction-20260916`.

## Verdict and exact scope

**PASS.** R11 Sol note 08 Theorem 6.1 is correct for the original-source
rational eigenfunction of the **generically translated** lifted Euler
derivation, under its supplied terminal positive-contact data and the
stated published closedness inputs. The already-issued note 07a correction
must accompany it. No additional unproved mathematical premise is needed
for this obstruction: the component-field input of R10-05 is independently
reproved in section 2 of `01-clean-theorem.md`.

The result is not being relabelled REPAIRED merely because a shorter proof
is available. The original conditional Kummer/Galois argument passes; the
new same-fibre proof removes those dependencies altogether. The old,
uncorrected assertion in note 07 identifying the source residue field with
the full angular cover is false, but note 07a had already withdrawn it
before this review. Note 08 survives that correction.

**Not reviewed:** construction, algebraization or globalization of any
formal terminal eigenfunction; the routing theorem that supplies the
terminal contact; unrelated structural claims in the Sol packet. Reading
the entire packet is not certification of every theorem in it. In
particular, no H9/H10/all-strata or unrestricted JC2 closure is claimed.
Controller registration/freeze is separate from this mathematical verdict.

## 1. Sources and frozen provenance

All references to repository files below are to the pinned main above.
The complete Sol packet was read: notes 00--11, the additional correction
07a, and `check_global_euler_torus.py`. Load-bearing source blobs are:

| File | Git blob SHA |
|---|---|
| Sol 08 generic translation and no global eigenfunction | `5c5fb5a497679b1aefbd794b2a90ae8997f5e9b1` |
| Sol 07 angular field rigidity | `ddb43e8463971a584cead0b03c0080937b14bebf` |
| Sol 07a deck-cover correction | `c4c82bec619f29ab8dad99ce43edc615d43dde13` |
| Sol 11 residue-times-radial degree bound | `6ac39413f20b92dd6d2d5db2766cd4be7e3a2f1e` |
| R10-05 06b generic-fibre constant field | `85669acd73e216da0de83104779f15fe54bf0f51` |
| R9-02 004 terminal contact passport | `5a29a256b7a7c9c4d1298df163b8b231136294b8` |

The external primary source was checked in its rendered form, not only
search snippets or PDF text extraction: Petravchuk--Iena,
arXiv:math/0701588v2, especially printed pages 4, 7, 8 and 9. Exact quoted
inputs and ordinary curve references appear in `01-clean-theorem.md`.

## 2. Generic translation and irreducibility: PASS

The Keller identity does not, by itself, justify saying every P-fibre is
irreducible. The required statement is only generic irreducibility.
R10-05's relative-closure proof is sound: bounded finite subextension
degrees, finite integral normalization inside C[x,y], domination by an
affine line, projective completion, and the final factor
`F'(u) J(u,Q)=kappa` all have their hypotheses. The trace-dual finiteness
step does not presuppose the desired closedness. A nonconstant affine-line
restriction really is injective on the normal affine curve ring by its
dimension-one argument.

PI Remark 5 then excludes finitely many alpha for P-alpha and finitely
many beta for Q-beta. The choices are independent. Algebraic independence
is preserved, so the two irreducible translates cannot be associates.
Their positive terminal rows have exponents mD,nD>0, and subtracting
constants cannot change h,k,D or the angular passport.

The lower coefficients and source marks do change. The lifted derivation
changes from V to V0. There is no license to transfer an eigenfunction of
V to V0 merely by translating targets. The verified theorem is for V0,
not simultaneously for all derivations arising from all translations.
This is an exact consumption restriction, not an audit of the separate
globalization bridge.

## 3. Every Petravchuk--Iena use and the invariant field: PASS

There are two uses: generic irreducibility of translates, and closedness
of a primitive ratio of powers of irreducible independent polynomials.
The latter is the Example after Theorem 3, not an application of Theorem 1
to the reducible numerator Q0^m and denominator P0^n. Its substitution is
`p=Q0, q=P0, ell=m, exponent=n`.

The printed number-of-variables hypothesis is `n >= 2`. The integer in
Theorem 3 is `k >= 2`. Text extraction can incorrectly display both as
`> 2`; treating that artefact as a restriction to higher dimensions would
be a false referee objection. The Example's proof explicitly forces the
putative composite degree to divide both coprime exponents. Sol's label
"Example 1" is bibliographically imprecise for the unnumbered arXiv
Example, but identifies the correct result and changes no mathematics.

The conclusion is relative algebraic closedness of C(zeta) **in L**, not
only in K=C(P0,Q0), and not in the enlarged chart field. The exact equality
`L^(V0)=C(zeta)` is proved by differentiating a monic minimal polynomial
over K. Its coefficients are killed by r partial_r and hence lie in
C(zeta); the quoted relative closedness then eliminates the extra algebraic
constant field. This argument neither assumes JC2 nor integrates V0 to a
complete group action on the source.

## 4. Angular field generation: PASS

Let F=C(h,k). The constant Wronskian gives

    C0 dz = n k dh - m h dk.

The right side descends from Omega_(F/C). In a finite normal closure M of
C(z)/F, every F-embedding sigma therefore satisfies d(sigma(z)-z)=0.
For a one-variable algebraic function field in characteristic zero, the
kernel of the universal differential over C is its algebraic constant
field, which here is C. Thus sigma(z)=z+c. Since sigma fixes h,
`h(z+c)=h(z)`. For c!=0 its difference has nonzero leading coefficient
`deg(h)*lc(h)*c`, so c=0. Separability then implies [C(z):F]=1.

With am+bn=1 the multiplicative character matrix has determinant one:

    R0=h^a k^b,  psi=k^m/h^n,
    h=R0^m psi^(-b),  k=R0^n psi^a.

Hence C(R0,psi)=C(z). Negative a or b causes no problem in function
fields. These inverse identities use the UNNORMALIZED psi. With
pi=psi/Lambda they become h=R0^m (Lambda*pi)^(-b) and
k=R0^n (Lambda*pi)^a. The checker includes a nonunit Lambda fixture so
silently dropping this scalar is detected.

## 5. Degree, ramification, passport and collisions: PASS

The complete independent derivation is in Lemma 3.1 of the clean proof.
It yields

    N=mnE,
    rho=(m+n)E-1,
    I=(mn-m-n)E+1,
    N=rho+I,

and the normalized passport `(m^(nE), n^(mE), (rho,1^I))`.
The finite zero/pole multiplicities are ramification indices of psi, not
residue degrees and not the number of original Keller sheets.
The special source point z=infinity lies over the FINITE target value
Lambda, or over 1 after normalization; it is not a pole of psi.

The Wronskian excludes every common h/k root and every repeated h or k
root. Every finite defect root is disjoint from hk and has nonzero
derivative, so B is squarefree. The three target values are distinct
because Lambda is nonzero and finite. Finally I>0 and rho>1 uniformly for
all coprime 1<m<n and E>=1. No exceptional root collision remains while
these hypotheses hold. A specialization at C0=0, a degree drop, or leaving
the coprime m>1 domain is outside this theorem, not a missing stratum
within it. No generic-root localization is used.

The Riemann--Hurwitz sum counts e-1 and equals 2N-2. It neither proves a
Galois extension nor equates the angular cover degree with a global map
degree. The checker derives the same data independently from exact
factor multiplicities and rational-function degrees on eight fixtures.

## 6. Radial factor, Kummer step and Galois conclusion: PASS

The inference is CONDITIONAL on `R0^q=f(psi)` for an integer q>0. The
mere existence of a radial leading factor does not imply it.
Let F=C(psi). By section 4, F(R0)=C(z). If the power relation held, then
C(z) would contain every root of T^q-f: all of them are scalar q-th roots
of unity times R0. Conversely the field generated by these roots contains
R0, hence is C(z). Therefore C(z)/F is a splitting field of a separable
polynomial and is Galois. Its automorphism group injects into mu_q; the
degree divides q, but is not asserted to equal q. No irreducibility of
T^q-f is required.

In a finite Galois extension of smooth curve function fields, the Galois
group acts transitively on the points over a fixed base point and
conjugates their inertia groups. Their ramification indices are therefore
equal. The Lambda fibre has index rho>1 at infinity and index 1 at each
of I>0 finite points. This is a contradiction.

The only Galois extension asserted in this contradiction is
`C(z)/C(psi)`. It is NOT `L/C(P,Q)`, and it is NOT the H-fold chart
extension. Keeping these three extensions separate makes the original
argument correct. Lemma 3.2 of the clean proof gives the simpler
independent replacement without any Galois argument.

## 7. Residue conventions and the H-fold cover: PASS with existing 07a

Take the actual rational chart

    x=A(t)+z t^R,  y=t^(-H),
    Ltilde=C(z,t),  L=C(x,y),  K=C(P,Q).

Here A(t) is rational (in the supplied charts, Laurent polynomial),
H>0 and R is integral. Then Ltilde=L(t): z can be recovered from x,t.
The equation t^H=y^(-1) has degree H over L. For example U=1/t satisfies
the Eisenstein polynomial U^H-y over the y-adic DVR of C(x,y).
Thus [Ltilde:L]=H. With delta_geo=[L:K], the full degree is H*delta_geo.

Normalize w at t=infinity by w(t)=-1. On K=C(zeta,r),

    w(r)=-D,  w(zeta)=0,  res_w(zeta)=psi.

Every nonzero coefficient in C(zeta) has nonzero residue in C(psi),
since psi is transcendental over C. Distinct r-powers have distinct
w-values. Hence w(K*)=D Z. To avoid a convention ambiguity, the normalized
downstairs valuation is **v=w|K / D**, not the unrenormalized restriction.
Then

    e(w/v)=D,
    kappa(v)=C(psi),  kappa(w)=C(z),
    f(w/v)=N=mnE.

The fundamental inequality is

    D*mnE <= H*delta_geo.

Note 11 has the correct factors. Its notation `v=w|K` should be read as a
restriction followed by normalization when the standard integer-valued
ramification convention is used. This is a notational clarification,
not a change to its inequality.

For the intermediate source field L, its residue need not be C(z).
Even in the monomial chart A=0, the deck action is
`t -> omega t, z -> omega^(-R) z`. If g=gcd(H,R), its inertia degree is
g and its residue degree is H/g; the source residue subfield is
C(z^(H/g)). Thus H=2,R=3 gives e=1,f=2, and H=4,R=6 gives e=2,f=2.
With a nonzero center A, the whole deck group need not preserve the chosen
valuation at all. No simple invariant-residue formula is silently used
for those centers.

Theorem 4.1 needs none of these source residue identifications. It only
reduces the pullback of a global f(zeta). Numerator and denominator remain
units because their residues are nonzero rational functions of the
transcendental psi. The earlier erroneous source-residue claim in note 07
is therefore not a dependency after note 07a.

## 8. Sharp hostile controls and finite check scope

### A rational Keller pair that defeats an overbroad theorem

Set s=x^3 y^8 and

    P=x y^2(s+2),
    Q=(s^2+3s+3/2)/y.

Then J(P,Q)=-3, but Q is NOT polynomial. With m=2,n=3,

    V=8x partial_x-3y partial_y,
    Y=y,

so V(Y)=-3Y. In the chart x=z t^8,y=t^(-3),

    P=(z^4+2z)t^2,
    Q=(z^6+3z^3+3/2)t^3.

This realizes D=1,H=3,R=8,E=2, constant Wronskian C0=9, and the full
angular passport. The prescribed global rational eigenfunction exists.
This is NOT a counterexample to the reviewed theorem: it violates the
polynomial-pair hypothesis and the resulting invariant closedness.

Indeed

    zeta=A(s)=(s^2+3s+3/2)^2/[s(s+2)^3],
    degree(A)=4.

The monomials s and u=x y^3 have exponent determinant 1, so L=C(s,u).
Since r=Q/P=(s^2+3s+3/2)/[u(s+2)], also L=C(s,r), whereas
K=C(A(s),r). Hence delta_geo=4 and the global V-constant field is C(s),
not C(zeta). The cover-corrected inequality is attained:

    D*N=12=H*delta_geo.

Omitting H would give the false inequality 12<=4. This single exact
control checks both the need for the closed global invariant field and
the necessity of the auxiliary cover factor.

### Other controls

For m=1,n=2,E=1, take h=z,k=z^2+1. The Wronskian is 2, but B=1 has no
finite Lambda point. The cover is cyclic and R0^2=1/(psi-1) does descend.
This validates the importance of the m>1 / I>0 hypothesis.

For the identity pair, nonprimitive weights give the nonclosed invariant
y^2/x^4=(y/x^2)^2. A smooth-polynomial control P=x+x^2 y has reducible
zero fibre, so smoothness is not a substitute for a generic-fibre
argument. Neither control is presented as a counterexample to a valid
Keller theorem.

`check_sol_obstruction.py` passes 960 exact assertions. Its independent
oracles include Fraction/Horner interpolation for fixed Wronskians,
exact common-fibre gcds for angular generation, and modular field
reduction for the first eight radial powers in a degree-six example.
Finite power tests do NOT replace the all-q proof in Lemma 3.2.
See `03-check-results-and-promotion.md` for execution and gate scope.

## 9. Promotion recommendation

Promote only the exact no-global-eigenfunction obstruction after the
controller's evidence gate, using `01-clean-theorem.md` as the clean
statement and proof and retaining the generic-translation quantifier.
The independent original-proof review is PASS. No premise of the
formal-to-rational bridge was supplied by this worker, and its OPEN
status must remain unchanged. A fieldwise theorem over C also does not
by itself prove a scheme-theoretic all-strata module statement over
nonreduced parameter rings.
