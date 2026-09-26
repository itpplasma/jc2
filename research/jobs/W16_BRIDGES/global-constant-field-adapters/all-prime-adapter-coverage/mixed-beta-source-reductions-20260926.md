# Two source-faithful mixed-beta reductions for the ramified W16 frontier

26 September 2026. AUTHOR PROOFS; fresh independent Luna review is required.
Consumer: W16_SCOPE_ASSEMBLY. Existing owner: W16_BRIDGES /
global-constant-field-adapters / all-prime-adapter-coverage.
Read base: 67bf904b89c94de760bbe61871a4eab73056298f. Concurrent refresh:
e1f16a1a63a7928f02d73c31127039eb6d095cb0. No parent theorem is promoted.

This packet supplies an unbounded mixed-beta family exclusion and an
all-degree, same-source entrance to the q=1 coefficient consumer. It does
not exclude every ramified chart, force e=2, or eliminate the remaining
coprime nondividing / higher-delay systems. The method extends the exact
Laurent-leading argument of the reviewed q=2 even-tail packet; no claim of
priority over the key-polynomial / plane-valuation literature is made.

## 1. Carrier and a residue identity

Work over C with one actual polynomial source S=C[x,y]. An admitted chart
has, in the cover field C(u,c),

    x=u^(-q),
    y=u^(q+e)*(c-beta(1/u)),             q,e >= 1.       (1)

Write n=q+e, beta(w)=sum beta_j*w^j, and

    I = {F in S : F(u^(-q),u^n*(c-beta(1/u))) in C[u,c]}.

Every source polynomial pulls back to a finite Laurent polynomial in u
with coefficients in C[c]. Therefore membership in I is exactly
nonnegative u-adic order, with c transcendental, not specialized.
The source field remains C(x,y); it is not identified with the cover.
For an actual Keller pair P,Q the assumptions used below are P,Q in I
and J_(x,y)(P,Q)=kappa != 0. All statements concern these same elements.

The polynomial 1-form x dy-kappa^(-1)P dQ is closed and hence exact on
A2 in characteristic zero (integrate its polynomial coefficients).
In the chart, P dQ is regular and the differential of a Laurent polynomial
has zero du/u residue. But

    Res_(u=0)(x dy) = -q*beta_e.

Consequently beta_e=0. This proves the needed residue condition directly;
it is not an additional selection hypothesis. The chart determinant is
J_(u,c)(x,y)=-q*u^(e-1), independent of beta.

## 2. A simple source pole removes the q>1 membership gap

### Theorem A: arbitrary mixed beta with deg(beta)=q+e+1

Assume beta has exact degree n+1 and leading coefficient lambda != 0.
Thus y=-lambda/u+O(1): the source polynomial y has pole order ONE.
There exist a polynomial f in C[s], constants a_1,...,a_e, and source
coordinates

    s=y,       t=x-f(y),       v=1/s,
    Cstar=s^(e+1)*t-sum_(j=1..e) a_j*s^(e+1-j)          (2)

such that Cstar is regular in the original chart, its residue at u=0 is
an affine polynomial in c with nonzero slope, and

    t=sum_(j=1..e) a_j*v^j + v^(e+1)*Cstar.             (3)

Most importantly, the equality of whole source intersections is

    S intersect C[u,c] = S intersect C[v,Cstar].        (4)

Here both intersections mean the displayed embeddings of the same S into
its indicated overfields. The second chart is in the SOURCE field itself.
The equality is not an identification of the two ambient polynomial rings.
The source-coordinate Jacobian is J_(x,y)(s,t)=-1, and

    a_1=q*beta_e.                                      (5)

For an actual Keller pair a_1=0. Hence every admitted simple-pole chart
re-expresses that unchanged pair in a q_new=1 chart with e_new=e and
beta_new(w)=-sum a_j*w^(e+1-j). This is an exact membership reduction,
not an assertion that arbitrary chart degrees or delays are invariant.

### Proof: construction, including all-order membership

The parameter v=1/y has u-order one and leading term -u/lambda. Formal
inversion gives u=u(v,c) over C(c), with leading term -lambda*v.
At fixed v (equivalently fixed y), implicit differentiation of (1) gives

    du/dc = -u^n/y_u,
    (partial x/partial c)|v = q*u^(e-1)/y_u
                           = (q/lambda)*u^(e+1)+O(u^(e+2)).

