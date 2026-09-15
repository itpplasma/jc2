# R7-4: actual-pair lift exclusions for fractional binomial faces

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, unreviewed, for
Theorems 1--3 and their explicitly stated local scopes. **OPEN** for
universal H9/R7-4. This is a general-corner local-lift theorem, NOT a
re-enumeration of H5 or a claim about every face with the same denominator.
It continues 4a616368 (contact index) and d96fb68e (all-normal dichotomy).

## Working packet

TERMINAL CLAIM: exclude the nonprimitive and contact exits of actual
marked Laurent pairs on general corners, retaining the SAME pair and E_-.
ESTABLISHED: the complete source correction and resonance dichotomy of
r7-h9-fractional-dichotomy-gpt-6-astra-pro-20260915.md, Lemma 1/Theorem 2;
r7-h9-contact-index-gpt-6-astra-pro-20260915.md, Theorem 1. Those are AUTHOR
PROOF dependencies, not assumed independent-review promotions.
FIRST GAP: the surviving arithmetic contacts and general fractional face
shapes need a contradiction from the actual marked endpoint constraints.
FALSIFIER: an omitted first source contact, an angular-source solution
incorrectly treated as a complete lift, or a full lift in an excluded case.
FORBIDDEN: delete the unit slope, negative rows or zero-root resonance;
assume a rational source primitive retains G's endpoint; extend binomial
face exclusions to all faces of that denominator; call local survival JC2.
CHECK: check_r7_h9_lift.py, independent integer-normal enumeration, direct
source-image matrices, both-root physical contacts and chain rules.

All statements allow arbitrary lower coefficients, including zeros and
negative t powers. Every algebraic root of the named faces is included.
They hold for every coprime 1<m<n, not a finite list of degree pairs.
A globally marked pair is a special case of the local regular category
used here, so excluded local lifts are excluded on EVERY actual U1 E_-
stratum. For surviving lifts E_- remains an unsolved compatibility input.
T9 is respected: no fixed residual-ideal exponent or local rigidity is
assumed; both (Res_j) roots and both mu_3 sectors remain untouched. All
THREE reviewed H5 Theorem 7 families stand; none is excluded here.

## 1. The complete first-event alternative

Call (W,E,p) a local state when the ACTUAL pair has upper t degrees
mW,nW, common top coefficient root order E>=1 at delta=0, and source
c(delta)t^p plus lower t powers, c(0)!=0, p>=0. Coefficients of both
pair and source are regular in delta; C[[delta]]((t^-1)) suffices.
Put S=m+n. Suppose SW>p+1 and Z=(p+1)E-W>0. Then

    theta_c=(SE-1)/(SW-p-1)>E/W.                        (1)

Above theta_c the initial weights m(bW-aE), n(bW-aE) have a STRICT
source gap. Descend the slope from infinity. Either the first joint
break is above theta_c, or a sourced contact occurs at theta_c.
If no lower face term appears even at theta_c, the two monomial faces
have zero bracket and cannot supply the source, which is impossible.

This is exhaustive despite infinitely many negative rows. Before the
initial pole degree vanishes, positive-weight monomials have positive
t exponents, bounded by mW,nW. Only coefficient orders below mE,nE
can enter a first break, hence there are finitely many candidates.
At a strict break the actual faces are Q^m,Q^n by the coupled source
argument. Their common lowest vertex is (L,K) with integers

    1<=L<W, 0<=K<E, theta=(E-K)/(W-L)>E/W.                (2)

Integrality is supplied by extracting Q from BOTH faces and gcd(m,n)=1,
not by declaring the effective indices mD,nD coprime. At equality the
faces need not be common powers; apply the contact theorem instead.

**Theorem 1 (primitive constant-source lift).** If p=0, E>W and
 gcd(W,E)=1, no local state exists for any coprime 1<m<n.

*Proof.* The hypotheses of (1) hold. Any strict first break has b>a and
T=b-a>0. The dichotomy has no zero-root option when p=0 and no fractional
index dividing gcd(W,E)=1. A contact is impossible because D<=p=0.
The first-event alternative is exhausted. QED.

This all-W,E result is used as a child obstruction, not asserted to
exclude a nonprimitive incoming face merely from its endpoint gcd.

## 2. A uniform staircase theorem, including the critical exits

**Theorem 2 (staircase lift).** For k>=2 consider the local state

    (W,E,p)=(k+1,k,k-1).                                (3)

