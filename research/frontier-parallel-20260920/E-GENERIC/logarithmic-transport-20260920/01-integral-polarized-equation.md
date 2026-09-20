# E continuation: the bounded polarized equation on the actual normalization

20 September 2026. **AUTHOR-PROOF; independent Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: NOVELTY-UNRESOLVED.
Continuation base: `d931db59d0e6f8209f43dffd4a28344cbc346efd`.
This is a self-contained consolidation of the preceding session's locally
saved polarized-joint packet. That packet was not pushed. No CAS, gate,
independent review, or Lean execution is claimed here. Shared dashboards
are not edited.

## 1. Exact contract

Let k=C(t), delta=d/dt, and let C/k be a smooth projective geometrically
integral curve of genus g>=2, with nonconstant q in k(C). Put

    E=(q)_infinity, T=E_red, Z0=(div(dq))_finite.

Here Z0 includes ALL finite zeros of dq, whether omitted or retained in
an auxiliary affine source. After a finite separable splitting extension,
write q=alpha_b+unit*z_b^e_b at finite ramification points, and
q=v_p*z_p^(-m_p)+... at EVERY pole p. Thus

    Z0=sum_b (e_b-1)b, div(dq)=Z0-E-T.

All coefficient extensions retain the unique extension of delta. Before
splitting, all dimensions/degrees use residue degrees. Define

    N=integral closure of k[q] in k(C),
    Jram=Fitt_0^N(Omega^1_(N/k[q])).

The support of Spec N is the WHOLE finite-q part of C. It is not a
nonmaximal monogenic order and is not the original punctured curve.
Let c(t,X) in k[X] take value delta(alpha) at every finite branch value.
Such a c exists: for their monic squarefree polynomial Delta, use

    c=-Delta_t*(Delta_X)^(-1) mod Delta.

One may instead use the polynomial of all finite omitted values when it
contains the branch values. Every source point and its ramification stays
in N,Jram; duplicate values do not collapse point factors.

**Theorem P.** The following are equivalent:

(i) There exist a derivation V extending delta, regular on ALL C, and a
regular V-connection on the line bundle O_C(E).

(ii) There exist functions

    r in L(E), a in L(T), r-q*a-c(t,q) in Jram.             (P)

Every solution constructs

    h=r-q*a, V=D0+h*Dq, nabla(1)=a,

where D0(q)=0, D0|k=delta, and Dq(q)=1, Dq|k=0. Conversely these formulas
recover r=nabla(q), a=nabla(1). A V-connection here is a first-order operator
satisfying nabla(f*s)=V(f)*s+f*nabla(s), not a full absolute connection on
a positive-degree line bundle.

This is a criterion, not a proof that a Keller source satisfies (P).
The source application below uses the scoped-reviewed polarization consumer
in `../05-polarization-and-ramification-obstruction.md`, with its review
`../06-luna-review-polarization.md`.

## 2. Full local proof

Every lift of delta is D0+h*Dq. At a finite point choose a local parameter z
and let delta_z differentiate coefficients while fixing z. Then

    V(z)=(h-delta_z q)/q_z.                              (2.1)

At ramification index e, q_z has order e-1 and delta_z q=delta(alpha)
mod z^e. Thus regularity of V is exactly

    h=delta(alpha) mod z^(e-1).

At unramified finite points it is exactly regularity of h. A zero-length
e=1 factor imposes no jet equation but does not delete the source point.
No tangency at finite ramification is assumed in this theorem: requiring
z^e rather than z^(e-1) would silently strengthen the target.

At a pole of order m, ord(q_z)=-m-1 and ord(delta_z q)>=-m. Equation (2.1)
shows that V is regular iff ord(h)>=-m-1. Hence its entire unpointed
regularity condition has h in L(E+T) and the above finite jets.

Regard 1 as the canonical rational section of O(E). Locally at a pole,
z^(-m) is a regular frame, and

    nabla(z^(-m))=(a-m*V(z)/z)*z^(-m).                    (2.2)

At finite points 1 is a regular frame, so a is regular. Since V is regular,
(2.2) requires a to have at worst a simple pole at each pole of q. If
q=v*z^(-m)+..., the coefficient of z^(-1) in (2.2) vanishes precisely when

    [z^(-1)]a + v^(-1)[z^(-m-1)]h = 0.                 (2.3)

Indeed [z^0]V(z)=-[z^(-m-1)]h/(m*v); all other terms are regular.
This checks the sign, including m=1 and moving simple poles.

Set r=h+q*a. Both h and q*a have pole order at most m+1, and (2.3)
exactly cancels their leading possible pole. Therefore all pole equations
are equivalent to r in L(E), a in L(T), h=r-q*a. There are no other
finite regularity equations because r,a belong to N.

At a finite ramification point the completed relative differential module
is K[[z]]/(q_z) times dz. Its zeroth Fitting ideal is (z^(e-1)); at an
unramified point the ideal is the unit ideal. Fitting ideals commute with
base change, and the residue extensions are separable. Consequently Jram
is exactly the ideal of Z0 on Spec N, and

    N/Jram = H^0(Z0,O_Z0),
    dim_k(N/Jram)=sum_b(e_b-1)[kappa(b):k].               (2.4)

Composition with q-alpha=O(z^e) gives
c(t,q)=delta(alpha) mod z^e. Thus (P) is exactly all the finite conditions
already proved. This proves both implications and the construction.