Therefore the Laurent coefficients of x(v,c) at every exponent <=e are
constant in c. Its coefficient at exponent e+1 is affine in c with slope

    q*(-1)^(e+1)*lambda^e != 0.                        (6)

Choose f(s) to be the nonpositive-power Laurent part of x(v,c), with
v^(-1)=s. These coefficients are constant, so f is an honest source
polynomial of degree q, not a formal change of source. Then t=x-f(y)
has positive v-order. Let a_j be its coefficients at v^j for 1<=j<=e.
Formula (2) now gives a rational function in the source field which is
actually a SOURCE POLYNOMIAL. Its u-order is zero and its residue has
slope (6). Since source polynomials have finite Laurent pullbacks,
Cstar belongs to C[u,c]. Identity (3) is exact by definition, not truncated.
Also C(s,t)=C(v,Cstar), with the inverse furnished by (3).

For any F in S, substitution of s=v^(-1) and (3) writes F as a finite
Laurent polynomial sum_k v^k F_k(Cstar), F_k in C[Cstar]. If k0 is its
least nonzero index, F_k0 evaluated at the residue of Cstar is a nonzero
polynomial in the transcendental c: a nonzero polynomial cannot vanish
identically on a nonconstant affine polynomial. Thus its original u-order
is exactly k0. This proves (4) for EVERY finite source polynomial without
an output-degree cutoff or a finite-Jacobian-prefix extrapolation.

Finally x dy=(t+f(s))ds. The term f(s)ds is exact, and ds=-v^(-2)dv,
so its residue is -a_1. Comparing with -q*beta_e gives (5). QED.

The new chart need not be a polynomial change of the OLD cover coordinates.
That claim is neither made nor needed. The polynomial source change,
transcendental residue, exact field inverse and equality (4) are the
specific adapters used by the coefficient consumer. R=C[P,Q] is unchanged
as an embedded ring; only the source coordinates used to express it change.

### Corollary A2: the entire e=2 simple-pole family enters the selected cell

For e=2 and an actual Keller pair, (3) becomes

    s=v^(-1),        t=a_2*v^2+v^3*Cstar.

If a_2=0, a source polynomial sum c_ij*s^i*t^j is regular exactly when
3j-i>=0 for every nonzero term: distinct j have distinct Cstar powers.
Every nonconstant term then has j>=1. Thus I is contained in C+tS.
For P=p0+tU and Q=q0+tV, their Jacobian is divisible by t, contradicting
nonzero constant Jacobian. This excludes the a_2=0 case at all degrees.

If a_2!=0, put t_new=-t/a_2 and c_new=-Cstar/a_2. The unchanged source pair
then satisfies exact membership in

    s=v^(-1),    t_new=v^3*c_new-v^2,
    c_new=s^3*t_new+s.                                 (7)

This is precisely the q=1,n=3,beta=s source/chart intersection used by the
selected W16 coefficient theorems. Its common-leading profile and delay
must be recomputed in (s,t_new). In particular, this result DOES NOT force
delta=1 or transfer an old value of delta through the coordinate change.
The existing ten-row exclusion applies only if its full new-frame
hypotheses hold; higher delay remains open.

More generally, if all a_j vanish in Theorem A, the same monomial proof
with (e+1)j-i excludes the pair. For e=1 the Keller residue already gives
this, recovering an all-q simple-pole exclusion at that auxiliary scope.

## 3. Explicit ramified q=3,e=2 mixed-beta bridge

After removing the beta_5 source-translation term and imposing beta_2=0,
the exact degree-six family is

    beta(w)=A*w+B*w^3+C*w^4+T*w^6,       T != 0,
    y=-T/u-C*u-B*u^2-A*u^4+c*u^5.

A,B,C are arbitrary, including zero. Define the source polynomial coordinate

    H=y^3+T^3*x-3*T*C*y+3*T^2*B,
    alpha=-3*T^3*(A*T+B*C).

Its source Jacobian with y is J(y,H)=-T^3. Direct expansion gives

    H=-3*T*(A*T+B*C)*u^2
      +(3*T^2*c-3*B^2*T-C^3)*u^3+O(u^4).