For k=2 it is impossible. For k>=3, it requires integers D,b satisfying

    Z=k^2-k-1,  D|Z, 1<=D<=k-2, gcd(D,b)=1,
    b*Z=D*(k*(m+n)-1),  and b divides m or n.            (4)

If the first event is not a contact, its slope is EXACTLY one and its
angular root is z(z-beta)^k, beta!=0, up to a nonzero scalar. Continuing
the COMPLETE pair at beta produces the state (1,k,k-2), which must take
a contact. No rational source remainder is used as the new pair.
For k=3, (4) forces 3m-2n=1.

*Proof: the first strict face.* Formula (1) applies, since
SW-p-1=S(k+1)-k>0 and (p+1)E-W=Z>0. If (2) has theta>1, the primitive
index theorem excludes it: gcd(k+1,k)=1 and the zero-root option is
absent at slopes greater than one. If theta<=1, the inequality in (2)
gives K<kL/(k+1), hence K<=L-1, while theta<=1 gives K>=L-1.
Consequently theta=1 and K=L-1. At this face D=1,T=k-1,g=1.
The zero-root option is (k-1)L in {1,...,k-1}; it forces L=1.
Thus its angular root has the form h=z*P(z), deg P=k, P(0)!=0.
This strict event requires S>k-1; equality S=k-1 is kept as a CONTACT,
not silently treated as a strict event.

*Proof: the exact source and repeated root.* Complete correction gives

    V'-(k-1)*(h'/h)*V=C*z^(k-1),  rad(h)|V.              (5)

If deg V>k, the top coefficient forces deg V=k^2-1. Subtract the
unique multiple of the polynomial kernel h^(k-1) cancelling that term.
The result still satisfies (5), remains divisible by rad h, and cannot
have degree between k+1 and k^2-2. It therefore has degree exactly k;
a smaller degree cannot supply the source. Its order at zero must be
k-1 or k. The latter leaves no room for the required nonzero root of h.
Thus V=c*z^(k-1)*(z-beta), beta!=0. Every nonzero root of h is this beta,
so h=z(z-beta)^k after normalization. In fact this source is SOLUBLE:

    (z^(k-1)(z-beta))'-(k-1)*(h'/h)*z^(k-1)(z-beta)
                   =-(k^2-k-1)*z^(k-1).                (6)

The nonzero factor Z means (5) alone cannot exclude the face.

*Proof: continue the actual pair.* Use delta=tau^-1,t=tau*z and then
recenter z at beta. The determinant in coordinates (z,tau) is tau^-1.
The full source has upper tau degree k-2 and coefficient a nonzero
multiple of z^(k-1), a unit at beta. The upper degrees of the pair are
m,n and the common top root has order k there. Every fixed tau
coefficient receives only finitely many old monomials; negative z
powers are regular at beta!=0. Hence the child is the ACTUAL regular
local state (1,k,k-2), not the rational solution (6).
There can be no strict break for this state: a common positive-weight
root of t-degree one, divisible by t, is a monomial. Its first event
must therefore be a contact. The contact theorem applies with the same
Z=k(k-1)-1, and yields D<=k-2 and (4). Its positive-source threshold
exists because the preceding strict event required S>k-1.

*Proof: contacts at the original vertex.* Such a contact instead gives
D<=k-1, D|Z and the same b*Z=D*(kS-1), gcd(D,b)=1, b|m or b|n.
For k>=3, D=k-1 is impossible since Z=-1 mod (k-1), proving (4) also
in this case. The b=1 possibility is retained, including S=k-1;
no minimum-order orientation is asserted for it.
For k=2, the original contact would require D=1,b=2S-1>n,m, impossible;
the child has p=0 and admits no contact. Thus k=2 is fully excluded.
Finally k=3 gives D=1 and 5b=3S-1. As n>=m+1, b>m, so b cannot divide
m. Also 2b>n, so b|n implies b=n. Thus 2n=3m-1. QED.

## 3. Actual fractional-face exclusions, not just source tests

**Theorem 3 (binomial fractional lifts).** Suppose an actual regular
pair, coprime 1<m<n and constant top source p=0, has the indicated
strict-gap physical face Q^m,Q^n at normal (a,b)=(1,r):

    r=2: Q=t*(delta^2*t-beta)^3;
    r>=3: Q=t*(delta^r*t-beta)^(r-1), beta!=0.            (7)

Allow arbitrary nonzero face scalars consistently normalized, and every
lower coefficient and endpoint stratum. Then r=2 and r=3 are impossible;
r=4 requires 3m-2n=1. For every r>=4 the necessary test (4) holds with
k=r-1. This is a theorem about the faces (7), NOT all faces of index r.

