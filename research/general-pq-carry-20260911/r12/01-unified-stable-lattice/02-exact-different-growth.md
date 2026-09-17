# Exact derivative-lattice growth equals the finite different

2026-09-16. PROVED at the stated field-valued author-proof scope;
independent review pending. This note DOES NOT replace a literal
coefficient ring by its fraction field. The integral family theorem is
note 03; this note defines a separate object on a specified field fibre.

## 1. The field object and its exact invariant

Let K be a field of characteristic zero, q transcendental over K, L a
finite separable extension of K(q), and A=K[q]. Let N be the integral
closure of A in L. It is finite and free over the PID A. Let delta be
the unique K-derivation of L extending d/dq. Define

    L_r=sum_(j=0)^r A*delta^j(N),
    g=dim_K Omega_(N/A).

Each L_r is a finite A-module. Indeed take a finite A-basis of N and use
Leibniz to express every derivative through order r in terms of the
finitely many derivatives of those basis elements. These modules lie in
L; they are not automatically algebras. The number g is finite because
Omega_(N/A) is a finite torsion A-module.

**Theorem 6 (exact all-place growth).** For every integer r>=0,

    dim_K(L_r/N)=r*g.                                    (1)

Thus the following are equivalent:

(a) dim_K(L_r/N)=o(r);
(b) g=0;
(c) N is finite etale over K[q];
(d) delta(N) subset N;
(e) L_r=N for every r;
(f) there exists a finite delta-stable A-module Lambda with N subset Lambda.

No assertion that (a) follows from the marked Keller system is part of the
theorem. In particular (1) concerns a quotient LENGTH, not the total degree
of delta^r(y) in the original polynomial ring.

## 2. Complete local proof, without omitting places

Choose a monic polynomial Delta in A outside whose zeros N/A is etale.
Etale lifting of derivations shows delta preserves N[Delta^-1], so L_r/N
is supported over the finitely many branch values. Its length may be
computed after an algebraic closure of K and completion at these values.
These are explicitly field-level, faithfully flat computations; they are
not coefficient-scheme reduction or nonreduced normalization base change.

The normal affine curve Spec N is regular, hence smooth over the perfect
field K. Its base change to an algebraic closure is therefore still normal
(possibly with several components), and is the normalization of the
corresponding separable algebra. At a geometric finite place, completed
rings have the form

    O=Kbar[[t]],    O'=Kbar[[s]],    t=q-q0=s^e,

where e>=1 is the actual ramification index. To obtain the final equality,
absorb the unit in an initial expression t=s^e*u(s) by its e-th root;
characteristic zero and the algebraically closed residue field justify this.
Consequently

    delta=(1/(e*s^(e-1)))*d/ds.

The finite O-basis 1,s,...,s^(e-1) gives the exact completed lattice

    (L_r)^ = O*1 direct-sum
             sum_(a=1)^(e-1) O*s^a*t^-r.                 (2)

For a>=1, the r-th derivative of s^a is

    (a/e)(a/e-1)...(a/e-r+1)*s^a*t^-r.

Its coefficient is nonzero in Kbar, proving that every displayed generator
occurs. Leibniz proves the reverse containment, including derivatives of
arbitrary completed coefficients. For a=0 no negative t powers are
created from O. Localization and completion of the original L_r agree
with this construction: in a finite N-basis, differentiating any localized
or completed coefficient only forms linear combinations of the same
basis derivatives of orders at most r. Thus no extra formal generators
were inserted by completion.

The quotient of (2) by O' has length r(e-1). The completed differential
module is O'/(e*s^(e-1))*ds and has length e-1. Summing over EVERY finite
geometric place proves (1), and faithful scalar extension gives the
K-dimension formula. This also proves

    g=sum_(finite v of N) (e_v-1)*[k(v):K].               (3)

No root switch, sign selection, or projection of an incidence scheme
occurs in this summation.

