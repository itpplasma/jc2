# Beyond one Puiseux pair: an exact falsifier, polar repair, and resonant-cap exclusion

21 September 2026. AUTHOR-PROOF; independent review PENDING.
Continuation of finite-axis.md, committed at
0887ec9ae998ce1b66a00885c3ed884f0b3b1667. Universal T123/JC2 remain OPEN.

## EXACT TARGET AND FIRST BRIDGE

The root T123 proof, Part II, identifies arbitrary multi-Puiseux branches
as the next local residual. A proposed shortcut would use the one-pair
local-degree/finite-axis formula on the reduced first characteristic pair,
while retaining the actual missing normalization degree. That implication
is false, even for a smooth actual finite source germ with one smooth
critical axis. Sections 1--3 give an infinite polynomial-germ falsifier.

Section 4 supplies the exact replacement for arbitrary discriminant
branches: the local degree is determined by the ramification, the actual
normalized tangential degree, and the Milnor number of the inverse image
of a generic TARGET LINE in the smooth source. This is not the target
branch's Milnor number. Section 5 gives its original-source Euler consumer.
The polar identity is classical; we give the needed proof and source maps.

Finally, Section 6 returns to the valid one-pair category and closes an
infinite resonant cap class: when S=a+b, an actual cap order must divide
a OR b, not merely ab. This is a definite exclusion, not a renamed universal
conjecture or a finite search. The numerical family there satisfies the
older local-degree, canonical and quotient-index tests but has no actual
finite-germ realization. No target curve or Keller map is manufactured.

## 1. An actual two-characteristic finite-germ family

For EVERY odd integer d>=7 and every c in C* define polynomials

    P(s,t) = t^4+4s^3t,
    Q0(s,t) = t^6+6s^3t^3+6s^6,
    Rd(s,t) = t^d+d s^3 t^(d-3)+d(d-4)/2 s^6 t^(d-6),
    Q(s,t) = Q0(s,t)+c Rd(s,t).                          (1)

These exponents are nonnegative; d-6>=1. We claim the germ
F=(P,Q):(C^2,0)->(C^2,0) has all of the following ACTUAL properties:

    local finite surface degree N=24;
    sole critical branch M={s=0}, normal ramification index e=9;
    reduced discriminant parametrized primitively by
        (u,v)=(t^4,t^6+c t^d);
    characteristic exponents (4,6,d), with two gcd drops 4->2->1;
    normalized critical-curve degree f=1;
    retained sheet defect N-e f=15.                     (2)

The coordinate-polynomial degrees of (1) are 4 and d. They are not its
local surface degree N=24. The global map is not a Keller pair: its
Jacobian is not a nonzero constant. We make no claim about a complete
nonproper divisor, global retained plane, T1/T2/T3, or algebraic caps.
This is a local finite-normalization control only.

### 1.1 Critical divisor and index

Differentiation gives the symbolic identity

    J(P,Q) = s^8[-144+6c d(d-4)(d-8)t^(d-6)].           (3)

The bracket is a holomorphic unit at the origin. Thus the critical
divisor of a sufficiently small germ is exactly 8M. On a generic point
of M the map has rank one; its finite normal transverse model therefore
has index e=9. No second local ramification curve is suppressed. There
can be additional critical curves outside the germ; (3) does not say
otherwise and does not supply an everywhere etale polynomial source.

### 1.2 Finiteness and exact degree, without a global resultant inference

The equation P=0 is the union of four distinct lines:

    t=0, and t=lambda s for the three roots lambda^3=-4.

On the first line, Q=6s^6 because d>=7. On each of the other three lines,

    Q = -2s^6 + c C_lambda s^d

for a constant C_lambda; its leading coefficient -2 never vanishes.
Hence the four local intersection numbers with Q=0 are each exactly six.
Additivity of local intersection with the reduced divisor P=0 gives

    I_0(P,Q)=6+3*6=24.                                 (4)

There is no common local component. Thus the ideal (P,Q) has finite
colength, proving the germ finite. Between smooth two-dimensional germs,
the two equations are a regular sequence and the finite map is flat;
its local degree is this colength. Equation (4) therefore proves N=24,
not merely a possible count of roots away from the origin. The argument
holds for every d,c in the quantified family, not by extrapolation from
checker rows.

### 1.3 Primitive normalization and the two characteristic exponents

Restrict (1) to M to get the parametrization in (2). If two sufficiently
small nonzero parameters have the same u coordinate, they differ by a
fourth root of unity zeta. For zeta=-1 the v difference is 2c t^d, nonzero.
For zeta=+i or -i its leading term is 2t^6, which dominates its higher
order term since d>6. Thus no nontrivial zeta identifies nearby nonzero
parameters. The normalization map is primitive: f=1.

