# B0 — Cusp-component normalization and compulsory nonproper ramification

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

Use the generic-centered RNS frame of packet 25 and the squarefree special
cancellation

    T=Q^r-beta^r P^s=prod_i T_i.

Let C_i be an irreducible component of T=0, let Cbar_i be its smooth
projective normalization, and let f_i be the residue-field degree of C_i over
the normalization of the target cusp. Packet 26 gives sum_i f_i=mu.

## 1. An actual normalization parameter

Put q=Q/beta. On C_i,

    q^r=P^s.

Choose integers a,b with ar+bs=1 and define in the function field of C_i

    z=P^a q^b.                                            (1)

Then, using q^r=P^s,

    z^r=P, z^s=q,

hence

    P=z^r, Q=beta z^s.                                    (2)

Although (1) may use negative exponents, z is regular on the affine
normalization: it satisfies the monic equation Z^r-P=0, so it is integral over
the component coordinate ring and belongs to its normalization.

Thus z defines a finite morphism of projective curves

    z:Cbar_i -> P1

of degree f_i.

## 2. No affine ramification

At an affine point with z!=0 the target cusp is smooth. The original plane map
(P,Q) is etale, so restriction to C_i and passage to normalizations is
unramified there.

At z=0 the chosen target point lies in the finite-etale open. There are exactly
f_i source points of C_i over it. In local etale coordinates P,Q, the component
is analytically q^r-p^s=0 and its normalization parameter is precisely z.
Hence every one of those f_i points has ramification index one.

Therefore

    z:Cbar_i -> P1

has no ramification at any affine source point. Every ramification point lies
on the boundary Cbar_i\C_i.

## 3. The Euler field on the component

The canonical field satisfies X(P)=rP. From P=z^r in the function field,

    r z^(r-1) X(z)=r z^r,

so

    X(z)=z.                                               (3)

The derivation induced by the polynomial field on the affine component extends
to the normalization in characteristic zero. In a local parameter t:

- over z=0, equation (3) gives X(t)=t+... because the ramification index is one;
- over z=infinity with z=t^(-e) unit, X(t)=-t/e+...;
- over a finite nonzero value lambda with z-lambda=t^e unit,
  X(t)=lambda/(e t^(e-1))+..., so e>1 appears as a pole of the lifted field at
  that boundary point.

This identifies finite ramification with a genuine missing-source boundary
phenomenon, not an affine critical point.

## 4. Nontrivial residue degree forces finite nonproper ramification

Suppose C_i has no boundary point mapping to a finite target value z in C.
Then the entire preimage of A1_z lies in the affine normalization C_i^nu.
The morphism

    z:C_i^nu -> A1

is finite and unramified everywhere. A connected finite etale cover of A1 over
C is trivial. Hence

    f_i=1.                                                (4)

Contrapositively,

    f_i>1
      => some boundary point maps to a finite nonzero z-value.              (5)

Its target image

    (P,Q)=(z^r,beta z^s)

is a finite point of the target cusp reached by an escaping source branch.
Therefore it belongs to the actual nonproper set A_F of the plane map.

Because the centered cusp origin was chosen outside A_F, the value in (5) is
indeed nonzero.

## 5. Ramification budget

Let n_inf,i be the number of points of Cbar_i above z=infinity and let
R_fin,i be the total ramification contribution over finite nonzero z-values.
Riemann-Hurwitz gives

    2g_i-2=-2f_i+R_fin,i+(f_i-n_inf,i),

hence

    R_fin,i=2g_i-2+f_i+n_inf,i.                           (6)

Since g_i>=0 and n_inf,i>=1,

    R_fin,i >= f_i-1.                                    (7)

Thus every nontrivial component requires at least f_i-1 units of finite
boundary ramification over the actual intersection of A_F with the target
cusp.

Summing over components,

    R_fin,total >= mu - number_of_components(T=0).        (8)

This is a same-source quantitative bridge from the cusp factorization to the
nonproper boundary.

## 6. Degree-one components

If f_i=1, the compactified z-map is an isomorphism P1->P1. Every finite
boundary point then simply removes one finite z-value from the affine
normalization; it is unramified. If no finite value is removed, the affine
normalization is A1 and x,y restrict to polynomials in z.

No contradiction is claimed for this degree-one branch. In particular the
zero fibre may split into mu degree-one components.

## 7. Exact next consumer

Chau's reviewed theorem parameterizes each component of A_F with coordinate
degrees (m r,m s). The target cusp in this packet has the SAME r:s degree
ratio. A closing theorem can therefore compare

    finite intersection/ramification of A_F with
       Q^r-beta^r P^s=0

against the lower bound (8). Because the leading weighted terms are tangent at
the common point at infinity, raw projective Bezout is too weak; the actual
finite intersection multiplicity after subtracting infinity contact is needed.

This is a precise target: if that finite intersection budget is smaller than
mu-number_of_components, some f_i>1 is impossible. The all-f_i=1 branch then
requires a separate split-fibre argument.

## 8. Review obligations

1. Check the Bezout-exponent construction (1)--(2) and regularity of z in the
   affine normalization.
2. Verify affine unramifiedness at z!=0 and at the cusp z=0 using the actual
   etale source map.
3. Audit the finite-cover claim in section 4: no finite boundary values must
   imply a finite etale cover of the whole A1.
4. Verify Riemann-Hurwitz (6)--(8), including infinity ramification
   sum(e-1)=f_i-n_inf,i.
5. Keep finite unramified missing values separate from ramification.
6. Do not infer f_i>1 merely from mu>1; all degree-one components remain a
   real branch.

No CAS/gate/Lean or independent review is claimed.