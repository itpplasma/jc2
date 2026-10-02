# Joint weighted family at one missing valuation: exact Kummer compatibility

2 October 2026. Exact common-prime geometry and irrational-pole theorem.
Independent reconstruction agrees with the peer's irrational-weight claim.
No boundary extension, completeness, properness, or inverse is promoted.

## Frozen source and evidence

Observed HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full `git diff --binary HEAD` SHA-256, including staged changes:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty), measured at this task's start.
Input hashes measured before this candidate:

* continuation-primitive-audit:
  `33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf`.
* continuation-full-fiber:
  `80b9b9ce41ad1b6563220991f1c15f3ec7b5ec413bdf2969e1b97e38facf0d32`.
* mathematical-contract:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.

Use ONE arbitrary actual P,Q in S=C[x,y], J(P,Q)=kappa!=0, without
source degree bounds or profile restrictions. R=C[P,Q], L=C(x,y), A is
the integral closure of R in L, Y=Spec(A), and pi:Y→Spec(R) is finite.
The original X=Spec(S) embeds openly in Y by the quasi-finite normal
factorization. A is contained in S: its elements are integral over S
and belong to Frac(S), while S is integrally closed.

Let nu be ONE actual generic missing divisor D in Y\X and Delta=pi(D).
Retain this same nu, its ramification index e, and its residue extension
throughout every center and weight comparison. Delta is a target divisor.
No missing/retained labels or different inertia orbits are combined.

## 1. The entire family already closes as one exact infinitesimal algebra

Let DP,DQ be the actual polynomial dual derivations. They commute, have
zero divergence in dx wedge dy, and satisfy DP(P)=DQ(Q)=1,
DP(Q)=DQ(P)=0. For arbitrary centers a,b put

    U_a=(P-a)DP, V_b=(Q-b)DQ,
    E_ab^(r,s)=r U_a+s V_b.

Then [U_a,V_b]=0 and div(U_a)=div(V_b)=1. Also
[DP,U_a]=DP, [DQ,V_b]=DQ; all center variation and arbitrary real or
complex weight variation are literal polynomial combinations of these
S-derivations. This is an infinitesimal algebra, not a global action.

## 2. Exact SAME-prime normal form for every lifted direction

At a generic smooth point of Delta choose target coordinates h,w with
Delta={h=0}. After completing the DVR and a finite unramified residue
extension, tame characteristic-zero normalization permits

    h=u^e, w=w

at the chosen source prime. This is a local base change at the SAME
valuation; it constructs neither a new plane source nor a global cover.
For ANY target vector field T its unique rational lift satisfies

    lift(T)=(T(h)/(e*u^(e-1))) partial_u+T(w) partial_w. (K)

T(h),T(w) are pulled back through h=u^e. In particular two lifted
translations commute exactly, including their polar normal terms.
Their independent coefficient matrix has determinant a unit times
u^(1-e). The pulled-back source area form has density a unit times
u^(e-1). Divergence in this actual area density reproduces every target
divergence, so the constant-divergence conditions are consistent with
those poles.

For the entire weighted family the relevant normal numerator is

    r*(P-a)*h_P+s*(Q-b)*h_Q.                           (N)

The pole order is e-1 whenever (N) has nonzero residue at Delta. Special
weights may cancel that residue only when their target field is tangent
to the SAME Delta. Two independent directions cannot both be tangent
there. Hence regularity at D of both U_a and V_b, when their coefficients
are units there, would force e=1. Polynomiality of U_a,V_b on X is NOT
that missing boundary-regularity premise.

## 3. Independent proof: irrational positive weights force transversality

Fix a center and write p=P-a,q=Q-b. Suppose Delta meets {pq!=0} densely.
Let f(p,q) be its irreducible defining polynomial. If the target diagonal
field T=r p partial_p+s q partial_q is tangent, f divides T(f).
Since T does not increase ordinary degree, T(f)=lambda*f for a constant
lambda (including lambda=0). If r,s are positive and r/s irrational,
all monomial weights r*i+s*j are distinct. Thus an eigenpolynomial
has just one monomial. An irreducible nonconstant monomial defines a
coordinate axis, contrary to the dense torus hypothesis. This proves

    T(f) is a unit at the generic point of Delta.       (I)

This argument independently checks the peer theorem; it does not invoke
rational integrability or local finiteness. It uses the actual target
coordinates and full defining polynomial, not one leading face.