The exponents are literally 4 in u, then 6 and the odd d in v. Their gcd
sequence is 4,2,1. Thus the branch has two characteristic levels, not the
single pair (2,3). It is not analytically equivalent to the reduced first
pair: that would preserve the number of characteristic gcd drops. The
local discriminant is exactly this branch, because the entire local
critical divisor is M and the map is finite.

At a nearby smooth point of this discriminant, all primes other than M
are unramified. The weighted missing sheet degree is e f=9. The other
24-9=15 sheets are retained in this local record. This is a sheet degree,
not a claimed number of irreducible retained germs.

## 2. What the family falsifies, and what it does not

Using the reduced first pair (2,3) and the ACTUAL f=1 in the one-pair
formula would give

    e f^2 a b/[f(a+b)-1] = 9*6/4 = 27/2,

instead of the actual integer 24. The analogous finite-axis condition
would demand 4|18 OR 4|27 and would reject the ACTUAL finite germ. Therefore
both proposed first-pair extensions are false under the otherwise genuine
smooth-source/critical-axis/finite-map hypotheses.

The finite-axis theorem itself is not refuted: its literal monomial
reduced-discriminant hypothesis fails. The same is true for the original
local-degree theorem and its one-Puiseux-pair topological extension.
A unique smooth critical axis is not a theorem that the discriminant is
weighted homogeneous.

A further negative control is important. Substituting the NONCOPRIME raw
orders (4,6) into the old expression happens to give 24. That numerical
agreement is not a valid application: gcd(4,6)!=1, and the discriminant
has the additional exponent d. It gives no compact target circle preserving
that branch, so it cannot justify the homogeneous source-coordinate
producer. Agreement on one number is weaker than a source-to-model map.

## 3. The c=0 control exposes the degree that changes

When c=0, the map in (1) has the same local degree N=24, the same critical
axis, and the same index e=9. But its critical-curve map is now

    t -> (t^4,t^6) = (z^2,z^3), z=t^2.

Its degree to the reduced cusp normalization is f=2, not one. The correct
one-pair formula gives

    N=9*2^2*2*3/[2*(2+3)-1]=24.

The missing degree is now e f=18 and the retained defect is six. Neither
of these is 9 or 15. Thus setting c to zero and keeping the original
normalized tangential degree is precisely the forbidden source change.
For c!=0 the higher term separates the previously identified parameters;
the whole map stays finite but the critical-curve normalization degree
changes. This is an exact all-d control, not a conjectural deformation.

## 4. Repair valid for arbitrary branch type: the actual polar identity

**Theorem PL.** Let F:(C^2,0)->(C^2,0) be finite of degree N, with critical
divisor (e-1)M, M smooth and e>=2. The reduced image B=F(M) may have ANY
number of Puiseux pairs. Write m for its multiplicity and f for the degree
of M to its normalization. Choose a generic linear target coordinate
ell and put h=ell composed with F. If mu_line is the Milnor number of the
reduced plane curve h=0 in the SOURCE, then

    N=(e-1)f m-mu_line+1.                              (PL)

This is a classical local polar-intersection formula specialized to the
actual finite map. In particular mu_line is not replaced by the Milnor
number of B, by the number of characteristic pairs, or by a free integer
optimized to make source Euler work.

### 4.1 Check genericity and the source curve

Choose ell so its line is not tangent to B. Then the order of ell along
the normalization of B is m, hence

    I_0(h,M)=f m.                                       (5)

That line meets B only at zero in the germ. Outside M the differential
of F is invertible, so h=0 is smooth away from the origin. It is also
reduced: a repeated component would have dh identically zero along its
generic smooth points, impossible off the finite intersection with M.
A reduced complex plane-curve germ has isolated gradient singularity
(unless already smooth, where its Milnor number is zero). Thus mu_line
is finite. Complete ell to a target linear coordinate pair; write F=(h,g)
in that frame. Its Jacobian differs from the original by a nonzero constant.

### 4.2 The intersection calculation, including nonreduced polars