*Proof.* Substitute delta=tau^-1,t=tau^r*z. The face is
 tau^r*z*(z-beta)^e, e=3 at r=2 and e=r-1 otherwise. The determinant is
 tau^(r-2), so the complete pair, continued at z=beta, has local state

    (W,E,p)=(2,3,0) for r=2;
    (W,E,p)=(r,r-1,r-2) for r>=3.                       (8)

Regularity and all lower modes follow by the finite-coefficient argument
above; the new source coefficient is a unit at beta. Theorem 1 excludes
the first state. Theorem 2 excludes r=3, gives the stated r=4 family and
proves the all-r arithmetic filter. QED.

These are exactly the shapes that gave rational sharpness at p=0 in
the preceding checkpoint. Their rational corrections exist, yet the
actual-pair requirement rules out the first two uniformly in m,n.
This is a proved lift obstruction, not another reformulation of H9.
No conclusion for p>0 in (7), or for arbitrary Q with the same r, is
asserted. All nonzero beta, including every algebraic root, are covered.

## 4. Genuine surviving contacts: both algebraic roots retained

For m=3,n=4, let B be EITHER root of 54B^2-36B+5=0, and put

    C=4/3, D=2/9+4B/3, E=-4/81+4B/9,
    F=delta^9*t^3+delta^5*t^2+B*delta*t,
    G=delta^12*t^4+C*delta^8*t^3+D*delta^4*t^2+E*t.       (9)

Then J(F,G)=B*E*t, B*E!=0, and (9) is a complete polynomial local
state (1,3,1). Substituting delta->delta*t gives an actual polynomial
local state (4,3,2), with J=B*E*t^2. These justify retaining, not
excluding, the arithmetic alternative of Theorem 2 at k=3.

For a direct proof set f=z(z^2+z+B), g=z(z^3+Cz^2+Dz+E). The four
higher coefficients of 3fg'-4f'g vanish successively by the displayed
C,D,E and 54B^2-36B+5=0; the remaining term is -B*E*z.
The exact physical substitution proves (9)'s bracket; the second map
has determinant t. The two roots B=(6+sqrt(6))/18,(6-sqrt(6))/18 are
distinct, nonzero, and neither makes E zero.

These are NOT marked H6 solutions or Keller counterexamples: their
G(0,t)=E*t violates source polynomial descent at the toric boundary,
and neither prescribed full M nor the opposite face is supplied.
At a nonzero source root their local regularity is genuine; toric
u=0 divisibility cannot be imposed after recentering. Thus there is no
local contradiction left to invent at this contact solely from the
complete polynomial identity and top vertex.

## Four obstructions and the exact remaining gap

O1, negative endpoint modes: the full pair is pulled back coefficient by
coefficient; all negative rows are retained. The actual E_- is never
assigned to (5)'s subtracted primitive. O2, nonpositive digits: only
actual support orders and positive auxiliary deficits enter, not signs
of approximate-root digits. O3, effective indices: the incoming faces
have nonprimitive endpoint gcd r, while primitive CHILD states arise by
an explicit map; gcd(m,n) is used only to extract joint face roots.
O4, atlas versus adapted collapse: every map and source determinant is
written down; these are local obstructions, not a global detector.

## First gap

General non-binomial fractional faces, the surviving contacts of (4),
and contacts at other general-corner states must be tested against BOTH
endpoint windows of the SAME descended pair. The U1 record is carried,
not produced. The genuine contacts (9) prove that local regularity and
source alone are insufficient. No same-pair two-endpoint inconsistency,
universal adapted collapse, B16 completion or unrestricted JC2 is claimed.

## Controls and execution

1043 exact checks PASS in 3.254 seconds. Two independent enumerations
(endpoint differences and primitive integer normals) cover the first
strict edges at k=2..12; source-image matrices test every partition of
k=2..7 after the PROVED degree cap; exact contact arithmetic at k=2,3,
both algebraic roots in (9), and physical source determinants are replayed.
P9--P12 were recorded before execution and all held. These checks do not
replace the all-k proofs. No new prediction changed; the earlier b=1
P5 repair remains explicitly recorded in the contact checkpoint.

Zero-source compositions fail c(0)!=0; Abhyankar fails the prescribed
source; near-Keller, extreme-row and finite-prefix controls fail the
complete identity or full marks. These are hypothesis audits, not new
runs of legacy scripts. K1/K2 retain distinct E_- and cover-negative
rows are not dropped. No algebraic root or mu_3 value is selected.
Independent review and the repository integration gate remain pending.