Combining (I) with (K), every ramified missing prime e>1 has an EXACT
normal pole of order e-1 for every positive irrational-weight E_ab
under that torus hypothesis. A regular finite-etale center avoids the
images of missing divisors. In particular a vertical/horizontal Delta
cannot coincide with that center's p=0/q=0 axis, so the dense-torus
condition holds at its generic point as well.

Thus irrational weights remove accidental tangencies: they expose
ramification as a pole instead of eliminating it. For e=1 the lift is
regular on Y at D, but D can still be omitted from X and reached in
finite time. Boundary poles and unramified missing points remain distinct.

## 4. Time branching and the joint monodromy use ONE inertia orbit

Near a transverse hit, a target trajectory has
h(time)=alpha*(time-time0)+higher terms, alpha!=0. Its lifted normal
coordinate therefore behaves as (alpha*(time-time0))^(1/e). A small loop
in time gives exactly the normal inertia cycle u→exp(2*pi*i/e)u.
Every transverse member of the family sees that SAME cycle at this
same prime. Residue-degree copies, if present, remain separate; this
is not a claim that the whole degree-mu cover is one e-cycle.

The consistency follows from unique lifting of target derivations in
the separable field extension. Infinitesimal commutation cannot be
upgraded to a global commuting action when continuation meets this
boundary: the homotopy between flow paths can cross the missing/branch
support. No incompatibility between different irrational weights or
transverse translations is produced by (K) or by their local inertia.

## 5. Exact local control and the failed full-source extension row

The model h=u^e,w=w supports ALL target translations and ALL weighted
fields with their correct divergence in the pulled-back area density.
A rational source frame can even give a constant Jacobian:

    x=u^(-1), y=-e*u^(e+1)*w,
    P=x^(-e), Q=-x^(e+1)*y/e, J(P,Q)=1.

But here the common dual field DQ=-e*x^(-e-1)partial_y is not polynomial
on the whole source plane, and P is not polynomial either. This is ONLY
a local differential/monodromy falsifier, NOT a full-family polynomial
Keller counterexample. It identifies precisely the row that a repair
must use; it does not erase that stronger actual-source hypothesis.

For the actual source, DP and DQ do preserve S. Yet a polynomial in S
can have a pole at an omitted prime of Y. Neither A⊂S nor preservation
of S implies preservation of A or of its local DVR at nu. At a ramified
prime, a transverse derivation sends a uniformizer to order 1-e.
Repeated transverse derivatives have orders 1-n*e; their nonvanishing
leading coefficients follow from the factors 1-j*e. Unbounded polynomial
degrees on the source do not contradict these unbounded negative orders.

## Fresh independent review of the peer pole theorem

After reconstructing sections 2–3 above, read the peer artifact
continuation-noncommensurate.md, frozen SHA-256
`f0da47e8d7d55c80c0f2e5c35e94d23abbdc67dc1ad02a0fe2028ab3e2d4492d`.
Review scope is ONLY its section 2 irrational transversality and exact
valuation pole; no torus-cover consumer or formal invariant claim is
included in this verdict.

PASS: irreducibility converts target tangency into f dividing V(f);
ordinary degree forces a constant cofactor; irrational weights separate
monomials; the only irreducible monomial divisors are coordinate axes.
Thus V(f) has valuation zero at every prime over a noncoordinate divisor.
The tame identity f=u^e then gives valuation 1-e for the lifted E(u),
without a foliation saturation or a boundary-regularity assumption.
The result GUARANTEES the stated pole. It does not contradict the
polynomial field on X, and e=1 remains a separate omitted-boundary case.

## Exact outcome and first missing source row

Established universally: one common tame normal form for the whole
actual family, compatible local commutators/divergences/inertia, and
irrational transversality with exact pole order e-1 at every ramified
missing prime whose image meets the shifted target torus. This is a
sharp boundary diagnostic, not a source nonproperness exclusion.

First unsupported implication: GLOBAL separate polynomiality of P,Q
and their dual translations on X implies regular extension at the omitted
integral-closure primes. Preservation of S has not supplied preservation
of the local ring of A there. This is the existing source-to-normalization
obstruction, not a new conditional producer or a proposed repair by
commuting flows. No invariant lattice, coherent connection, complete
flow, or boundary regularity is assumed here.

The local joint-family mechanism yields no further obstruction: all its
requested identities hold on the same ramified model. A successful next
step must supply that missing source-to-normalization extension, rather
than another scalar time/divisor balance or another weight combination.
