# First-order energy detects normalization; missing divisors carry quadratic escape energy

2026-10-04. **AUTHOR PROOF; independent mathematical review NOT RUN.**
Read base: `2ae79f08ea405fe662aca4b76b836760eee423f3` in `itpplasma/jc2`.
Reconciled with current main `2d509df2c443ec76102abcb0648c159bdca54622`.
No assertion of historical priority. No JC2 proof, acceptance promotion,
queue change, or change of mathematical architecture is made.

## 0. What was attempted, and what was actually obtained

The question was whether a specifically planar identity for an inverse
Jacobian matrix supplies a positive, first-order obstruction to a missing
boundary, without discarding the polynomial source.

At the final refresh, the separate packet
`research/experiments/source-first/gaussian-first-second-derivatives-20261004/`
arrived on main. It already proves the Keller forward first-derivative
regularity statement and the next-derivative obstruction. Those overlapping
claims are not claimed as new here. The additions are the full converse,
the non-Keller cofactor generalization, and the quantitative escape law.

Two statements are proved below.

* The full finite normalization is exactly the set of source polynomials
  having finite **cofactor Dirichlet energy**. There is no field-degree
  threshold, and no power of the tested polynomial is needed. This actually
  holds for all dominant quasi-finite polynomial plane maps, not only Keller
  maps. The Keller specialization uses the genuine polynomial inverse frame.
* On each generic missing-divisor chart, the truncated **forward** Jacobian
  energy has an explicit, strictly positive quadratic asymptotic. Its coefficient
  is the source-coordinate pole order times target curve area, not the normal
  ramification index. The calculation uses the exact two-by-two adjugate identity.

These are positive energy theorems, not a proof that the energy is finite for
all Keller maps. The attempted closing estimate would require subquadratic
energy growth. That estimate is not established. The previous whole-plane
control explicitly disproves its derivation from finite Gaussian mass and
polynomiality alone. Section 7 identifies the first unsupported bridge.

## 1. Definitions, scope, and the planar identity

Initially allow any dominant quasi-finite polynomial map

    F=(P,Q): X=A2_C -> A2_C,       S=C[x,y],
    R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K],
    j=P_x Q_y-P_y Q_x != 0 as a polynomial.

Let A be the full integral closure of R in L. It is finite over R and is a
subring of the normal S. The usual quasi-finite factorization identifies
X with an open subset of Y=Spec(A); write pi:Y -> Spec(R) for the finite map.
The source and its two coordinates are unchanged throughout.

For source polynomials f,g, write

    {f,g}=f_x g_y-f_y g_x.

For lambda>0 define a nonnegative, possibly infinite integral

    C_lambda(f) = integral_X ( |{f,Q}|^2 + |{P,f}|^2 )
                             exp[-lambda(|P|^2+|Q|^2)] dV.       (1)

Here dV is ordinary Euclidean Lebesgue measure on C2. It is not a signed
algebraic moment and not a formal Gaussian evaluation.

When j=kappa is a nonzero constant, define the actual polynomial derivations

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

Then C_lambda(f)=|kappa|^2 E_lambda(f), where

    E_lambda(f)=integral_X (|D_P f|^2+|D_Q f|^2) exp(-lambda|F|^2)dV.  (2)

For any complex two-by-two matrix M,

    ||adj(M)||_F^2=||M||_F^2.

In particular, if det(M)=kappa !=0,

    ||M^{-1}||_F^2=||M||_F^2/|kappa|^2.                (3)

This is entrywise: adj([[a,b],[c,d]])=[[d,-b],[-c,a]]. No metric completeness
or integral estimate follows just from (3).

For every P,Q, independently of whether j is constant,

    C_lambda(x)+C_lambda(y)
      = integral_X ||DF||_F^2 exp(-lambda|F|^2) dV
      =: J_lambda(F).                                 (4)

This equality, and not a higher-dimensional analogue assumed without proof,
is the planar link used below.

## 2. Universal normalizer theorem

**Theorem 1.** At the hypotheses of Section 1, for every f in S and every
lambda>0,

    f in A  <=>  C_lambda(f)<infinity.                 (5)

