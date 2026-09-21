# Small ramification indices force finite local template families

21 September 2026. AUTHOR-PROOF; independent review and source applicability
review pending. Unrestricted JC2 remains OPEN.

## Contract, ownership and exact hypothesis

This is an additive source-local task for the support-recovery author, not a
replacement for Codex's ADE/trigonal marking, Fable's geometry classification,
or the independent T123 gluing work. Consumers: C/126 branch separation and
T123/source-forcing/01's defect allocation. Source pin:
f673ad2d97e2f99ab34c25080393cb4ea8bdfbdf. Canonical PLAN/graph remain authoritative;
this packet requests AUTHOR intake only and promotes no upstream statement.

Let pi:(Y,y)->(C^2,p) be a finite normal analytic germ. There is exactly one
missing prime germ M through y, and every ramification prime is contained in
M. Assume the following ENDPOINT-CHART hypothesis explicitly:

  (Y,M) = (C^2_{u,v},{u=0})/Gamma,

where Gamma is a cyclic linear group of order alpha, acting freely away from
the origin. Alpha=1 is allowed. The quotient map is q. Put h=pi q=(P,Q).
Write e for pi's generic normal ramification index along M, n for its local
surface degree, and beta for the irreducible image branch of M. Write a for
the local degree of M's normalization over beta's normalization, and r for
beta's multiplicity. These are NOT the global Keller degree or polynomial
coordinate degrees. On the uniformizing axis, the normalization degree is
b=alpha*a. The ramification formula, since q is unramified in codimension one,
gives J_h=u^(e-1) times a unit. The degree of h is alpha*n.

An actual source must supply the endpoint chart separately. A rational tree
alone is not that chart. No assertion about unknown end-filling slopes is used.

## 1. Smooth corank-one formula, for every e>=2

Assume alpha=1 and rank(d pi_y)=1. Choose a target coordinate whose pullback
is a source coordinate x; write pi(x,t)=(x,G(x,t)). Choose t so M is a graph
x=psi(t). This is possible when x|M is ramified because M is smooth and its
tangent is then the t-axis; in the unramified case choose t with nonzero
restriction to M. Finiteness excludes psi identically zero: G_t=0 on M
would then make both target coordinates constant there. Set ord(psi)=r0>=1.
The unique ramification divisor gives

  G_t=(x-psi(t))^(e-1) v(x,t),  v(0,0)!=0.

Subtract G(x,0) by an invertible analytic target shear. If psi(t)=c*t^r0+...
and v(0,0)=v0, the image of M is parametrized by

  x=psi(t),
  G(psi(t),t)=c^(e-1)*v0*I(r0,e)*t^(r0*(e-1)+1)+higher terms,
  I(r0,e)=integral_0^1 (1-z^r0)^(e-1) dz > 0.

This follows by integrating G_t from 0 to t and substituting z=t*w; all
other terms have strictly higher order. The two leading orders are coprime.
Thus the map on normalizations has degree a=1, r=r0, and, if r>=2, beta
has exactly one Puiseux pair

  (r, r*(e-1)+1).

This is its embedded topological type, not an assertion that every such
branch is analytically equivalent to its monomial model. For r=1 it is smooth.
Finally, G(0,t) has order r*(e-1)+1, giving

  n=r*(e-1)+1,   a=1.                                  (1)

All these statements are local analytic statements, not polynomial coordinate
changes on the original Keller pair.

## 2. Indices one and two

If e=1, J_h is a unit. The finite germ h has degree one; hence alpha=n=1,
pi is a local isomorphism, and beta is smooth with a=1.

Suppose e=2. If dh_0 had rank zero, both P and Q would have order at least
two and their Jacobian would have order at least two, contrary to ord J_h=1.
Thus dh_0 has rank one. A nontrivial small cyclic group has no invariant
linear form: its generator has no eigenvalue one. Since P,Q are invariant,
alpha>1 would force dh_0=0. Therefore alpha=1 and section 1 applies:

  beta is smooth or of one-pair type (r,r+1),
  n=r+1,  a=1.                                        (2)

In particular an A_(2k) branch with k>=2 cannot have an index-two endpoint
preimage, regardless of the global covering degree or other target branches.

## 3. Index three, corank zero: a stronger local classification

Now e=3 and dh_0=0. Its two quadratic initial forms U,V are independent and
satisfy J(U,V)=c*u^2 with c!=0. Write their coefficient rows as (A,B,C) and
(D,E,F) in the basis (u^2,uv,v^2). The uv and v^2 coefficients of J vanish,
so AF=CD and BF=CE, whereas AE-BD!=0. These equations force C=F=0.
Consequently U,V span u^2 and uv. Linear target changes and a source linear
change preserving u=0 arrange

  P_2=c0*u^2,  c0!=0;   Q_2=u*v.

Choose Q generically among target linear combinations so its restriction to
beta has order r. The exclusion of a zero uv coefficient is another proper
linear condition and is compatible with this choice. Then

  m:=ord Q(0,v)=b*r>=3,   b=alpha*a.

