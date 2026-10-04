# Exact Keller automorphisms can lose Gaussian mass in a compact-open limit

2026-10-05. **AUTHOR PROOF; independent mathematical review NOT RUN.**
Read base: `16e62513c4cccd5d903b1fb7259afa1c739ab0f4`, `itpplasma/jc2`.
This packet attempts the missing upper estimate in
`research/experiments/source-first/dirichlet-escape-20261004/result.md`.
It does NOT prove JC2, disprove JC2, or change mathematical acceptance.
No shared strategy, queue, instructions, or proof graph is edited.

## 0. Result and exact scope

The preceding packet proves a positive quadratic energy contribution from a
missing divisor. To finish its argument for a fixed polynomial Keller map F,
one still needs J_lambda(F;T)=o(T^2). This packet first executes the direct
slicing estimate; it gives O(T^2), not the required strict improvement.

The next proposed bridge was compactness: exact constant Jacobian, the whole
plane source, normalized local data, finite Gaussian mass, and a locally
convergent family might supply uniform tails and allow the needed global
integration/limit argument. The theorem below disproves that bridge on a
family consisting ENTIRELY of polynomial automorphisms of the original plane.
It is not another non-Keller polynomial control or a punctured source.

For every prescribed finite jet order K, choose an integer m>K, m>=2. For
any real 0<s<1 put

    H(z,w) = (s w, s z+w^m),       L(z,w)=(s w,s z),
    F_n = H^(-n) composed with L^n,                 n=1,2,... .       (1)

All of these maps have the following simultaneous properties.

**Theorem.**

1. F_n is a polynomial automorphism C^2 -> C^2, det DF_n=1, and
   F_n(z,w)=(z,w)+O(||(z,w)||^m). Its inverse is
   I_n=L^(-n) composed with H^n. Both inverse compositions hold exactly.
   Its polynomial degree is d_n=m^n and its field degree is one.
2. F_n converges uniformly on every compact subset of C^2, with every
   derivative, to an injective entire holomorphic map G with det DG=1.
   Its image is a proper open subset Omega of C^2, with a nonempty open
   complement. G is NOT polynomial. It has the same prescribed identity jet.
3. For every lambda>0 and every target center c, each polynomial member has

       integral_C2 exp(-lambda ||F_n-c||^2) dV = pi^2/lambda^2.       (2)

   Nevertheless a strictly positive amount of this mass escapes to SOURCE
   infinity in the compact-open limit:

       lim_(T->infinity) lim_(n->infinity)
          integral_(||z||>T) exp(-lambda||F_n-c||^2)dV
        = integral_(C2\Omega) exp(-lambda||u-c||^2)dV(u) > 0.        (3)

   The limits in the opposite order give zero. At c=0 the right side is at
   least (pi^2/512) exp(-169 lambda/16).
4. Let J_lambda(F;T) be the ordinary forward-Jacobian energy from the
   preceding packet. Each J_lambda(F_n;infinity) is finite, but

       J_lambda(F_n;infinity)
          >= pi^2 s^(-2n) d_n d_n! / lambda^(d_n+1).                (4)

   There is also a constant a_lambda>0, depending on this fixed family,
   such that

       liminf_(T->infinity) J_lambda(G;T)/T^2 >= a_lambda,
       liminf_(T->infinity) sup_n J_lambda(F_n;T)/T^2 >= a_lambda.   (5)

   In contrast, for each FIXED n, J_lambda(F_n;T)/T^2 tends to zero.
5. Even a finite-order entire-growth assumption does not repair the limit:

       log(2+sup_(||z||<=R)||G(z)||) <= C(1+R)^rho,
       rho=log(m)/log(1/s).                                       (6)

   Choosing s=m^(-k) gives rho=1/k, as small as desired while retaining
   any prescribed finite identity jet by choosing m large enough.

The construction of an entire volume-preserving map onto a proper domain is
classical Fatou--Bieberbach mathematics, not a new counterexample claimed by
this author. Sections 2--3 reconstruct the particular family without relying
on a black-box basin theorem. The added application here is the combination
of (3)--(5) with the repository's proposed Gaussian/energy upper-law argument,
including exact finite-jet normalization and actual polynomial Keller members.
Historical priority for these quantitative observations has not been assessed.

**Quantifier boundary:** (5) disproves a UNIFORM subquadratic estimate over
this unbounded-degree, compact-open convergent family. It does NOT disprove
the pointwise subquadratic assertion for a fixed polynomial Keller map. Nor
does it refute a bound genuinely depending on the full polynomial degree,
a bounded-degree algebraic degeneration theorem, or a theorem using a lawful
nonlinear coordinate normalization not provided by a finite jet.