Thus finiteness for one lambda implies finiteness for every positive lambda.
The finite-energy source-polynomial domain is precisely a finite R-ALGEBRA,
not merely a finite module. It is the actual A, not a substitute source.
For a Keller pair the identical characterization holds with E_lambda.
There is no restriction on polynomial degrees or mu, and no smoothness
assumption on the full normalization Y.

### 2.1. Change of variables on the genuine sheets

Choose a nonzero target polynomial h such that over B0={h!=0} the map is
finite etale and all mu normalization sheets belong to X. Locally there,
write the inverse branches as G_i and set f_i=f composed with G_i.
On these branches the chain rule gives

    partial_P f_i=({f,Q}/j) composed with G_i,
    partial_Q f_i=({P,f}/j) composed with G_i.

The real Jacobian of a holomorphic plane map is |j|^2. Applying the area
formula on countably many injective local charts consequently gives

    C_lambda(f)= integral_B0 sum_(i=1)^mu
        (|partial_P f_i|^2+|partial_Q f_i|^2)
        exp[-lambda(|P|^2+|Q|^2)] dV_target.             (6)

The omitted algebraic sets and their source inverse images have real measure
zero. All integrands are nonnegative, so (6) remains valid when infinite.
The rational derivatives need not be defined on the source critical divisor;
(1), which is polynomial there, is the definition. No unweighted area formula
for a non-Keller map is asserted.

### 2.2. Integral elements have finite energy, including all singular points

The Keller specialization of this direction, including the positive trace
and cutoff argument, is also proved in the concurrently arrived packet
named in Section 0. The proof is retained to make the broader cofactor
statement self-contained. It is not a second claim of Keller-theorem novelty.

Suppose f in A. Its monic characteristic polynomial over K has coefficients
in R: integrality and normality of R give this assertion, including when f
is not a primitive field generator. Let

    U(w)=sum_(i=1)^mu |f_i(w)|^2

on B0. Equivalently take the sum of squared absolute values of all roots of
that monic polynomial, with their multiplicities. The multiset of roots
varies continuously, so this defines a continuous U on the entire target.
A monic root bound supplies C,b>=0 with

    0<=U(w)<=C(1+||w||)^(2b).                          (7)

For example any upper bound b for the coefficient degrees suffices after
changing C. Exact optimal exponents are not needed.

The following elementary one-variable argument is enough; it avoids any
regularity assumption at singular points of Y. Fix a generic value of Q.
The corresponding P-line meets {h=0} at only finitely many points. Away from
those points U is a sum of squared absolute values of holomorphic branches,
and is subharmonic. Its continuous, locally bounded extension across the
finitely many points is subharmonic too.

Here is the removable-point argument being used. Subtract a harmonic majorant
on a disk. On a punctured disk a further term epsilon*log(|z|/R) tends to
minus infinity at the puncture, so the maximum principle on annuli bounds
the difference by zero. Let epsilon decrease to zero. This gives the
submean inequality for the canonical extension. The same argument applies
on generic Q-lines. Lines contained in {h=0} form a measure-zero exceptional
set and do not affect the integrals below.

For a smooth compactly supported cutoff eta_T on the P-plane, equal to one
on |P|<=T and zero on |P|>=2T, with T>=1, subharmonicity gives

    4 integral_(|P|<=T, h!=0) sum_i |partial_P f_i|^2 d^2P
       <= integral eta_T Delta_P U
        = integral U Delta_P eta_T
       <= C_eta sup_(|P|<=2T) U.                       (8)

Distributional Laplacians of subharmonic functions are positive measures;
this also follows by convolution with smooth positive kernels. The measure
can have additional singular mass, which only strengthens the first inequality.
We do NOT assume that its restriction off {h=0} is its entire mass.
The last inequality uses the absolute value of Delta eta_T; its L1 norm is
bounded independently of T. Integration by parts is against a compact TARGET
cutoff, so there is no unproved source-infinity boundary term.

Integrating (8) over |Q|<=T, using (7), and then interchanging P and Q yields

    integral_(|P|,|Q|<=T, h!=0) sum_i
       (|partial_P f_i|^2+|partial_Q f_i|^2)
          <= C_f T^2(1+T)^(2b).                       (9)

