# Terminal positive contact as an exact Belyi/adjoint block

2026-09-15. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
This note uses only the displayed terminal-contact equations supplied by the
radial H9 interface; it does not import the unreviewed universal exclusion.
Universal H10 is not promoted here.

Decision: INVENT NEW PATH.  Replace ad-hoc local root functionals at a
positive contact by the complete polynomial adjoint and its equivalent
Belyi passport.

## 1. Terminal contact

Work over C.  Fix coprime 1<m<n and positive D,E.  Put

    M=mE, N=nE, K=mn-m-n, I=K*E+1.

Let h,k in C[z] have exact degrees M,N and nonzero leading coefficients
h0,k0.  Suppose

    D*(n*h'*k-m*h*k')=C,       C in C^*.                 (1)

This is the terminal radial source-contact equation in R10-03/R10-08 and
R10-01.  No original source mark is discarded below; the present theorem
only analyzes the complete contact face forced by (1).

## 2. Elementary consequences

Equation (1) implies immediately:

* gcd(h,k)=1.  A common root kills both terms in (1).
* h and k are squarefree.  A repeated root of either again kills (1).

Normalize

    Lambda=k0^m/h0^n,
    B=k^m-Lambda*h^n.                                    (2)

Direct differentiation and (1) give

    n*h'*B-h*B'=(C/D)*k^(m-1),                           (3)
    m*k'*B-k*B'=Lambda*(C/D)*h^(n-1).                   (4)

The degree-mnE terms of (2) cancel.  Descending in (3), exactly as in the
one-defect calculation, gives

    deg B=I=K*E+1                                        (5)

with nonzero leading coefficient.  At a common zero of B and B', (3)
would force k=0 and then gcd(h,k)!=1.  Hence

    gcd(B,B')=1.                                         (6)

Thus B is squarefree on every complex terminal contact; no generic-root
hypothesis was used.

## 3. The complete Belyi passport

Define the rational function

    phi=Lambda*h^n/k^m : P1_z -> P1.                    (7)

Its degree is mnE.  By squarefreeness and coprimality:

* over 0 there are mE points, each of ramification index n;
* over infinity there are nE points, each of ramification index m;
* at each of the I finite roots of B, phi=1 and the point is unramified;
* at z=infinity,

      1-phi=B/k^m = c*z^(-((m+n)E-1))*(1+O(z^-1)),       (8)

  so infinity lies over 1 with ramification index

      R=(m+n)E-1.                                        (9)

The ramification contributions already sum to

    mE(n-1)+nE(m-1)+(R-1)
      =2mnE-2.                                           (10)

This is the full Riemann--Hurwitz total for a degree-mnE map P1->P1.
Consequently (7) has NO other critical point.  Equivalently it is a Belyi
map with branch values contained in {0,1,infinity} and passport

    0:        n^(mE),
    infinity: m^(nE),
    1:        ((m+n)E-1), 1^(K E+1).                    (11)

No external classification of such passports is used.

The same conclusion follows differentially from

    phi'/phi=n*h'/h-m*k'/k=C/(D*h*k).                    (12)

Equation (12) is the canonical contact source differential.

## 4. Complete weighted-root moments

Partial fractions of (12) give residues

    Res_alpha C dz/(D h k)=n       for h(alpha)=0,
    Res_beta  C dz/(D h k)=-m      for k(beta)=0.         (13)

Since 1/(hk)=O(z^(-(m+n)E)) at infinity, expansion of (13) yields the exact
finite moment family

    n*sum_(h(alpha)=0) alpha^j
      -m*sum_(k(beta)=0) beta^j = 0,

          0<=j<=(m+n)E-2.                               (14)

At j=(m+n)E-1 the same sum is the nonzero leading coefficient of
C/(D h k).  Thus (14) is maximal.  It is exactly the infinity cancellation
needed to make the Wronskian constant; it is not an extra assumption.

These equations retain every root because h,k are already proved
squarefree.  They may be rewritten by Newton identities as polynomial
relations in the coefficients, avoiding root choices entirely.

## 5. The full linear contact adjoint

For fixed h define

    L_h: C[z]_(<=N) -> C[z]_(<=M+N-2),
    L_h(q)=D*(n*h'*q-m*h*q').                             (15)

The top z^(M+N-1) term cancels identically at deg q=N.

**Lemma 1.** L_h is injective.

Proof.  If L_h(q)=0 and q!=0, then q^m/h^n is constant.  Since gcd(m,n)=1,
every root multiplicity of h is divisible by m.  But h is squarefree by
(1) and m>1, contradiction. QED.

Hence its cokernel has dimension

    (M+N-1)-(N+1)=M-2=mE-2.                              (16)

This number can be zero; the empty adjoint family is intended in that case.

An explicit basis of the dual cokernel is obtained without roots.  Write

    h=sum_(i=0)^M h_i z^i, h_M!=0.

For an output covector c=(c_0,...,c_(M+N-2)), the condition c L_h=0 is,
for every 0<=j<=N,

    sum_(i=0)^M D*(n*i-m*j)*h_i*c_(i+j-1)=0,             (17)

with c_r=0 outside 0<=r<=M+N-2.  The j=N equation has no c_(M+N-1)
and pivots downward using the nonzero scalar factors and h_M; descending
j=N,N-1,... gives a finite recurrence.  Equivalently choose freely the
first M-2 entries c_0,...,c_(M-3), solve (17), and obtain mE-2 polynomial
adjoint covectors after multiplying by a power of h_M.  No discriminant
or root separation is required in this coefficient construction.

For the constant source e_0, the contact equation (1) is soluble precisely
when EVERY such adjoint has zero source evaluation.  Thus the terminal
positive-contact condition is exactly the vanishing of a finite symbolic
adjoint family of size mE-2.

This is a complete answer for the FACE operator (15), not for universal H10:
actual positive contacts supplied by the H9 lane satisfy these adjoints by
definition, so one must still use the lower/global marked rows to obtain a
new separator.

## 6. Why no contact-only residue can close H10

Equations (7)--(14) show the obstruction sharply.  The constant source is
compatible with a terminal face exactly when the associated Belyi passport
exists.  Such contacts occur in the repository controls, so a functional
using only h,k and (1) cannot distinguish a globally descending Keller pair
from a locally admissible contact.

The next adjoint must therefore couple at least one original source/endpoint
mark or a lower reconstructed defect/source row to the face adjoints (17).
This is consistent with R10-01's fixed-defect rigidity and R10-07's full-row
controls: support-only and face-only exclusion are insufficient.

## 7. Exact handoff to the global adjoint

Let T_global be the complete normalized matrix of note 07.  Pull a contact
covector c from (17) backward through the exact radial coefficient map.  Its
defect on the omitted global rows is an explicit finite covector d(c).
A terminal H10 separator is therefore equivalent to solving

    eta*T_global = -d(c)                                (18)

using endpoint/mark covectors eta while retaining

    (c+eta)(b_source) != 0.                              (19)

Equations (18)--(19) are the correct global extension problem.  They are
finite and symbolic on every recorded radial chain; nonunit pivots must be
split exactly as in note 02.  A solution of (18) with zero source value is
not an obstruction.

This note supplies the canonical face part and proves that any remaining
failure is genuinely global-mark information, rather than an unclassified
contact-root phenomenon.