Uniformizer changes do not affect (2.2): replacing z by z*u changes
m*V(z)/z by the regular term m*V(u)/u. The construction is intrinsic.
After a finite normal splitting field extension, the system and datum are
Galois invariant. It is a finite affine-linear system over k, so
solvability over the extension implies solvability over k. Equivalently
average conjugate solutions and divide by the field degree. This averages
solutions to the SAME descended global system, not unrelated local lifts.

## 3. Completeness, uniqueness and the scalar gauge

All of L(E) and L(T) are used. No claim says that L(E) has basis 1,q.
For two solutions their difference induces a regular vertical vector field
on C. It vanishes because deg(T_C)=2-2g<0. Thus the difference satisfies
r=q*a. At a pole of order m, r has order at least -m, so a is regular
there. It is regular at finite points too; projectivity gives a in k.
The homogeneous solution space is therefore exactly

    (r,a)=(lambda*q,lambda), lambda in k.                (3.1)

The field V is unique if it exists; the line-bundle connection has this
scalar gauge. This does not give existence. The ambient cokernel in (P)
has dimension deg Z0-l(E)-l(T)+1. A dimension does not decide its
distinguished class.

## 4. Actual-source provenance is stronger than affine regularity

For the Keller application fix the legal target change and its inverse
BEFORE constructing C. Let

    R=C[P,Q], B=C[x,y], A=the integral closure of R in L=C(x,y),
    k=C(P), q=Q.

The original source is Spec B, with its actual open immersion in Spec A.
The identity J(P,Q)=1 gives the polynomial frame D0,Dq and
Omega^1_(B tensor_C[P] k/k)=(B tensor_C[P] k)*dq. Thus no finite
ramification point of C lies in the retained affine source.

Integral closure commutes with localization, so N=A tensor_C[P] k.
In fact if x is integral after localization and s clears all coefficients
of its monic relation, then sx satisfies a monic relation before
localization (coefficient i is multiplied by s^i). This proves the
nontrivial inclusion in that equality.

Every r,a in (P) is regular on the ENTIRE finite curve Spec N. Thus one
nonzero s(P) gives

    R0=s(P)*r in A, A0=s(P)*a in A.                     (4.1)

Because B is normal in L and contains R, A is a subring of B. Hence R0,A0
are original polynomials AND target-integral functions. They satisfy the
localized ideal equation

    R0-Q*A0-s(P)*c(P,Q) in Jram,

with bounds v_p(R0)>=-m_p, v_p(A0)>=-1 at every q-pole. Base multipliers
have zero curve valuation. Recover V(P)=1 by DIVIDING its coefficient
back by s(P); multiplying V itself by s(P) would change the problem.
All zeros of s and discriminant denominators remain exceptional values;
no special-value extension follows from this generic construction.

If g>=2, the reviewed polarization consumer rules out such a solution on
the reduced Keller source. Its degree-zero divisor is
(2g-2)E-deg(q)*div(dq), NOT the positive-degree class [O(E)] itself.
The first missing implication is still an independent source reason why
the bounded representative in (P) must exist.

## 5. Exact controls

For odd n>=5, take y^2=q^n+q+t, deleting y=0 for the localized etale
source. E=2*infinity and T=infinity. A function with poles only at infinity
is uniquely A(q)+y*B(q). Its two terms have even/odd leading pole orders;
the bound two therefore proves L(E)=span(1,q), L(T)=k.
The condition (P) then demands an affine h=b0+b1*q with the correct
branch velocities. This is impossible: the polynomial identity

    1+(b1*X+b0)*(n*X^(n-1)+1)=n*b1*(X^n+X+t)

forces b0=0, b1=n*b1 and then 1=0. This is failure of the COMPLETE
bounded system, not failure of a guessed subspace. Without the pole bounds,
r=c(t,q), a=0 is always a solution. Finite-normalizer preservation alone
therefore cannot prove (P).

For y^2=q^n+t, the same complete bases give r=q/(n*t), a=0 and
V=(q/n*partial_q+y/2*partial_y)/t. The genuine pole at t=0 is retained.
Its localized unit y invalidates the original-plane constant-unit
hypothesis of the polarization consumer. Neither family is Keller on A2.

For a genuinely weaker successful target, use the constant genus-two curve
y^2=x^5+1 over k, with q=x^2+t*x. Then E=4*infinity, T=infinity,
L(E)=span(1,x,x^2) and L(T)=k, by the same parity proof. The coefficientwise
lift fixing x,y gives h=x, and (P) is solved by r=x,a=0. For distinct roots
lambda_i of x^5+1, four branch values lambda_i^2+t*lambda_i have cross-ratio

    constant * (t+lambda_1+lambda_2)(t+lambda_3+lambda_4)
             / ((t+lambda_1+lambda_3)(t+lambda_2+lambda_4)).

The numerator and denominator root multisets cannot coincide when the four
lambda_i are distinct, so this cross-ratio varies. All finite ramification
points, including x=-t/2, are included in Jram. Thus (P) genuinely allows
moving ramification and nonconstant branch cross-ratios. This constant-curve
control does not have the required rational original-plane total field.

## 6. Integration boundary and review tests

This file persists the saved bounded-equation result in a standalone form;
it does not claim the earlier attachment was pushed verbatim. The longer
Atiyah-dual and polynomial-plane-control attachments retain AUTHOR-PROOF
status and are not necessary dependencies of Theorem P above.

Finite Luna obligations: rebuild (2.1)--(2.3), both directions of the global
substitution r=h+q*a, the complete Fitting ideal at e=1 and e>1, residue
extensions and descent, the scalar kernel, localization in (4.1), and the
three controls. A numerical matrix or a guessed RR basis is not sufficient.
No new universal vanishing or new independent review is claimed.