Set v=1/y and Cstar=y^3*H-alpha*y. All its negative u powers cancel,
and its residue has slope -3*T^5 in c. Exactly,

    H=alpha*v^2+v^3*Cstar.

The proof of (4) therefore applies to the full rings C[y,H]=C[x,y].
If A*T+B*C=0, every regular source function restricts to a constant on
H=0 and its pairwise Jacobian is divisible by H: this entire parameter
stratum is excluded. Otherwise t_new=-H/alpha gives (7). Thus the
whole e=2, q=3 simple-pole mixed family is either excluded or reduced to
the existing selected q=1 system. No numerical coefficient specialization
or degree bound on P,Q occurs in this dichotomy.

## 4. A one-key-polynomial contraction lemma

This lemma is also useful when neither source coordinate has pole order
one. Let an embedded source chart give

    ord_u(x)=-q,     ord_u(y)=-r,       q,r>0,

with nonzero CONSTANT leading coefficients, and put g=gcd(q,r), d=q/g.
Suppose a polynomial H in C[x,y] is monic of y-degree d and has u-order
sigma with a NONCONSTANT AFFINE leading coefficient L(c).

Every source polynomial has a unique finite expansion

    F=sum_(i,k>=0, 0<=j<d) a_ijk*x^i*y^j*H^k,
    a_ijk in C.                                       (8)

This follows by monic division in y; uniqueness follows from the distinct
y-degrees dk+j over C[x]. Its exact valuation is

    ord_u(F)=min_(a_ijk!=0)(-q*i-r*j+sigma*k).           (9)

Indeed, for a fixed weight and k, two pairs (i,j) in 0<=j<d would satisfy
(q/g)(i-i')+(r/g)(j-j')=0. Coprimality forces j=j', then i=i'. The tied
leading coefficient is therefore a nonzero linear combination of DISTINCT
powers L(c)^k with nonzero constant multipliers. Those powers are linearly
independent over C. Hence cancellation at the least order is impossible.

This is where the degree d=q/g and the nonconstant residue are essential.
Dropping them is not licensed by a leading-symbol analogy.

Consequences for the full intersection I are:

* sigma>0: every nonconstant regular term in (8) has k>=1, so I is
  contained in C+H*S. For P=p0+H*U and Q=q0+H*V,

      J(P,Q)=H*(U*J(H,V)+V*J(U,H)+H*J(U,V)).            (10)

  Thus a nonzero constant Jacobian is impossible. No smoothness or
  irreducibility assumption on H=0 is needed; H is a nonunit polynomial.
* sigma=0: (9) permits only i=j=0, and I=C[H].
* sigma<0: (9) permits only i=j=k=0, and I=C.

All three alternatives exclude a Keller pair at this chart scope.

## 5. Uniform high-tail exclusion in EVERY single residue class

Take q>=2, 1<=b<=q, e>=1 and

    beta(w)=w^b*a(w^q),        m=deg(a)>=1,
    p=q+e-b>0, g=gcd(q,p), d=q/g, h=p/g.

The polynomial a is arbitrary, including its lower coefficients and a(0).
Its leading coefficient lambda is nonzero. Assume d>=2 and

    m*(d-1) >= h.                                     (11)

Then no two elements of the actual intersection I have nonzero constant
source Jacobian. In particular an admitted Keller chart in this residue
class must satisfy m*(d-1)<h, unless d=1. This is an unbounded polynomial-
family exclusion, not a census of beta degrees or source degrees.

### Proof with all cancellations retained

Divide a(x)^d by x^h in C[x]:

    a(x)^d=x^h*D(x)+R(x),       deg R<h,
    H=y^d-(-1)^d*D(x).

The source substitution is

    y=u^p*(-a(u^(-q))+u^b*c).

Put tau=d*m-h and sigma=q*(h-m*(d-1))+b. Assumption (11) gives tau>=m>0,
so ord(y)=-g*tau. Since pd=qh, the exact pullback of H is

    (-1)^d*u^(q*h)*R(u^(-q))
    +sum_(j=1..d) binom(d,j)*(-1)^(d-j)
          *u^(q*h+b*j)*a(u^(-q))^(d-j)*c^j.            (12)