The equivalences (a)-(e) follow from (1), or directly from (2). If (f)
holds, a common denominator places Lambda inside d(q)^-1 N, so Lambda/N
is finite-dimensional over K. It contains every L_r/N, forcing g=0 by
(1). Conversely take Lambda=N when g=0. This proves all assertions. QED.

## 3. Why zero different would finish the FIELD-degree step

Suppose in addition that K is relatively algebraically closed in L.
Then a finite etale N/K[q] must have rank one.

Here is the characteristic-zero curve proof. After algebraic closure of
K the cover remains connected, because L/K is regular. Complete its
smooth source and the target to a finite morphism X->P1 of degree d.
It is unramified over A1. If there are h>=1 points above infinity, the
entire ramification contribution is d-h. Riemann-Hurwitz gives

    2 genus(X)-2=-2d+(d-h)=-d-h.

Hence d+h<=2 and necessarily d=h=1. Thus [L:K(q)]=1.
This is not an appeal to an unproved ramification budget on selected H9
roots: the finite-cover hypothesis and ALL finite places have been used.
The Riemann-Hurwitz formula and the tame e-1 differential length are
standard primary inputs (Stacks Project, tag 0C1B).

For a complex polynomial Keller pair, K=C(P) is relatively algebraically
closed in C(x,y): J(P,Q)=kappa gives the gradient unit ideal for P. A
self-contained reconstruction of the standard smooth-polynomial argument
is in R10-11/07-constant-field-and-complete-homogeneous-kernel.md. The
application document repeats its essential steps rather than silently
assuming connected generic fibres.

## 4. The corrected H9-place formula enters exactly here

At the SAME normalized chart place s, let

    ord_s(t)=-b, ord_s(delta_coord)=a,
    D_s=bW-aE,
    epsilon_s=ord_s(F_delta)-[a(mE-1)-bmW].

The actual source identity gives

    j_s=-ord_s(F_delta)-b(p+1)
       =-bZ/E+(m-1/E)D_s-epsilon_s.                      (4)

For a finite-value original Q-place represented by this chart, with
chart ramification index ell_chart, one has

    e_v=j_s/ell_chart.

Its contribution to (3) is therefore

    (-bZ/E+(m-1/E)D_s-epsilon_s)/ell_chart - 1,            (5)

with the original residue-degree weight and one representative per
original place. The right side is nonnegative because it is the ACTUAL
integer e_v-1, not because a guessed sign has been imposed on Z.

Equation j_s=-bZ/E is permitted exactly when

    epsilon_s=(m-1/E)D_s.

The pair of conditions D_s=epsilon_s=0 is sufficient, not necessary.
The Astra local full-source example has D_s=1, epsilon_s=0 and j_s=-3,
whereas -bZ/E=-4. It remains a pole place, but it disproves automatic
identification of leading-root defect with the exact source index.

Root-switching positive-contact routing cannot be used to erase the
summands of (3). Formula (5) follows a specified original valuation and
is not changed by choosing a more convenient root elsewhere.

## 5. Exact remaining numerical lemma, not a claimed conclusion

For an actual polynomial Keller pair on any retained nonautomorphism
corner, form precisely the field object in section 1 with

    K=C(P), q=Q, L=C(x,y), delta=J(P,-)/kappa.

The missing lemma is

    dim_K((sum_(j=0)^r K[Q]*delta^j(N))/N)=o(r).          (GROW)

By Theorem 6 this is sufficient to give degree one, and the application
map supplies the four polynomial inverse identities. It is also an exact
restatement of zero finite different on this object, so calling it
sublinear does not make it an established estimate.

The strict original-plane polynomial-degree growth proved in Astra-B/01
is not suppressed: deg(delta^r(y)) can attain its full linear upper bound
under the hypothetical prepared corner assumptions. GROW measures a
DIFFERENT quotient and requires a genuinely new reduction modulo K[Q]*N.
No such reduction bound has been proved in this run.

The integral alternative is to construct the finite stable module of
note 03 directly over the literal full incidence algebra. That approach
would retain nilpotents before any field fibre is inspected. No generic
normalization family is presumed to exist on rank-drop strata.