## 1. The direct polynomial estimate stops exactly at quadratic growth

For arbitrary polynomials P,Q in C[x,y], not necessarily Keller, define

    J_lambda(F;T)= integral_(||(x,y)||<=T)
       (|P_x|^2+|P_y|^2+|Q_x|^2+|Q_y|^2)
       exp(-lambda(|P|^2+|Q|^2)) dV.                              (7)

For a nonconstant one-variable polynomial p of degree d, the area formula
on its d generic inverse sheets gives

    integral_C |p'(z)|^2 exp(-lambda|p(z)|^2)d^2z = d*pi/lambda.   (8)

For a constant polynomial, the integral is zero. Critical values have measure
zero; no division is made at a critical point in the source definition.

Enlarge the source ball in (7) to {|x|,|y|<=T}. For the P_x term drop the
factor exp(-lambda|Q|^2)<=1, integrate over the entire x-line, and use (8).
Every specialization has degree at most deg_x P. Integrating y over its disk
therefore gives (pi^2/lambda) deg_x(P) T^2. The other three terms give

    J_lambda(F;T) <= (pi^2/lambda) T^2
       [deg_x P+deg_y P+deg_x Q+deg_y Q].                         (9)

Set a constant or zero polynomial's partial degrees to zero for this formula.
Translation of either target component does not change the bound. There is no
Keller hypothesis in this calculation. The result matches the scale of the
previous positive escape lower bound and does not contradict it. In particular,
turning O(T^2) into o(T^2) requires new information, not a sharper wording of
(8) or an interchange of a limit with an integral.

## 2. Exact polynomial family and both inverse compositions

The inverse generators in (1) are explicit:

    H^(-1)(z,w) = (w/s-z^m/s^(m+1), z/s),
    L^(-1)(z,w) = (w/s,z/s).                                     (10)

Substitution proves H H^(-1)=H^(-1) H=id and the two corresponding identities
for L. Consequently

    I_n F_n = L^(-n) H^n H^(-n) L^n = id,
    F_n I_n = H^(-n) L^n L^(-n) H^n = id.                       (11)

Thus both source and target coordinate compositions have been proved for
every n, not merely a formal or one-sided inverse. The generators have

    det DH=det DL=-s^2.

Their determinants cancel in (1), so det DF_n=1. At zero, DH(0)=L and
DF_n(0)=L^(-n)L^n=id. More strongly, H=L+O(degree m) and its inverse has
no terms of degrees 2,...,m-1. This property is closed under composition
with the stated linear part, giving the entire (m-1)-jet identity in (1).

The second component of H^n has highest term w^(m^n), with coefficient one;
the first component has degree m^(n-1). This follows inductively from
H_2=s z+w^m. The analogous leading-term induction for H^(-n), whose first
component has degree m and second degree one, gives degree m^n. Composing
with an invertible linear map changes neither degree. The polynomial degree
is therefore d_n=m^n; the field degree remains one by (11).

## 3. Compact-open convergence, with no hidden source deletion

Let Omega be the basin of zero for H:

    Omega={v in C^2 : H^j(v) -> 0 as j->infinity}.                (12)

Choose r>0 so small that, with q=s+r^(m-1),

    q<1,              q^m<s.

For ||v||<=r,

    ||H(v)|| <= s||v||+||v||^m <= q||v||.

The basin is the increasing union of H^(-N)(B_r); it is open and connected.
On B_r put Psi_n=L^(-n) H^n. The difference of consecutive terms is

    Psi_(n+1)-Psi_n = L^(-n-1) (0, (H^n_2)^m).

Since L is s times a unitary swap, ||L^(-n-1)||=s^(-n-1). Hence

    ||Psi_(n+1)(v)-Psi_n(v)||
      <= (||v||^m/s) (q^m/s)^n.                                 (13)

This is a convergent geometric series, uniformly on a smaller closed ball.
Every compact subset of Omega eventually enters B_r uniformly, so the same
argument gives compact-open convergence on Omega to a holomorphic Psi.
Holomorphic compact convergence gives derivative convergence by Cauchy's
formula. In particular det DPsi=1, Psi(0)=0, and DPsi(0)=id. The limit obeys

    Psi H = L Psi.                                              (14)