This controls all finite target points, including images of singular points
of the normalization. Summing over target annuli, Gaussian decay makes the
right-hand side integrable for every lambda>0. Equation (6) proves (5) in
this direction. This is an actual quantitative estimate for elements already
known integral; it is not yet an estimate for arbitrary source polynomials.

### 2.3. Any missing pole gives infinite energy after one derivative

If f not in A, normality supplies a height-one prime E of A with
v_E(f)=-a<0, a a positive integer. Since f belongs to S, this is a missing
prime. Its image is a curve because pi is finite.

Choose a generic smooth point of E avoiding other missing divisors, singular
points and special residue-map points. After analytic changes of target and
normalizer coordinates, the finite map has the tame form

    (t,z) |-> (u,v)=(t^e,z),     f=t^(-a)c(t,z),
    c(0,z)!=0.                                         (10)

The punctured chart t!=0 belongs to the original source. Target coordinate
changes have bounded invertible Jacobians on a smaller compact chart, so they
preserve finiteness of Dirichlet energy. The transverse derivative is

    partial_u f=-(a/e)c(0,z)t^(-a-e)+higher terms.

After pulling the TARGET integral (6) back to (10), its transverse contribution
is comparable to

    |t|^(-2a-2e) |t|^(2e-2) d^2t,

and hence to

    integral_0^epsilon r^(-2a-1) dr = infinity.          (11)

The Gaussian is bounded above and below here. The normal ramification index
has cancelled. This includes e=1 omissions and arbitrary residue degrees;
selecting one genuine branch already gives divergence. There is no
cancellation between sheets in a positive integral. This proves (5).

## 3. Consequences, and what they do not supply

The domain in (5) is finite over R and closed under products because it is A.
This repairs a specific defect of the earlier zeroth-order L2 carrier, which
need not be an algebra. It does not prove that the new domain is all of S.

By (4)--(5), for every dominant quasi-finite polynomial plane map,

    F finite <=> J_lambda(F)<infinity.                 (12)

Indeed finiteness of (4) puts x,y in A, hence A=S. The converse follows from
Theorem 1. This is a theorem about arbitrary such plane maps, not only a
renamed JC2 condition. Its restriction to Keller maps IS an inverse-strength
criterion, and must not be presented as a producer of its own premise.

For a Keller pair one also obtains, automatically,

    a in A => D_P a and D_Q a have finite zeroth-order Gaussian L2 norms.

These derivatives need not be integral themselves. The next derivative can
cross the energy threshold. The Laurent control in Section 6 realizes this
failure exactly. No action of the polynomial inverse frame on A is inferred.

## 4. A quantitative, strictly positive escape law

Here no Keller hypothesis is needed. Retain the dominant quasi-finite plane
map and its actual normalization. Let E be a missing prime. Near a generic
smooth point choose normalizer coordinates (t,z), E={t=0}, with all t!=0
points in X. Write

    G(t,z)=(x(t,z),y(t,z)),     H(t,z)=(P,Q) composed with G.

H extends holomorphically to the full chart. The source-coordinate map G is
meromorphic, and after shrinking the chart it has an expansion

    G(t,z)=t^(-a) B(z)+O(t^(-a+1)),
    a=max{-v_E(x),-v_E(y)}>0,       B(z)!=0.             (13)

The integer a really is positive. If x and y were both regular at the generic
point of E, on some neighborhood they would define a map into the original
X. Composing with X -> Y agrees with the identity on a dense open and hence
everywhere, contradicting that E is missing. Avoid the finite exceptional
set where the leading vector vanishes. Put H_0(z)=H(0,z); it is nonconstant
by finiteness of pi. Choose a compact coordinate disk K on E with H_0'(z)!=0.

For a continuous weight rho strictly positive on H_0(K), for example
rho(w)=exp(-lambda||w||^2), set

    T_T={ (t,z): z in K, 0<|t|<epsilon, ||G(t,z)||<=T }.

**Theorem 2 (local escape-energy law).**

    lim_(T->infinity) T^(-2)
       integral_(G(T_T)) ||DF||_F^2 rho(F) dV_source
       = pi*a integral_K ||H_0'(z)||^2 rho(H_0(z)) d^2z.    (14)

The right-hand side is strictly positive. The pi in this formula is the
usual numerical constant, not the normalization morphism. The coefficient
is the ORIGINAL SOURCE pole order a. It is not e, f, mu, a branch count,
or an arbitrarily labelled missing sheet.