The remainder term has order at least q. The j=1 term has order sigma
and leading coefficient d*(-1)^(d-1)*lambda^(d-1)*c. Every j>=2 term
has larger order, by (j-1)*(b+q*m). Under (11), sigma<=b<=q. Therefore
H has exact order sigma and a nonconstant affine leading coefficient.
A constant term can tie it only when sigma=q; the c coefficient never
vanishes. Also gcd(d,tau)=gcd(d,h)=1, so the d in the preceding lemma
is exactly q/gcd(q,g*tau). That lemma proves the exclusion. QED.

More explicitly, equality in (11) gives sigma=b>0 and a curve-contraction
obstruction (10). A strict inequality gives sigma<=0: I=C[H] only if
b=q and m(d-1)=h+1, and I=C otherwise.

For b=q and gcd(q,e)=1 this specializes to

    beta=w^q*a(w^q),    m*(q-1)>=e  =>  exclusion.

In particular, for q>e every nonconstant a in this specific residue class
is excluded. That does not assert that general mixed beta has one residue
class. Other residues, their interactions and the d=1 case remain explicit.
The q=2,e=1 results m=1 / m=2 / m>=3 recover the already-reviewed
curve-contraction / C[H] / C trichotomy; this packet extends the mechanism
to arbitrary ramified e and to other residue classes, including g>1.

## 6. Consumption, safeguards and exact remaining frontier

The ramified-prime selector now has a fresh independent PASS WITH SCOPE in
all-prime-adapter-coverage/review-ramified-selector-20260926/review.md,
read at e1f16a1a63a7928f02d73c31127039eb6d095cb0. Its conclusion is an
actual missing prime with e_chart>=2, NOT q=1, e_chart=2 or simple pole.
Its normalizer/purity argument was also checked against Stacks tag 0BMB:
https://stacks.math.columbia.edu/tag/0BMB (statement read, not a new theorem).

Use the following chain only at the stated scopes:

    actual selected ramified chart
        |-- Theorem B / section 5 predicates -> source contradiction;
        |-- simple source pole -> Theorem A -> same-source q=1 chart;
        |      e=2 -> excluded zero branch OR selected n=3,beta=s system;
        |-- other records -> still open, no promotion.

Here Theorem B refers to the uniform high-tail statement in section 5.
Within the selected system, delta=1 has the existing ten-row consumer,
but remaining delays and the terminal nondividing forms still need an
all-order exclusion. Source degrees and delay must be recomputed after
any source-coordinate change. There is no proof that every selected
ramified record meets either new theorem. A source-wide selector into
these predicates, or a uniform consumer for their complement, remains
necessary. The source count r=1 / r>=2 is not used by these per-prime
results; all other actual prime data remain attached to the same source.

The pure-beta two-ended descent is not assumed in either proof. In
particular, no q=1 recurrence is copied to a Kummer cover, no fractional
power is used as a target shear, and no reciprocal integrality is claimed.

### Existing evidence extended, not duplicated

- research/jobs/W16/q2-general-beta-jacobian-20260925/result.md, with its
  registered independent review: the baseline q=2 even-tail intersection.
- q2-pure-beta-field-transfer/ramified-pure-beta-descent-20260926.md:
  the complementary pure-beta descent and its still-open terminal pair.
- the selected q=1 ten-row graph node: a conditional consumer, not a
  universal chart-selection theorem.

## 7. Executable checks and review contract

check_mixed_beta_source_reductions_20260926.py ran under Python/SymPy
1.14.0 and passed 406 exact assertions. The checker uses rational
coefficients, symbolic c, and explicit Laurent powers; its sparse
simple-pole calculations use Python Fraction arithmetic. It checks the
three valuation cases, nonprimitive slopes, the source determinant,
normal-form sums, seven (q,e) adapters with beta_e=0 and deliberately
mutated beta_e, the exact new-chart inverse, and the symbolic q=3,e=2
bridge. It includes nonconstant-J regular controls and a cancellation
countercontrol when the nonconstant-residue hypothesis is removed.

These finite checks corroborate formulas, not the all-degree proofs or
fresh independent review. No observed source degree cutoff proves
exclusion. A reviewer must reconstruct (4), (9), (12), the source-ring
identity and both e=2 branches. Reject any claimed consumer that drops
the pole-order-one hypothesis, the single-residue predicate, the monic
degree or the nonconstant leading residue. Keep W16 and JC2 OPEN.