It is locally invertible at zero. It is globally injective on Omega: if
Psi(v)=Psi(v'), iterate both points until they lie in a small neighborhood
where Psi is injective, apply (14), and use injectivity of H^N. It is onto
C^2: for any u, choose N such that L^N u lies in the image of that local
neighborhood; pulling the corresponding point back by H^(-N) gives its
preimage. Thus Psi:Omega -> C^2 is a biholomorphism. Write G=Psi^(-1).
This construction does not identify Omega with the original polynomial
source. The original source of each F_n and of G remains all of C^2;
Omega is the image of the limiting map only.

The inverses F_n=Psi_n^(-1) converge locally near zero to G. One explicit
justification is to shrink the ball until DPsi_n is uniformly close to the
identity (use (13) and Cauchy estimates). All Psi_n then have inverses on one
fixed smaller ball, and the inverse functions converge there. For arbitrary
compact sets in the original source, use the exact identity

    F_(n+N) = H^(-N) F_n L^N.                                   (15)

Choose N to put the compact set inside the preceding small ball after L^N.
Equation (15) propagates convergence to it. Thus F_n -> G on the ENTIRE
original C^2, including convergence of every derivative. In particular

    det DG=1,              H G=G L.                            (16)

The image is proper. The open escaping region

    V+ = {(z,w): |w|>max(2,|z|)}

is forward invariant: the new second coordinate has modulus at least
|w|^m-s|z| > |w|(|w|^(m-1)-s) > |w|, and it dominates the new first
coordinate s w. Orbits there escape to infinity. Thus V+ misses Omega.
In particular the ball of radius 1/4 about (0,3) lies in V+.

The limit G cannot be polynomial, without invoking an inverse theorem.
If its two nonconstant components had polynomial degrees d_1,d_2, the
first equation G_1(Lv)=s G_2(v) in (16) would give d_1=d_2=d>=1. The
second equation G_2(Lv)=s G_1(v)+G_2(v)^m would then equate degree d
with degree md>d, an impossibility. This is precisely the lost hypothesis
at the limit. There is no noninvertible POLYNOMIAL Keller map in this family.

For finite-order precision, (10) implies

    log(2+||H^(-N)(v)||) <= m^N [C_s+log(2+||v||)].               (17)

For ||z||<=R choose N of size log R/log(1/s) so that L^N z is in a fixed
small ball. The identity G(z)=H^(-N)G(L^N z), with G bounded on that ball,
proves (6). Both arbitrarily small positive order and any finite prescribed
identity jet can be retained simultaneously by choosing m and s=m^(-k).
Finite entire order is not polynomial growth; this distinction is essential.

## 4. Exact Gaussian mass escape on genuine polynomial Keller sources

For every polynomial member (11), det DF_n=1 also means that the REAL
Jacobian is one. Changing variables by its global inverse gives (2), for
any lambda>0 and any c. No asymptotic degree is substituted for the field
degree one in this identity.

Changing variables by the biholomorphism G:C^2 -> Omega instead gives

    M_lambda,c(G):=integral_C2 exp(-lambda||G-c||^2)dV
       = integral_Omega exp(-lambda||u-c||^2)dV(u)
       < pi^2/lambda^2.                                         (18)

The strict inequality follows because V+ contains a nonempty open ball.
On each fixed source ball the integrands for F_n converge uniformly to
that for G, and are bounded by one. Subtract these convergent compact
integrals from (2), then let the source radius tend to infinity. This is
exactly (3). For every fixed n the tail tends to zero since (2) is finite,
which gives the opposite order of limits.

At c=0, the escaping ball has real four-volume pi^2/512, and the target
norm there is at most 13/4. Thus the lost mass is at least

    (pi^2/512) exp(-169 lambda/16).                              (19)

This is an explicit positive lower bound, not a numerical estimate of the
basin or an assumption that its boundary is smooth.

The limiting potential phi=||G||^2 is strictly plurisubharmonic everywhere,
its complex Hessian is DG^*DG with determinant one, and the pulled-back
Euclidean metric is flat. Its Gaussian mass is finite. These are the same
local analytic features often used in the proposed upper estimate. They
do NOT force properness, finite Dirichlet energy, or subquadratic growth.

However the exact full-plane mass formula of an actual polynomial Keller
map is NOT retained by G: (18) gives its precise deficit. No generic
algebraic field degree or finite algebraic normalization is asserted for G.
One cannot combine G's whole analytic source with the exact mass or finite
normalization of a different control and call that a Keller counterexample.

## 5. Factorial divergence of total derivative energy

Because the matrices have size two and determinant one,

    ||DF_n(I_n(u))||_F^2 = ||DI_n(u)||_F^2.

Therefore changing variables gives an EXACT finite expression for the total
energy of each polynomial member:

    J_lambda(F_n;infinity)
       = integral_C2 ||DI_n(u)||_F^2 exp(-lambda||u||^2)dV(u).     (20)

Write I_(n,i)(u)=sum_alpha c_(i,alpha) u^alpha. Orthogonality of distinct
holomorphic monomials in the Gaussian measure and elementary radial
integration give

    integral_C2 |u^alpha|^2 exp(-lambda||u||^2)dV
       = pi^2 alpha! / lambda^(|alpha|+2).

Consequently (20) is

    pi^2 sum_(i=1,2) sum_(alpha!=0)
       |c_(i,alpha)|^2 |alpha| alpha! / lambda^(|alpha|+1).       (21)

The coefficient of w^d in the second component of H^n is one, where d=m^n.
Applying L^(-n) swaps components when n is odd and scales both by s^(-n).
Thus one component of I_n has the monomial s^(-n) w^d. Its positive term
in (21) proves (4); no cancellation of other monomials is possible.
For fixed lambda this lower bound tends to infinity factorially in d.

For m=2, s=1/4 and lambda=1 the exact energies divided by pi^2 begin

    n=1: 66,
    n=2: 25030,
    n=3: 5368321111/4.

All maps are nevertheless invertible and have exactly the same scalar
Gaussian mass. Formula (21), not floating-point quadrature, supplies these
values. These numbers illustrate the family theorem, not a finite proof of it.

## 6. The uniform subquadratic estimate fails, not just a total-energy bound

Factorial total energy alone would not disprove a uniform bound at the
critical source-radius scale. The following capacity/Poincare argument does.
It does not assume a regular, algebraic, or codimension-two basin boundary.

Choose a bounded connected Euclidean ball B in the TARGET that meets both
Omega and V+ in positive volume. Let chi:C^2 -> [0,1] be smooth, equal to
one on the unit ball and zero outside the radius-two ball. For T>0 define

    v_T(u) = chi(Psi(u)/T),          u in Omega,
             0,                    u outside Omega.             (22)

The support is contained in G(closed B_(2T)), a compact subset of Omega.
Thus extension by zero is smooth; there is no boundary trace assumption.
On B, v_T converges boundedly almost everywhere to the indicator of Omega.
Its variance therefore tends to

    nu_B = |Omega intersect B| (1-|Omega intersect B|/|B|) > 0.    (23)

The elementary Poincare inequality on B gives, for large T, a fixed positive
lower bound on integral_B |grad v_T|^2. On the other hand, the chain rule and
||D_R Psi||_F^2=2||D_C Psi||_F^2 bound that integral by

    (2 C_chi^2/T^2)
      integral_(Omega intersect B, ||Psi||<=2T) ||D_C Psi||_F^2.

Use u=G(z), det DG=1, and the two-by-two adjugate identity. On bounded B
the Gaussian target weight has a positive lower bound. The last expression
is at most

    (C_(B,chi,lambda)/T^2) J_lambda(G;2T).                      (24)

Equations (23)--(24) prove the first assertion of (5), with a strictly
positive constant. In particular the limit's total energy is infinite.
Every fixed truncated energy is finite, since G is entire and the source
ball is compact.

For each fixed T, compact-open derivative convergence gives

    lim_n J_lambda(F_n;T)=J_lambda(G;T).

Taking the supremum in n then the lower limit in T proves the second
assertion of (5). Yet for each fixed n, (20) is finite and so
J_lambda(F_n;T)/T^2 -> 0. This is the exact failed uniform quantifier.

The same reasoning works for a translated target Gaussian. It also applies
to any injective entire determinant-one map whose proper image and its
complement meet one ball in positive volume. No such map is represented
as a polynomial Keller counterexample here.

## 7. Attempted closure and the remaining unsupported statement

The attempted proof chain was

    local source convergence + fixed finite jets + exact Keller identity
    + equal Gaussian masses + positive analytic structure
       => no loss of mass / uniform first-order control
       => subquadratic energy
       => no missing divisor.

The first arrow is FALSE at exactly the family-level hypotheses displayed:
(1)--(3) and (5) supply the counterexample, with actual polynomial Keller maps
and both polynomial inverse compositions at EVERY finite n. Even any fixed
finite identity jet does not rescue that arrow. Replacing it by an invocation
of finite order for the entire limit also fails by (6).

The pointwise fixed-map implication that would finish the earlier packet is
still not proved:

    P,Q in C[x,y], {P,Q}=kappa != 0
       => J_lambda((P,Q);T)=o(T^2).                              (25)

This packet does not refute (25). All polynomial members satisfy it. It does
not exclude an argument exploiting exact algebraic degree or a genuine
source-specific estimate. Its practical mathematical conclusion is to reject
compact-open/finite-jet/mass-boundedness as the claimed source of that estimate,
not to install a new architecture or another mandatory equivalent criterion.

A useful distinction is bounded-degree homothety. For a fixed normalized
Keller map F with F(0)=0 and DF(0)=id, the polynomial family

    F_t(z)=t^(-1)F(tz),      F_0(z)=z

has a fixed degree bound and field degree mu for t!=0. Its constant-Jacobian
area formula and compact convergence give the exact conditional mass loss

    lim_(R->infinity) lim_(t->0, t!=0)
       integral_(||z||>R) exp(-lambda||F_t||^2)dV
       = (mu-1) pi^2/lambda^2.                                 (26)

This follows by subtracting the compact integral from the total mu*pi^2/
lambda^2. Proving tightness for THIS family would force mu=1. That tightness
is not supplied here, and (26) is not being advertised as a new producer or
as progress merely because it restates the degree obstruction. The explicit
family (1) has unbounded degree and does not refute a separately proved
bounded-degree tightness theorem. Conversely the generic slicing estimate
(9) only gives a quadratic bound even at fixed degree.

If (25) were proved, the preceding escape theorem would make F finite. An
actual Keller map would then be finite etale of degree one, giving R=S.
Writing x=g1(P,Q), y=g2(P,Q) gives the two source compositions; algebraic
independence gives P(g1(u,v),g2(u,v))=u and Q(g1(u,v),g2(u,v))=v separately.
This paragraph is a CONDITIONAL suffix. No unrestricted inverse coordinates
are constructed by the present packet.

## 8. Provenance, comparisons, and checks

Required current repository instructions and the actual source contract were
read. Relevant prior evidence at the read base is:

- `research/experiments/source-first/dirichlet-escape-20261004/result.md`:
  the original-source energy definition, local positive escape law, and the
  pointwise upper estimate left unproved. That author packet is not silently
  promoted by using it as motivation. The family proof above is independent
  of its local-divisor argument.
- `research/experiments/source-first/gaussian-first-second-derivatives-20261004/result.md`:
  first-order regularity, a second-order domain obstruction, and conservative
  punctured controls. The present control is different: actual whole-plane
  polynomial automorphisms, constant determinants, and constant masses occur
  at every stage; escape occurs only in a degree-unbounded analytic limit.
- `research/experiments/source-first/full-normalizer-moment-control-20261004/result.md`:
  the earlier whole-plane family has nonconstant Jacobian and retained critical
  curves. None of those defects is used to disqualify a finite member of (1).
- `docs/agent/mathematical-contract.md` and `docs/agent/repo-safety.md`:
  field degree versus polynomial degree, carrier transfer, frozen author
  evidence versus independent review, and safe additive publication.

Focused repository searches included Dirichlet/coarea, Monge--Ampere, Fatou,
Bieberbach-related references, and basin/Jacobian. The retrieved Fatou hits
were a different parabolic-basin argument, Gaussian Fatou lemmas, and the
Fornæss--Sibony bibliographic entry in the stored Favre--Jonsson text. This
is a limited duplicate screen, not proof of repository-wide or global novelty.

Primary bibliographic provenance checked online:

* J. E. Fornæss and N. Sibony, "Complex Hénon mappings in C^2 and
  Fatou--Bieberbach domains", Duke Math. J. 65 (1992), 345--380,
  DOI 10.1215/S0012-7094-92-06515-X.
* The references in Hubbard--Oberste-Vorth, "Hénon mappings in the complex
  domain I: the global topology of dynamical space", Publ. Math. IHES 79
  (1994), 5--46, DOI 10.1007/BF02698886, explicitly credit Bieberbach's 1933
  example of an injective volume-preserving entire map onto a proper subset.

The bibliographic records/accessible snippets were checked, not a complete
independent audit of either paper. No new PDF or external theorem proof is
needed by Sections 2--3: the elementary inverse, contraction limit, basin
identification, determinant, and nonpolynomiality arguments are supplied in
full above. The historical construction is not claimed as a new discovery.

`verify.py` was run and returned PASS for 284 exact checks. It tests the
m=2 symbolic generator formulas; twelve family samples with m=2,3,4;
polynomial degrees, finite identity jets, constant Jacobians; both full
inverse compositions; two independent Gaussian-energy coefficient formulas;
the factorial lower term; explicit contraction/escaping-ball constants;
and a deliberately wrong normalization. The recorded scalar energies use
exact rationals, not numerical quadrature. The infinite convergence, mass
loss, growth estimate, and Poincare argument are written proofs, NOT results
inferred from those samples. No independent mathematical reviewer, formal
kernel, or full repository CI ran. Only this isolated packet is published.