### Proof

On t!=0, the exact chain rule is DF(G) DG=DH. For two-by-two matrices it gives

    ||DF(G)||_F^2 |det(DG)|^2 = ||DH adj(DG)||_F^2.      (15)

This removes the denominator before taking any asymptotic. It remains valid
when the leading determinant terms in DG cancel to high order.
From (13), uniformly for z in K,

    G_t=-a t^(-a-1)B(z)+O(t^(-a)),
    G_z=t^(-a)B'(z)+O(t^(-a+1)),
    H_z=H_0'(z)+O(t),              H_t=O(1).

Writing the columns of DH adj(DG) explicitly shows that its leading matrix
is the outer product

    a t^(-a-1) H_0'(z) (B_y(z),-B_x(z)).

Therefore the pulled-back integrand in (14) has leading density

    a^2 ||B(z)||^2 ||H_0'(z)||^2 rho(H_0(z))
        |t|^(-2a-2) d^2t d^2z.                       (16)

Also ||G||=|t|^(-a)||B(z)||(1+O(|t|)). To justify truncation even if the
error depends on the argument of t, squeeze its radial cutoff between
[(1-delta)||B||/T]^(1/a) and [(1+delta)||B||/T]^(1/a). The part away from
t=0 has bounded integral independently of T. For the leading part,

    2*pi*a^2||B||^2 integral_( (||B||/T)^(1/a) )^epsilon
                       r^(-2a-1)dr
          = pi*a*T^2 + O(1).

After division by T^2, use the uniform error bounds and let delta decrease
to zero. This proves (14). Changes of the normal parameter rescale B and
the cutoff in compensating ways. Changes of z preserve
||H_0'||^2 d^2z, the target-curve area density with multiplicity. QED.

**Global lower bound, not an unproved global limit.** Let

    J_lambda(F;T)=integral_(||source||<=T)
                        ||DF||_F^2 exp(-lambda||F||^2)dV.

If F is not finite, A!=S, so some source polynomial has a pole on a missing
prime. Such a prime admits (13). A single disk K in (14) implies

    liminf_(T->infinity) J_lambda(F;T)/T^2 > 0.         (17)

No assertion of a global sum formula through singular and intersecting
boundary points is made. The local law and the lower bound require none.
Combining (12) and (17) gives

    F finite <=> J_lambda(F;T)=o(T^2).                 (18)

The proof, not a finite numerical scan, covers every degree and all generic
normal ramification and residue indices.

## 5. Why the dimension matters

The normalization test naturally uses the inverse differential multiplied
by |j|^2. In higher dimension its source integrand uses the cofactor matrix,
not the first derivative matrix. The identity ||adj M||^2=||M||^2 is special
to two-by-two matrices. It is exactly what turns (12) and (14) into statements
about the FORWARD first derivatives in the plane.

For the repository's explicit three-variable control, at the source origin
its Jacobian matrix is

    [[0,0,1],[0,1,0],[2,0,0]].

Its determinant is -2, its Frobenius norm squared is 6, and the squared norm
of its adjugate is 9. The claimed planar equality is false there. The script
also checks the full polynomial determinant and the three stated collisions.
This is a dimension control, not a proof that dimension two supplies the
missing energy upper estimate.

## 6. Positive, hostile, and degenerate controls

### 6.1. Polynomial automorphisms of arbitrary degree

For any m,k>=2, take

    a=x+y^m,   P=a,   Q=y+a^k.

The inverse is y=v-u^k, x=u-(v-u^k)^m. Both source and both target
compositions follow directly. Every source polynomial is a polynomial in
P,Q, and Theorem 1 (or direct Gaussian integration of its inverse expression)
makes its energy finite. The checker computes exact inverse-coordinate
Gaussian energies for selected m,k. No uniform bound independent of the
chosen automorphism's degree is claimed.

### 6.2. Full-J Laurent control: energy sees what small moments miss

On C[x,x^-1,y], take, for every integer n>=2,

    P=x^-n,   Q=-x^(n+1)y/n,    J=1.