Write P=p0(v)+p1(v)u+p2(v)u^2+... and
Q=q0(v)+q1(v)u+q2(v)u^2+.... Here q1=v+O(v^2), p2(0)=c0 and ord p1>=2.
The coefficients of u^0 and u^1 in J_h vanish exactly:

  p1*q0' = p0'*q1,
  2*p2*q0' + p1*q1' - p1'*q1 - 2*p0'*q2 = 0.          (3)

Since q0 has finite order m, p1 cannot vanish identically. If ord p1=k>=2,
substitution of the first equation into the second shows that the leading
order on its left after rearrangement is k, with nonzero coefficient
proportional to k-1, while the right side 2*p2*q0' has order m-1. Therefore

  ord p1=m-1,   ord p0=2m-2.                          (4)

The leading coefficient in the latter is nonzero: if q0=d*v^m+... it is
c0*m^2*d^2/((m-2)*(m-1)). Both orders m and 2m-2 must be divisible by b,
because P|M and Q|M factor through beta's normalization. Thus

  b=alpha*a divides 2.                               (5)

There are only the following local branch families:

* b=2: r>=2; beta has exactly one Puiseux pair (r,2r-1).
  Either alpha=1,a=2, or alpha=2,a=1.
* b=1: alpha=a=1 and r=m>=3. If r is odd, beta has exactly one pair
  (r,2r-2). If r is even, its characteristic exponents start with r,2r-2
  and have exactly one further characteristic exponent, an odd integer
  larger than 2r-2. No claim about the value of that last exponent is made.

For the even-r assertion, use Q=z^r as local normalization parameter form.
The gcd after the first nonintegral exponent is two. Primitivity forces an
odd exponent later; it reduces the gcd to one, leaving no further
characteristic exponents. This is not an analytic normal-form claim.

### Exact local degree, without an unproved tangent-degree identification

The germ Q=0 has two smooth transverse branches. One is transverse to u=0;
on it Q_v has order one and u is a parameter. Differentiating P along it
using J_h=u^2 times a unit shows that its contribution to I(P,Q) is two.
The other is u=eta(v), tangent to u=0. It is not identically u=0, for that
would make the finite map contract a curve. The factorization of the nodal
Q shows ord eta=m-1. On this branch Q_u has order one. The chain rule gives
ord(P restricted to this branch)=2m-2. Adding the two intersection numbers,

  alpha*n=I(P,Q)=2m; therefore n=2*a*r.                (6)

In particular every corank-zero index-three endpoint germ has even local
surface degree. At a singular endpoint alpha=2 and a=1 necessarily.

## 4. Index three, odd-degree alternative

If e=3 and dh_0 has rank one, then alpha=1 and section 1 gives the single-pair
family (r,2r+1), degree n=2r+1 and a=1. Combining with section 3:

  odd n => smooth corank-one source => (r,2r+1), a=1;
  all other index-three endpoint germs have the section 3 families.

For a multiplicity-two singular branch this leaves ONLY

  A2: the b=2 corank-zero branch (2,3), or
  A4: the corank-one branch (2,5).

No A_(2k) with k>=3 has an endpoint preimage of index e<=3.
The small-index list is uniform in all local and global degrees.

## 5. Actual retained defect, not just singularity nomenclature

On the actual local orbit over a missing point y, the distinguished target
branch has a missing degree e*a: a points of the normalized missing curve
coalesce at y, each with normal index e. Every other prime over that branch
is retained and unramified. Thus C/126's retained contribution is

  R_y=n-e*a.                                           (7)

This is not n-e unless a=1. The formulas above give

  e=2: R_y=r-1;
  e=3, corank one: R_y=2r-2;
  e=3, corank zero: R_y=a*(2r-3).

Other analytic target branches through p retain the whole orbit, by C/126;
therefore the same R_y is its contribution to Delta_p in the full reducible
source ledger. Contacts and branch multiplicities must still be counted
there. These local statements do not assume a common target projection.

## 6. Provenance, scope and first remaining implication

The basic cyclic-endpoint index-two obstruction and index-three parity
argument also occur in concurrent public research:

  alok/jacobian-two, docs/one-dicritical-source-smoothness.md,
  main@ded8e67fb47c155f83ec9bd68af6014499fc2d61,
  blob f07c3cd49fb4ab9c330e0a470c82aa3b5dfec159, sections 1--2.

That source was read through the GitHub connector; it applies these ideas
to two degree-six one-dicritical passports and explicitly leaves them open.
No external code, fixtures or proof prose is imported. The coefficient
calculation (3)--(5), the full small-index branch list, and its retained
consumer are derived here. Priority of these formulations is UNRESOLVED;
the overlapping small-index facts are not claimed as new.

Borisov, On the Stein factorization of resolutions of Jacobian self-maps of
P2, Definition 2.4 and Propositions 2.10--2.11, printed p.8, provide the
actual minimal finite-chain input relevant to an endpoint adapter. Primary
PDF https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf
was read and p.8 inspected as a screenshot. This does not by itself replace
the needed analytic ENDPOINT-CHART identification. A separate source intake
must verify the Hirzebruch--Jung pair/curvette step and all actual-source
hypotheses; no unreviewed T123 collar or filling-slope theorem is consumed.

Remaining universal gap: higher ramification indices and global source
realization can still satisfy the ledger. No source degree bound, universal
nonordinary exclusion, or proof of JC2 follows from this packet alone.