For any reduced h and g with I_0(h,g) finite, take generic source
coordinates (x,y). Their choice can be made transverse to every branch of
h=0. Let the primitive parametrizations of these branches be gamma_i.
Differentiating h(gamma_i)=0 gives on each branch

    J(h,g)(gamma_i) =
      -[h_y(gamma_i)/x_i'] (g(gamma_i))'.               (6)

The functions have finite orders; genericity and reducedness ensure none
of the denominators or polar restrictions is identically zero. In
characteristic zero differentiation lowers a positive order by one.
Taking orders and summing over branches therefore yields

    I(h,J(h,g)) = I(h,h_y)+I(h,g)-I(h,x).              (7)

For completeness the needed polar lemma can be proved without a generic
source-model assumption. Decompose the polar h_y=0 into its irreducible
branches WITH their divisor multiplicities. Because the gradient ideal
(h_x,h_y) has finite colength, no such branch is contained in h_x=0.
Choose x so h_y(0,y) is not identically zero. No polar branch is then
contained in x=0. On a parametrization eta of any reduced polar branch,

    (h(eta))' = h_x(eta) x'(eta).

The order of h on that branch is the order of h_x plus the order of x.
Multiply by each polar divisor multiplicity and sum. This proves

    I(h,h_y)=I(h_x,h_y)+I(x,h_y)
             =mu_line+I(x,h)-1.                       (8)

The last equality is one-variable differentiation of h(0,y). If h is
smooth, the same formula follows directly after taking h as a coordinate;
this separately handles a unit polar. Thus no assumption that h_y is
reduced has entered. Equations (7)--(8) give

    I(h,J(h,g))=mu_line+I(h,g)-1.                     (9)

This is the plane-curve instance of Teissier's polar formula. The original
primary proof was read in Chapter II, Proposition 1.2, pp.317--319 of
Teissier (1973). The calculation above spells out the general-g extension
and every branch multiplicity needed here.

For our ACTUAL finite F, I(h,g)=N by finite flatness over the smooth target.
Its actual Jacobian is a unit times a defining function of M to power e-1.
Thus the left side of (9) equals (e-1)fm by (5). Rearrangement proves PL.

### 4.3 Quotient pairs and the exact defect loss

Suppose instead pi:(Y,M)->(C^2,B) is finite with actual smooth-axis cyclic
uniformization q of order H, free away from the origin. Let f0 be the
normalized degree of M->Btilde and n the local degree of pi. The composite
F=pi q is finite on a SMOOTH source; it has degree Hn, normal index e, and
normalized critical-curve degree H f0. Apply PL upstairs to obtain

    Hn=(e-1)H f0 m-mu_line+1.                         (10)

Here mu_line belongs to ell composed with pi q upstairs. We did not assume
pi or q flat over a singular intermediate surface: only the composite over
the smooth target is used for intersection colength. Other target branches
through the value can be present if this local orbit is unramified over
them; they do not become additional critical axes.

In the source application f0=1, the retained sheet defect is r=n-e.
Equivalently

    r=(m-1)(e-1)-kappa,
    kappa=(mu_line+H-1)/H in Z_{>=0}.                 (11)

Integrality follows from (10): mu_line is 1 modulo H. When H>1 this also
implies mu_line>=1 and kappa>=1. For H=1, kappa=mu_line. Equation (11)
repairs a coarse generation defect bound by keeping its exact source
Milnor loss. It is not a bound by the discriminant Milnor number.

### 4.4 Exact controls of the repair

For (1), take h=P or a generic P+lambda Q. Its initial homogeneous form is
P, a product of four distinct lines. The initial forms of its two partials
are cubic and have no common nonzero zero; their complete-intersection
colength is 3*3=9. The same regular initial sequence gives mu_line=9 for
the generic higher-order perturbation. Consequently PL gives

    N=(9-1)*1*4-9+1=24,  r=15

for c!=0. At c=0 it instead gives N=(9-1)*2*2-9+1=24, with r=6.
It therefore preserves exactly the tangential-degree change that broke
the proposed first-pair extension.

For the existing fixed-cusp family e=4k, f=1, m=2, the source curve is
h=t^2+s^(2k), with mu_line=2k-1; PL gives N=6k and r=2k for every k.
For the genuine degree-four quotient control H=2,e=3,m=2, the upstairs
h=t^4+st is an ordinary node with mu_line=1. Equation (10) gives n=4;
(11) gives r=1. These tests keep ambient quotient order and all map degrees
separate. They cannot be replaced by a target Milnor number.

## 5. Same-source global consumer, not an abstract Euler assignment

Assume an actual normal finite source with complete irreducible A1-normalized
divisor, c missing primes of normalized degree one, and the exact retained
Euler/separated-branch interface. At every missing point assume the ACTUAL
smooth-axis uniformization above; H=1 includes smooth source points.
No restriction to one Puiseux pair is made.

Let B run over all intrinsic finite singular normalization branches,
even when several belong to the same target point. Let m_B be their
multiplicities. Each missing prime has one point over every B because
its normalized map has degree one. Set

    T=sum_B(m_B-1),  M=sum_j e_j,
    K_pol=sum_B sum_j (mu_line(j,B)+H(j,B)-1)/H(j,B).

The summands of K_pol are NONNEGATIVE INTEGERS of the actual local maps.
Summing (11), and using the original-source identity
Delta=mu-1-M at Euler characteristic one, gives exactly

    Delta=T(M-c)-K_pol,
    mu-1=(T+1)M-cT-K_pol.                              (12)

No source Euler is pushed down to a quotient action. No based local group
is replaced by its normal closure. The missing points and their local
inverse-line Milnor numbers must come from the same normalization as M.
A numerical assignment satisfying (12) is not a source realization.

For arbitrary Puiseux branches the remaining local-to-global problem is
to constrain these ACTUAL inverse-line singularities by the actual resolved
map/cap data. Simply deleting K_pol returns the weaker known generation
bound. Assigning K_pol to make (12) hold would lose precisely the source
information this repair restores. Equation (12) is a reusable consumer,
not a proof that every residual record fails.

## 6. A completed resonant-cap exclusion beyond the (3,7) table

In the literal one-pair category of finite-axis.md, suppose the SAME actual
cap satisfies e A=SH-1 and S=a+b. The finite-axis conclusion is

    SH-1 | ea OR SH-1 | eb.

Since SH-1=e A with e>0, cancel the SAME e to get

    A divides a OR A divides b.                       (RA)

Thus every resonant cap whose order A divides ab but divides neither
factor is impossible as an ACTUAL finite germ. The older local-degree
integrality test supplied only A|ab; AX's nonresonant divisor has zero
right-hand side here and would by itself be silent. RA repairs that
part of the resonant mechanism, without claiming to bound H.

There is an explicit infinite numerical class separated by the new test:
for every integer k>=1 take

    (a,b)=(4,9),  S=13,  A=6,
    H=1+6k,  e=2+13k.                                 (13)

These obey eA=13H-1, H<e, and gcd(H,e)=1. The last coprimality follows
from e-2H=k and H-6k=1. Their old numerical local degree is

    eHab/[H(a+b)-1]=6H,

a positive integer; the cap order also satisfies A<S. Thus the numerical
canonical equation, local degree, and the older quotient-index inequalities
all pass. But 6 divides neither 4 nor 9, so RA rules out actual finite-germ
realization for EVERY k, not just for tested examples.

Equivalently, the produced primitive source weights would be (6,1), and
coordinate weights 4H and 9H are congruent to 4 and 3 modulo 6. Both
coordinate polynomials vanish on the second source axis. This contradicts
finiteness. This family is an integer countercontrol to the older tests,
not an actual exterior action, polynomial target/cap assembly or Keller
counterexample. Other resonant orders dividing one factor are not excluded.

## CONTROLS, VERIFICATION, AND REMAINING SCOPE

Executed check_multi_puiseux.py with Python 3.13.5 and SymPy 1.14.0:
84 named exact assertions pass. The Jacobian, degree-change calibration,
polar algebra and resonant family relations are symbolic. Eleven d-values
supply additional polynomial regressions; they are not the all-d proof.
The fixed gradient initial ideal has nine standard monomials. Byte
compilation also passes. The script does not certify analytic intersection
theorems, actual source-to-pair/cap transport, independent review or JC2.

Source: B. Teissier, Cycles evanescents, sections planes et conditions de
Whitney, Asterisque 7--8 (1973), 285--362, Chapter II Proposition 1.2,
printed pp.317--319. Primary PDF parsed text and the proof were inspected:
https://www.numdam.org/item/AST_1973__7-8__285_0.pdf . Web screenshot attempts
on the two central pages failed; no visual inspection is claimed. The
needed plane-curve calculation is independently written in (6)--(9).
A canonical bibliography delta is proposed in the lane's integration file;
no shared bibliography or proof graph is edited by this author.

This packet blocks a false multi-Puiseux extension, supplies a correct
all-branch local degree/defect identity, and excludes all resonant mixed-
factor caps. It does not complete the universal source inequality or the
source-to-cap reviews. In particular the local family (1) has no supplied
plane-source T1/T2/T3 realization, and the numerical family (13) has no
finite local realization. Their roles must not be exchanged.

The main positive (3,7) consumer stays in finite-axis.md and the restored
proof.md. All underlying source producers and this new composition remain
AUTHOR / pending fresh independent reconstruction. Universal T123, other
surviving resonant classes, multipiece infinity and reducible complete
source coverage remain OPEN.