Put t=1/x and z=Q. Then A=C[t,z], F=(t^n,z),

    x=t^-1, y=-n z t^(n+1),
    dV_source=n^2|t|^(2n-2)d^2t d^2z,
    D_P=t^(1-n)partial_t/n,  D_Q=partial_z.

For a Laurent monomial t^k z^ell, k in Z and ell>=0, its zeroth-order
local L2 norm at t=0 is finite exactly when k>-n. Its energy is finite
exactly when k>=0. For k<0 the transverse energy has radial power 2k-1;
for k=0 its transverse derivative is zero. Distinct Laurent modes cannot
cancel the leading pole of a nonzero Laurent polynomial. Thus the entire
finite-energy Laurent-polynomial domain is exactly A.

For k>0, ell>=0, the full Gaussian integral is explicitly

    E_lambda(t^k z^ell)
       = pi^2 ell! Gamma(k/n) (k^2/n+k ell)
                       lambda^(-k/n-ell-1).           (19)

For k=0, ell>=1 it is n*pi^2*ell*ell!*lambda^(-ell-1); for k=ell=0 it is
zero. Negative k gives infinity. These identities follow from one-variable
radial Gamma integrals, not numerical integration.

In particular t is integral and has finite energy, but
D_P(t)=t^(1-n)/n has finite zeroth-order L2 norm and infinite energy.
This explicitly forbids promoting finite energy of integral elements to
stability of A under the target derivatives. Also x has finite zeroth-order
moments of many orders when n is large, but already has infinite energy.
The control loses whole-plane polynomiality and constant source units; it
is not called a Keller source on all of A2.

### 6.3. Previous full-normalizer polynomial control

Use the exact family from the preceding packet:

    p=x+x^(n+1)y,     P=p^n, Q=y,      n>=2,
    x=t^-1, y=t^n(tz-1), p=z.

It is a dominant quasi-finite map with a full normalization and one missing
line. It has finite Gaussian MASS for every positive lambda. For the unpowered
map (p,y), integration in y gives a constant multiple of

    integral_0^infinity r/(1+r^(2n+2))
                   exp[-lambda*r^2/(1+r^(2n+2))]dr,

which converges. The scalar bound s^(2n)>=s^2/2-C then proves the same for
(p^n,y). The source really is the whole polynomial plane.

For its missing chart, a=1 and H_0(z)=(z^n,0). Formula (14) becomes

    lim T^-2 (local forward energy)
      = pi*n^2 integral_K |z|^(2n-2) exp(-lambda|z|^(2n)) d^2z >0.

Thus finite mass plus polynomial source and polynomial derivatives does NOT
supply the subquadratic estimate (18). No unknown extra boundary component
is needed for this falsification.

The cofactor normalizer theorem still holds, as it should. The element p is
integral (p^n=P), and C_lambda(p) is finite. However the unweighted target
energy (2), extended rationally to this non-Keller control, is INFINITE:

    D_P p=1/(n p^(n-1)),   D_Q p=0.

Near x=0, p~x and the squared transverse pole is not integrable for n>=2.
Its failure is on the retained affine source. The constant-Jacobian premise
is exactly what identifies cofactor energy with the polynomial inverse-frame
energy without this affine weight mismatch. This example must not be cited
as satisfying that premise.

### 6.4. Ramification and zero-coefficient mutations

The normalizer proof includes e=1 omissions. A missing pole still gives
(11). For f=t^k with k>0, the transverse exponent is 2k-1; it is integrable.
For k=0 the derivative vanishes, rather than contributing a fictitious
logarithmic divergence. The checker deliberately tests these edge cases.
At singular closed normalization points, the proof uses (7)--(9), not a
claim that generic divisor charts alone ensure sufficiency.

## 7. The attempted closure and its first unsupported bridge

Return to the UNRESTRICTED KELLER source S=C[x,y], j=kappa in C*.
The missing-boundary law is positive and unconditional: nonfiniteness would
force the lower bound (17). The desired contradiction would follow from

    integral_(||source||<=T) ||DF||^2 exp(-lambda||F||^2)dV=o(T^2).  (20)

No argument in this packet proves (20) from j=kappa. In particular:

1. The Gaussian mass identity
   integral exp(-lambda||F||^2)dV=mu*pi^2/(|kappa|^2 lambda^2)
   contains no factor ||DF||^2. It does not supply uniform integrability of
   that factor. The whole-plane example in Section 6.3 already kills the
   inference from polynomiality and finite mass alone.
2. The valid subharmonic cutoff estimate (9) bounds derivatives of a function
   whose inverse-sheet values are already polynomially bounded on the target.
   Applying that hypothesis to x or y is precisely an integrality input.
   It would be circular to use the conclusion of Theorem 1 to justify it.
3. The planar reciprocity (3) changes the representation of the energy but
   does not bound it. The Laurent example satisfies the identity exactly
   and still has infinite coordinate energy.
4. Finite energy of integral functions does not make its algebra A invariant
   under D_P,D_Q. Section 6.2 shows the first derivative-domain jump explicitly.

Thus the new positive escape law is not an upper law, and the energy criterion
on Keller pairs is inverse-strength. Neither is claimed as a JC2 solution.
No further lane, queue, or abstract energy framework is proposed on this basis.

## 8. Conditional terminal suffix and all four identities

If (20) were proved for the original Keller pair, (17) would make F finite.
Equivalently, a proof of finite total energy would put x,y in A by Theorem 1,
hence S=A. The original map is then finite etale. Its connected complex source
is a finite covering of simply connected C2, so mu=1. Normality of R yields
A=R and therefore S=R.

There would consequently be g1,g2 in C[u,v] with

    g1(P,Q)=x,       g2(P,Q)=y.

Substitute these equalities into P,Q. Algebraic independence of P,Q makes
C[u,v] -> S injective, so separately

    P(g1(u,v),g2(u,v))=u,
    Q(g1(u,v),g2(u,v))=v.

This suffix is conditional. No inverse coordinates for an unrestricted
Keller pair are constructed without the missing estimate.

## 9. Evidence, attribution, and publication boundaries

Repository reads used the GitHub connector and current main at the stated
base. AGENTS.md, PLAN.md, and the source/safety contract were retained; the
required target and methods were already available in the conversation and
no intervening change to them was used. This attempt did not reopen or
reclassify old route nodes.

Closest read evidence:

* research/experiments/source-first/gaussian-moment-integrality-20261004/result.md:
  high-power positive integrability, finite zeroth-order carrier and the
  unresolved coordinate-moment premise. Those are inherited, not new here.
* research/experiments/source-first/full-normalizer-moment-control-20261004/result.md:
  the whole-plane control used in Section 6.3; the map and normalization are
  not claimed as new. This packet adds the first-order energy calculation.
* docs/finite-boundary-carrier.md: normalization, missing sheets, and the
  distinction between regular source derivations and a stable finite lattice.
* research/jobs/B0/sol-global-dmodule-20261002/sol-20261002-synthesis.md:
  trace/duality thresholds do not prove their own source-extension premise.
* research/autonomous-20260922/danielewski-bracket/proof.md: a proposed
  shortcut through exact symplectic affine extensions was abandoned after
  its explicit two-plane-chart control was read. No contradictory extension
  rigidity statement is used above.
* docs/control-normalization.md: the explicit three-dimensional polynomial
  control; its determinant, origin matrix and collisions are recomputed.

At the initial read, duplicate screens for Dirichlet, Sobolev, adjugate and
plurisubharmonic terminology found no matching first-order normalizer/escape
law. The final refresh DID find the forward regularity overlap described
above, which is preserved rather than silently ignored. This is a
limited repository screen, not a novelty certification. Elementary root
bounds, the area formula, subharmonicity, finite normalization and normal
height-one detection are standard mathematics; the supplied arguments state
exactly how they are used. External discovery searches were exploratory;
no unverified contemporary claim is a premise of either theorem.

After reconciliation, the genuinely added claims are the CONVERSE in (5),
the extension of (5) to non-Keller cofactor energy, and the local positive
asymptotic (14), with the precise scope of (17). The forward Keller claim,
its positive-root-trace proof and the derivative-domain warning overlap
with the concurrent packet and are credited there. Its recorded independent
PASS does not review the added claims of this packet. Independent
reconstruction, a formal kernel and repository-wide CI have NOT run. The
script provides exact finite controls only, not a proof of the analytic
statements. Only this focused research subtree is prepared for publication;
no shared mathematical acceptance or strategy file is changed.
