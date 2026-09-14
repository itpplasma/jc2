# R3-H5: the unique Newton edge and the exact order-27 stratum

14 September 2026. GPT-6 Astra Pro. **OPEN: the complete decision.**
**AUTHOR PROOF, unreviewed:** every solution of the specified marked system
has exactly `ord_(u-lambda)(f_11)=27`. All b-orders except 12 are excluded.
No complete emptiness certificate, solution, or status promotion is claimed.
Continuation of `d94af78d4f4bdd686b693b20edd561949972fcb3`; branch base
`chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`.

## Working packet

TERMINAL CLAIM: decide H5 (12)-(13) at (m,n)=(2,3), d=6, with the ENTIRE
positive-end support, both faces, every coefficient stratum, and
c*lambda*kappa != 0; a full certificate or a full supported solution.
ESTABLISHED: H5 sections 1-5 at the integrated fixed-case scope; U3 sections
2-5 and `controller-uniform/reviews/u3-astra-opusreview.md`. The support and
faces, including the p=4m -> 6m rescaling, are explicit hypotheses here.
FIRST GAP: the order-27 equality stratum of section 6; the Newton/source
conditions are necessary, not sufficient for all eighteen residual rows.
FALSIFIER: a supported solution; a missed Newton path, homogeneous kernel,
zero coefficient, negative row, or sixth-root mode.
FORBIDDEN INFERENCES: generic saturation by b; polynomial-only moments;
local regularity as descent; a finite necessary graph as terminal emptiness;
using kappa=0 controls in a theorem whose source is a nonzero constant.
CHECK: `check_r3_h5_decide_23_gpt_6_astra_pro.py`, SymPy with a pinned baseline,
18-row rebuild, source operator from derivatives, two finite-graph oracles,
explicit q^3 certificate, all b-stratum controls; no Groebner computation.

## 1. The unchanged system and sourced prefix

H5 denotes `h5-laurent-d6-gpt-6-astra-pro-20260914.md`; U3 denotes
`u3-h5-residual-23-gpt-6-astra-pro-20260914.md`. Their source support is
E_h={(a,b)>=0: 2a-b<=6h, 2b-3a<=6h}, h=2,3, with prescribed faces
[x^3(xy^2-lambda)^15]^h and [y(x^2y^3-c)^2(x^2y^3-4c)]^(3h).
Under x=u*v^2, y=v^-1, the exact marked coefficient ranges are

    -3h<=j<=6h, max(0,ceil(j/2))<=a<=6h+2j.                 (1)

The inverse exponents b=2a-j verify descent directly. The chart determinant
is -1. Set B=u(u-lambda)^5, e=-4c^3, M=B^3. Then

    F=sum_(j=-6)^12 f_j(u)v^j, f_12=B^6, f_-6=e^6,
    G=sum_(k=0)^9 A_k T_k+sum_(k=1)^9 C_k N_k, A_9=C_9=1,
    T_k=[F^(k/6)]_(v>=0 at infinity), N_k=[F^(k/6)]_(v<0 at zero).

All 17 other constants are independent. The WHOLE positive part of G must
obey (1) and both faces. The unchanged residual identities are

    R_t=sum_(i+j=t+1)(j f_i' g_j-i f_i g_j')+kappa*[t=0]=0,
                      -7<=t<=10.                         (2)

H5 sections 2-5 prove this equivalence at the reviewed fixed-case scope.
In particular a solution gives the actual Laurent pair J_(u,v)=-kappa.
No negative equation, period, constant, or marked membership test is removed.

Here is the prefix from U3 section 2, rederived. If h_l v^-l is the first
unmatched term of G-sum A_k F^(k/6), its first bracket coefficient is
-l(B^6)'h_l-12B^6 h_l', in row 11-l. Its rational homogeneous solutions
are D B^(-l/2); the simple zero of B at 0 requires l even. Thus ten rows
give five constants D_i, including their zero strata, and

    S=sum_(k=0)^9 A_k F^(k/6)+sum_(i=1)^5 D_i F^(-i/6),
    [v^-l]S=g_-l for 1<=l<=10, with g_-10=0.               (3)

The two endpoints still use the SAME F. With
N=2u(u-lambda)(2u-3lambda)/(3lambda^2), differentiation gives
N'-(B'/2B)N=1. The next, odd, equation has unique rational solution, so

    [v^-11]S=-kappa*N/(12B^6).                            (4)

Its poles have exact orders 5 at 0 and 29 at lambda. Multiplication by
M leaves leading term kappa/(18lambda^3)*(u-lambda)^-14 at lambda.
All coefficients of S of exponent >=-10 are regular there by (1)-(3).

## 2. A source lemma for EVERY local pole face

Put delta=u-lambda. All actual F,G coefficients are in C[delta]. For
coprime positive integers a,b with b>a, substitute delta=s^a,v=s^-b z.
Suppose the first s-term of F is s^-D f(z), D>0, where f is polynomial
with highest degree L and at least two distinct roots, one of them 0.
The remaining terms have larger s-exponent. The actual chart Jacobian is
-a*kappa*s^(a-b-1). Work in C(z)((s)), allowing every rational kernel.

If V, obtained from G by finitely many commuting subtractions, has first
term s^r phi and r<D+a-b, its leading bracket coefficient must vanish:

    D f phi'+r f' phi=0.

Thus phi=c f^(-r/D) whenever nonzero. Rationality of phi makes this a
rational coefficient. The COMPLETE series c F^(-r/D), with leading
s^r phi, exists in C(z)((s)) by the binomial expansion of the higher
s-terms. Subtract it; its bracket is identically zero and the first
exponent strictly increases. Only finitely many integers precede
r*=D+a-b. Negative powers and all rational effective-root denominators
are included, not discarded. At r* the source therefore forces

    D f phi'+(D+a-b) f'phi=a*kappa.

At a point off f=0, a pole of phi gives an uncancelled derivative pole.
At an e-fold root, a pole of order t>=e has coefficient
D*(e*(1-theta)-t), theta=(b-a)/D>0, which is nonzero and still polar.
Therefore R=f*phi is a polynomial and vanishes at every root of f. It obeys

    D R'-(b-a)(f'/f)R=a*kappa.                            (5)

At a root of f, R must vanish to order EXACTLY one: otherwise the left
side has zero constant term there. For the same reason theta*e != 1 at
every e-fold root of f. R has degree at least two. Comparing infinity in
(5) now gives the necessary integer

    n=deg R=L*(b-a)/D >= number of distinct roots of f.    (6)

Indeed the leading coefficient at degree deg(R)-1 is proportional to
D*deg(R)-(b-a)*L; a nonconstant power cannot equal a nonzero constant.

Every f-exponent on an actual face is congruent to L modulo a. Averaging
R by (1/a) sum_(zeta^a=1) zeta^-1 R(zeta*z) preserves (5). The average
is again a nonzero solution with degree n, since a smaller degree would
contradict the argument just given. Consequently

    n=1 mod a.                                          (7)

This is a local necessary condition obtained from the ACTUAL Jacobian,
not from the leading coefficient alone or from finitely many tail rows.

## 3. Homothety until weight one; no unlisted exit

For real w>1 let p(w),q(w) be the least weights of F,G for wt(delta)=1,
wt(v)=-w. They are continuous piecewise affine functions. Whenever both
are negative, their leading forms are polynomials in z divisible by z:
negative weight with a nonnegative delta exponent forces a positive
v-exponent. The Jacobian gives p+q<=1-w. Equality is impossible, because
the leading bracket of two polynomials divisible by z is divisible by z,
whereas the angular source is a nonzero constant. Thus

    p(w)+q(w)<1-w.                                       (8)

The leading bracket vanishes. On an interval with monomial first forms
(delta^K v^L, delta^H v^J), its coefficient gives KJ=LH; hence q/p is
constant on that interval. Continuity at a break, where p<0, makes this
ratio constant across breaks. For sufficiently large w it is 3/2 from
the prescribed leading rows (12,30) and (18,45).
The connected interval on which p,q<0 cannot end at any w0>1: at its
finite endpoint continuity and q=3p/2 would give p=q=0, contradicting
the limiting inequality (8). Consequently, for EVERY w>1,

    p<0, q=3p/2<0, and 5D>2(b-a) at rational w=b/a.        (9)

The pole Newton polygons are homothetic throughout this interval.
Every vertex (L,K) of F reached in it has positive even L and nonnegative
even K, since its G vertex is (3L/2,3K/2). Every edge first form f is a
square: the vanishing bracket gives g^2 proportional to f^3, and both are
polynomials. The last vertex at w approaching 1 must have K<=L; otherwise
p would become nonnegative before weight one. The initial vertex is
(12,30), each edge has strictly decreasing L,K, and successive slopes
strictly decrease. This accounts for every zero-coefficient stratum.

## 4. Exact finite graph: one edge survives

For a proposed edge (L,K)->(l,k), write w=(K-k)/(L-l)=b/a in lowest terms
and D=L*b-K*a. All vertices satisfy L,l in {2,4,6,8,10,12} and even
0<=k<K<=30. Require w>1, D>0, (9), and (6)-(7). The first form is
z^l P(z^a), up to a nonzero constant. Since it is square and its two
endpoint coefficients are nonzero, P=Q^2, where

    d=deg Q=(L-l)/(2a) is a positive integer.

A partition d=r_1+...+r_t lists all possible nonzero-root multiplicities
of Q. Keep the edge only if at least one partition obeys

    n*l != L,  2*n*r_i != L for every i,  1+a*t<=n.        (10)

These are respectively the zero-root resonance, the other-root resonances,
and the radical-degree bound of (5)-(6). Multiplicities equal to zero are
not an extra stratum: their omission is precisely a shorter partition.
This is a NECESSARY graph. Realizability of an allowed edge is not assumed.

The checker exhausts every transition with two independent implementations
(Fraction/partitions and integer determinants/ordered compositions), then
uses separate depth-first and breadth-first path enumeration. Every path
must end at K<=L and have strictly decreasing slopes. All nine allowed
first edges, before the path test, are:

| endpoint | slope | n | continuation to K<=L |
|---|---:|---:|---|
| (2,0) | 3 | 4 | terminal |
| (2,4) | 13/5 | 16 | none |
| (4,6) | 3 | 4 | none |
| (6,12) | 3 | 4 | none |
| (6,14) | 8/3 | 10 | none |
| (8,14) | 4 | 2 | none |
| (8,18) | 3 | 4 | none |
| (10,22) | 4 | 2 | none |
| (10,24) | 3 | 4 | none |

Thus the only possible pole polygon at w>1 is the SINGLE edge

    (12,30)->(2,0), w=3.                                 (11)

In particular ord_delta(f_j)>=3j-6 for j=3,...,11, and f_2(lambda)!=0.
The nine row divisibilities impose 135 independent linear conditions on
F's original 270 coordinates (not a dimension claim about solutions).
As a simpler intermediate check, any first slope w>4 would give
1<12*(w-1)/(12w-30)<2, directly contradicting (6).

## 5. Excluding the depressed face: an explicit certificate

Normalize the leading face in (11) as f=constant*h(z)^2, h monic of degree
six with h(0)=0 and h'(0)!=0. Equation (5) has D=6, a=1, b=3; normalize
its R to be monic and denote the correspondingly scaled source by k.
It reads 6R'-4R h'/h=k, with deg R=4 and R(0)=0 a simple zero.
Writing h=z^6+h5*z^5+... and R=z^4+r3*z^3+..., comparison at z^2 gives
r3=2h5/3. The coefficient h5 vanishes exactly when ord_delta(f_11)>27.

Suppose h5=0. Write R=z^4+p*z^2+q*z, with q!=0. At zero the source is
k=2q. Put h=z*T, T monic of degree five without its degree-four term.
The source equation is, by direct product differentiation,

    (z^3+p*z+q) T'=(5z^2+2p) T.                          (12)

Writing T=z^5+t3*z^3+t2*z^2+t1*z+t0, its four highest nontrivial rows give

    t3=3p/2, t2=5q/3, t1=3p^2/8, t0=9pq/10.

All four pivots are nonzero rational numbers. The remaining rows are
E0=-57p^2q/40 and E1=(80q^2-9p^3)/24. The exact cofactor identity is

    q^3=(3/10)q*E1-(3/38)p*E0.                           (13)

It contradicts q!=0, which follows from the nonzero source, not a generic
saturation. Hence h5!=0. With (11) and the original u^6 divisibility and
degree-34 prescribed leading coefficient -36c,

    f_11=u^6(u-lambda)^27(A*u+B0),
    A=-36c, A*lambda+B0 != 0.                            (14)

Thus ord_lambda(f_11)=27 EXACTLY. The order-28 stratum is excluded, not
silently lost. Since b=f_11/(2B^3) originally has orders 0,...,13, only
b-order 12 remains. Both proofs above require kappa!=0 essentially.

## 6. What remains; retained endgame and periods

The remaining nondepressed face is not empty by (5) alone. For example
h=z(z-1)^5 and R=z(z-1)(z^2-7z/3+14/9) satisfy
6R'-4R h'/h=-28/9 !=0. This is only an angular source-equation control,
NOT a supported solution of (1)-(2). Its existence forbids calling (11)
or (14) a full-system certificate.

The regular-multiplier criterion of the first checkpoint is retained:
if a solution has H in C[[delta]][v,v^-1] with leading Mv^6,
deg_v(F-H^2)<=2, and modes {8,7,5,4,2,1,-1,-2} in S zero, it is impossible.
Indeed, with E=F-H^2 and L=A_3, through v^-5 inclusive,

    H S=H^4+(3/2)H^2 E+(3/8)E^2+A_6 H F+L H^2+(L/2)E
         +A_0 H+D_3+D_4 H^(-1/3)+D_5 H^(-2/3)+O(v^-6).

The first omitted top term E^3/H^2 has degree at most -6. Regularity of
the left side at v^-2 forces D_4=0 from D_4/B; at v^-4 it forces D_5=0
from D_5/B^2. At v^-5 the left side contains M*[v^-11]S plus regular
terms, contradicting its nonzero order-14 pole from (4).
The old order-15/16 productions of this criterion remain regression
checks; this version excludes those strata by the new graph instead.
Producing this criterion, or a replacement, in (14) is NOT proved here.

U3 section 5's five source periods remain mandatory. With epsilon=1/u,
z=(u^2v)^-1 and F=u^12 z^-12 U(z,epsilon), they are
P_h=[z^(h+1)epsilon^(h-1)]U^(h/12)=0, h=2,...,6, where
[z^0]U=(1-lambda*epsilon)^30 and U(z,0)=(1-6cz+9c^2z^2-4c^3z^3)^6.
P_1 vanishes identically. The five unit pivots and their original coefficient
formulas are replayed; none replaces a remaining Jacobian row.

Universal-mechanism instances: complete resonant subtraction is used in
(3)-(5); (5)-(10) are a source-driven pole/valuation test retaining negative
powers and noncoprime effective-root indices; (13) is an equality-order
certificate. The finite lattice (12,30), the 2:3 homothety, degree-four R,
and (14) are specific to this fixed Laurent calibration, not H9/H10 proofs.

## 7. Replay, provenance, and prediction differences

179 checks PASS in 17.49 seconds, exit 0, hard 55-second deadline,
SymPy 1.14.0. The original baseline is loaded from the immutable ancestor
d94af78 and checked against blob f00b0d75aecfc720df2c2f8f6374bcab599039d2;
a source export uses --base instead of git show. Every one of the 18 generic row hashes still equals U3's
independent partition manifest; all 19 projection bases contain 172248
exact Laurent monomials before any F specialization. A tampered row and
a changed cofactor are rejected. The graph has independent edge and path
oracles. The source operator and the scalar ODE are differentiated from
their definitions. No checker result is a claim of complete emptiness.

Inputs: H5 fixed-case review `controller-uniform/reviews/h5-astra.md`;
U3 integrated note blob `3c217de0d716c74b1f2ca10d6a731b6950eba419`, review
blob `6279e5d773ec06ddc66ff529f5feb69ad9aa5a4f`; the packet and cascade
how-to. For comparison only, the source-subtraction method in
`h2i-rcollapse-family-astra-20260914.md` section 3 was read; the new local
source lemma is proved above rather than importing its d=4 statement.
Current main and chris were equal to the branch base at continuation;
max's changes did not overlap this packet. No other lane is edited.

Prediction differences: the old control implementation's run-cap event is
recorded in d94af78. In this continuation one oracle initially wrote the
factor relating the source equation to (12) as 4z; differentiation showed
it is 4z^2. This prefactor was corrected; (12), its pivots, and (13) were
unchanged and pass. The full-system decision was never predicted from
this necessary graph. Cloning still fails DNS; reads and pushes use the
GitHub connector. The repository-wide integration gate was not run.

## First gap

**OPEN:** decide the single b-order-12 stratum (14), with all of (1)-(2),
both faces, all 17 endpoint constants, and all five periods retained.
The necessary nondepressed degree-six face has actual source-equation
solutions, so its lifting through the complete Laurent rows, not a new
b-stratum cut, is the next obligation. No full-system certificate or
supported solution has been obtained.

## Controls

For each b-order q=0,...,13 the checker retains the full-face original-plane
composition H_q of d94af78, P=H_q^2+1, Q=H_q^3, with J=0 and
f_11=-36u^(19-q)(u-1)^(15+q). They all survive as zero-source controls;
(5)-(13) explicitly require the nonzero source and do not exclude them.
The new nondepressed angular control survives its exact source equation.
The local q=1 and q=2 controls distinguish a zero negative tail from full
regularity. The Abhyankar pair is checked from its definitions to have
J(C,D)=C; the actual constant source, not its leading coefficient, drives
(5). The Laurent automorphisms P=x+y^n,Q=y+P^2, n=2,3, have J=-1 in the
chart and are not excluded for their poles: their top rows are different.
Completion f+alpha*w lacks descent, max's finite-row family lacks the fixed
top, and the (32,48) and extreme-row controls retain their nonzero J_11 and
row-2 defects under the injective chart. Those four historical scripts
were NOT rerun and are not claimed as d=6 fixtures or counterexamples.

## 8. R4 checkpoint: the odd-source Morse obstruction (AUTHOR PROOF, unreviewed)

Hypotheses: U,V in C[[s,x]], U(0,x)=h(x)^2, V(0,x)=c0*h(x)^3, h(0)=0, h'(0)*c0!=0. Then J_(s,x)(s^-6 U,s^-9 V) cannot be s^-5 times a unit of C[[s,x]]. This is a statement about the actual completed pair, not its angular source equation. Sections 1-7 and their two CONDITIONAL-PASS reviews remain unchanged.

Proof. The formal implicit function theorem gives the unique critical point x_c(s) of U through zero. Taylor expansion there gives U=A(s)+(x-x_c)^2 E(s,x), E a unit. Taking its formal square root and setting Z=(x-x_c)*sqrt(E) is an invertible formal coordinate change. Thus U=A(s)+Z^2, A(0)=0, and V=Q(s,Z), with Q(0,Z)=c0*Z^3. Its inverse has unit derivative x_Z. Put a=s*A'-6A and write Q=sum q_j(s) Z^j. Direct differentiation of the ACTUAL pair gives

    s^16 J_(s,Z)(s^-6(A+Z^2),s^-9 Q)
      =(a-6Z^2)Q_Z-2Z(s Q_s-9Q)=s^11 omega(s,Z),          (17)
    a*q_1=s^11 omega_0,
    3a*q_3+12q_1-2s*q_1'=s^11 omega_2,                  (18)

where omega is a unit. In particular q_3 is a unit, q_1(0)=a(0)=0, and neither a nor q_1 is zero. Let ell=ord_s(a), t=ord_s(q_1); the first row gives ell+t=11, ell,t>=1. If ell<t, the second row has the unique nonzero lowest term 3a*q_3. If t<ell, its unique lowest term is (12-2t)q_1 unless t=6; but then ell=5 contradicts t<ell. Equality ell=t contradicts 2ell=11. Each case is impossible. This proves the lemma, including all zero strata.

Prediction and checks: differentiation reconstructs (17)-(18); all ten possible positive valuation pairs fail. Controls with zero source, with the cubic leading term missing, with even source exponent 10, and with source exponent 13 survive exactly as predicted. The original reviewed checker is byte-for-byte retained; this appended block can be imported and run alone as `r4_morse_obstruction()`. No full-system decision is asserted by this checkpoint alone.

## 9. R4 continuation: a local lifting obstruction (AUTHOR PROOF, unreviewed)

Hypotheses in this section are purely local and characteristic zero. Write
N(D,A,r) for a pair X in s^(-D) C[[s,t]], Y in s^(-3D/2) C[[s,t]],
D positive even, A,r positive integers, whose first s-coefficients have
t-orders 2r and 3r, respectively, and J_(s,t)(X,Y)=-eta*s^(-A-1), eta!=0.
All leading units are arbitrary and nonzero. This is an actual formal-pair
hypothesis, not just an equation between its leading angular forms.
**Lemma:** N(6,2,r) is impossible for r=2,3,4,5. The proof below also excludes
N(2,1,2), N(6,4,1), N(4,3,1), and N(2,2,1).

Working packet for this continuation: TERMINAL CLAIM remains the fixed H5
system of (1)-(2). ESTABLISHED: both R3 Opus reviews on main, especially the
second review's exact-order-27 theorem and its warning about angular lifts.
FIRST GAP addressed: whether a repeated nonzero root of that face can lift
to an actual pair. FALSIFIER: any N(6,2,r), 2<=r<=5, or an omitted source-hit
face. FORBIDDEN: assuming homothety or a square face AT source equality;
dropping the exponent lattice after ramification; excluding the angular
control by its first face alone. CHECK: appended local graph and derivative
oracles, including a genuine source-equality control that must survive.

### 9.1. Strict-source edges and the separate source-equality test

Use weights wt(s)=1, wt(t)=w>0 and record a monomial as (L,K)=t^L s^K.
For small w the vertices are (2r,-D) and (3r,-3D/2). While both leading
t-degrees are positive and both weights p,q are negative, the Jacobian
requires p+q<=w-A. On an interval of monomial first forms, equality cannot
supply a constant in t: the bracket is either zero or has positive t-degree.
Thus its coefficient vanishes and K*J=L*H. Continuity propagates q=3p/2
until a source-equality face or a t-degree-zero exit. The weights cannot
reach zero at w<A, since p+q<=w-A<0. At a STRICT-source edge the first
bracket vanishes; its rational first forms satisfy g^2=constant*f^3.
Thus f is a square and every reached vertex (L,K) has L,K even.

Before an exit, K is among -D,-D+2,...,-2, L is among 2,4,...,2r, and edges
have l<L, k>K with strictly INCREASING slopes w=(k-K)/(L-l). This is a
finite lattice even for arbitrary formal series: negative weight and
nonnegative t-exponents imply K<0. A path must either reach l=0 with k<0,
or end with K+A*L<=0 as w approaches A. No other exit before A is allowed.

For an edge put w=b/a in lowest terms, d=-a*K-b*L, C=a*A-b. Require
0<w<A, d>0 and 5d>2C (STRICT source). Substitution s=tau^a,t=tau^b z gives
J=-a*eta*tau^(-C-1). The complete commuting-subtraction argument of section
2, now with source exponent -C-1, gives a rational coefficient phi at order
d-C and a polynomial R=f*phi satisfying

    d R' - C (f'/f) R = a*eta.                           (L1)

Indeed the first source equation is d f phi'+(d-C)f'phi=a*eta. At a root
of f of multiplicity e, a pole of phi of order q>=e has nonzero coefficient
d*(e*(1-C/d)-q); away from f=0 the derivative excludes a pole. Thus R is
polynomial, vanishes simply at EVERY root of f, and (C/d)*e!=1 there.
If f has at least two distinct roots, n=deg R=L*C/d is an integer at least
the root count; averaging by a-th roots of unity gives n=1 mod a, exactly
as in section 2. A root at zero is not needed for this argument.
If f has just ONE root, it is nonzero on these nonmonomial faces, a=1,
f=constant*(z-beta)^L, beta!=0. In this case a degree-one R is permitted:
(L1) is soluble exactly when L*C/d!=1. This exception is retained.

Explicitly f=constant*z^l Q(z^a)^2, Q(0)!=0, deg Q=(L-l)/(2a).
Every partition of deg Q into positive root multiplicities v_i is tested.
With N=int(l>0)+a*(number of parts) and n=L*C/d, the necessary tests are:
N=1: n!=1; N>=2: n is an integer, n>=N, n=1 mod a,
C*l!=d when l>0, and 2*C*v_i!=d for every i. These include all zero strata.

One MUST separately exclude an edge where 5d=2C, since f need not then be
a square. At a current positive vertex (L,K), the possible source hit is

    w_* = (-5K-2A)/(5L-2) = b/a in lowest terms.           (L2)

At that weight all F-face exponents satisfy i=L mod a and all G-face
exponents satisfy j=3L/2 mod a. If (L mod a)+(3L/2 mod a)>=2, every term
of their bracket has positive z-degree, so a nonzero constant source is
impossible EVEN WITHOUT homothety at the face. This tests the integer
lattice of the current chart, not a freely enlarged ramified lattice.

### 9.2. Complete finite certificate and nonzero-root recursion

Here are ALL first edges permitted by (L1); entries are (l,k; slope).
An entry is necessary, not an assertion that a face or lift exists.

| (D,A,r) | first edges | necessary outcome |
|---|---|---|
| (6,2,2) | (0,-2;1) | N(2,1,2) at its nonzero root |
| (6,2,3) | (0,-2;2/3) | N(6,4,1) at any nonzero root |
| (6,2,4) | (2,-2;2/3) | no further path |
| (6,2,5) | (2,-2;1/2), (6,-4;1/2) | no further path |
| (2,1,2) | none | impossible |
| (6,4,1) | (0,-4;1), (0,-2;2) | N(4,3,1) or N(2,2,1) |
| (4,3,1) | (0,-2;1) | N(2,2,1) |
| (2,2,1) | none | impossible |

For complete reproducibility, the source-hit checks at every reachable
positive vertex are listed as (A,L,K; w_*; least i,least j):
(2,4,-6;13/9;4,6), (2,6,-6;13/14;6,9),
(2,8,-6;13/19;8,12), (2,10,-6;13/24;10,15),
(2,2,-2;3/4;2,3), (2,6,-4;4/7;6,2),
(1,4,-2;4/9;4,6), (4,2,-6;11/4;2,3), (3,2,-4;7/4;2,3).
All have i+j>=2. At (2,-2) no larger negative even K remains. At (6,-4)
the only candidate continuation to (2,-2) has slope 1/2, EQUAL to the
incoming slope, so is part of the already tested first face, not a new edge.
No terminal vertex K+A*L<=0 is reached on the two dead-end paths.
The checker exhausts 106 candidate transitions twice, by rational slopes
and partitions, and independently by integer determinants and ordered
compositions; recursive and iterative path enumeration agree.

It remains to justify the recursive exits rather than discard them.
At (6,2,2)'s exit f=constant*(z-beta)^4, beta!=0. At (6,2,3)'s exit
f=constant*(z^3-beta)^2, beta!=0, whose three nonzero roots are simple in
its square root. At each r=1 exit the face is a translated square.
Re-center at any indicated NONZERO root by s=tau^a,t=tau^b(z0+T).
The determinant and first pole give the new local data

    (D_new,A_new,r_new)=(aD-2br, aA-b, r_new).             (L3)

All coefficients lie in the new formal ring; the source constant becomes
a*eta!=0. For the respective exits, (a,b) is (1,1), (3,2), (1,1) or
(1,2), and (1,1). These give exactly the states in the table. We never
iterate after forgetting a mark at a ramified ZERO root. At nonzero roots
we may forget extra deck relations, because impossibility is proved for
the larger local class N itself. Backward induction from the two empty
bottom states proves every impossibility claimed in the lemma.

### 9.3. Checks, controls, and scope of this checkpoint

The appended layer passes 48 checks in 0.39 seconds (SymPy 1.14.0).
The 331-line reviewed note and 251-line reviewed checker are retained
byte-for-byte (Git blobs 7da54680d9f9670d499adde5b4cecadc74d7afa6 and
04cc17f8b2ac6b6eaee658963cc700cddff8352d). This run exercised the appended
layer; it did NOT rerun the old 144-check baseline or repository-wide gate.
The full checker still runs its pinned old baseline and now appends these
cases under the remaining portion of its 55-second deadline. No heavy CAS.

A load-bearing NEW control is X=s^-2*t^2+s^-1,
Y=s^-3*t^3+(3/2)*s^-2*t. Its Jacobian is -(3/2)*s^-4, so N(2,3,1)
EXISTS. Its source-hit slope is 1/2 and the least exponents are 0 and 1;
(L2) correctly does NOT exclude it. Thus neither arbitrary ramified
regularity nor a blanket repeated-root rule is being assumed. The old
h=z(z-1)^5 angular source control still passes (5); only an ACTUAL lift
would require the now-excluded N(6,2,5). Zero-Jacobian compositions and
Abhyankar's nonconstant-Jacobian example remain outside eta!=0 with the
specified monomial source. Other hostile controls retain exactly their
scope failures described above; their historical scripts were not rerun.

Prediction differences: an exploratory over-broad simple-root obstruction
was rejected by the explicit N(2,3,1) control; the final statement is ONLY
the eight finite states in the table. In the executable determinant check,
`powsimp` did not reduce an identically zero symbolic exponent expression;
`simplify` did, with no formula or prediction change. The normalized angular
resultant explored earlier is NOT used in this proof or its certificate.
No independent model referee has reviewed this continuation. This local
lemma is AUTHOR PROOF, not a repository promotion. Its application to the
whole H5 order-27 face is the next checkpoint.

Reconciliation: commit 7fa1b736fb4a7dbb62d911e0649d2082623fb442
advanced this same worker branch during the run. Its section 8 and checker
are preserved unchanged. Section 9 is independent and does not invoke the
Morse obstruction. The rejected non-fast-forward update was not forced.

## R4-LIFT-FINAL. The complete fixed H5 decision (AUTHOR PROOF, unreviewed)

Hypotheses are exactly (1)-(2), the H5 endpoint normal form with all 17
constants, WHOLE-G polynomial membership, both prescribed faces, all five
U3 source periods, and c*lambda*kappa!=0. The inherited p=4m -> 6m source
rescaling is an explicit hypothesis, NOT a coverage theorem. **Theorem:
this fixed (m,n)=(2,3), d=6 marked Laurent system has no solution.**
This supersedes the historical OPEN lines above at this fixed scope only.
It is not a proof of unrestricted JC2, B16/(Res_j), or universal H9/H10.

Proof. Suppose such a solution exists. H5 sections 2-4 reconstruct an actual
F,G from the same F at both endpoints: the high and low blocks vanish by
construction and all eighteen remaining rows (2) give J_(u,v)=-kappa.
Polynomial membership applies to the WHOLE G. Thus every hypothesis of the
reviewed sections 2-4 here applies; no endpoint constant has been set to zero.

Put s=u-lambda and v=s^-3*z. The unique edge (11) gives weight -6 for F.
Section 3's homothety gives weight -9 for G at the same weight. Hence every
F coefficient has ord_s f_j>=3j-6 and every G coefficient has
ord_s g_j>=3j-9 when those bounds are positive; otherwise ordinary
polynomiality gives order at least zero. At weight three their first forms
are a square and the corresponding cube. Their prescribed top coefficients
fix the constants, so for one monic polynomial h of degree six,

    F(lambda+s,s^-3*z)=s^-6*(lambda^6*h(z)^2+O(s)),
    G(lambda+s,s^-3*z)=s^-9*(lambda^9*h(z)^3+O(s)),
    J_(s,z)=-kappa*s^-3.                                (L4)

The smallest degree in F's first form is two, by the endpoint (2,0) with
nonzero coefficient. Therefore h has a SIMPLE zero at zero and its other
five roots, counted with multiplicity, are nonzero. Section 2, applied to
this actual pair with D=6, a=1, b=3, gives a polynomial R satisfying
6R'-4(h'/h)R=kappa. It vanishes at every root of h and has degree
12*(3-1)/6=4. In particular h has at most FOUR distinct roots.

Now choose ANY nonzero root beta of h, with multiplicity r. Recenter z=beta+t
in (L4). Every negative power (beta+t)^j is a unit of C[[t]], since beta!=0.
The coefficient inequalities above therefore put the ACTUAL pair in
s^-6 C[[s,t]] and s^-9 C[[s,t]], not merely their leading coefficients.
Their first s-coefficients have t-orders 2r and 3r; the source is still
-kappa*s^-3, since this translation has determinant one. Thus this pair is
N(6,2,r) in section 9, with its exact integral exponent lattice.

Since h has degree six and its zero at zero is simple, 1<=r<=5. Section 9
excludes r=2,3,4,5. Consequently ALL five nonzero roots are simple, giving
SIX distinct roots of h. A nonzero degree-four polynomial R cannot vanish
at six distinct points. This contradiction proves the theorem. It also
excludes the exact order-27 shape (14); section 5's depressed-face exclusion
is retained but not needed for this stronger final argument. QED.

Why this answers the referee's FIRST GAP: the angular source solution is
NOT rejected by its own angular equation. It is rejected because a repeated
nonzero angular root would have to lift to an actual formal pair, and
section 9 rules out that lift. This is a replacement for producing section
6's regular multiplier. It uses the whole Jacobian identity supplied by
all eighteen rows, rather than asserting that one leading face is empty.
The five periods and both faces remain in the hypotheses; no period is
replaced by a row or discarded to infer sufficiency. In fact the local
contradiction excludes a larger necessary class, so their explicit
elimination and an msolve run are unnecessary for this fixed decision.

Checks: 136 checks PASS in 0.97 seconds, SymPy 1.14.0: 35 preserved R3
source/graph checks, 17 preserved concurrent Morse checks, 48 local lifting
checks, and 36 new application checks. The latter derive the actual chart
Jacobian by the chain rule for arbitrary functions; verify both leading
constants, EVERY marked Laurent row's regularity after recentering, the
source degree, all seven multiplicity partitions of five, and their
radical degrees from defining polynomials. Removing the multiplicity-five
obstruction admits the old angular control and is detected. The unchanged
144-check d94af78 baseline and the repository-wide gate were NOT rerun in
this continuation. The delivered checker retains that baseline and the
combined 55-second deadline; importing and calling the five functions above
is the exact 136-check run reported here. No heavy CAS was used.

Provenance: the local lifting checkpoint is 5b75343ab6d16f3775e7a499c7ce317cc84f6432.
The current proof does not depend on the concurrent Morse proof in section
8; its tests were also replayed. The original reviewed note and checker,
and that concurrent section, remain byte-for-byte prefixes. Prediction
differences remain exactly those in section 9.3; no application prediction
failed. The only new finite enumeration is at the explicitly bounded fixed
lattices, not an extrapolation to other degrees.

### First gap (R4-LIFT-FINAL)

None claimed within the stated fixed H5 hypotheses: sections 2-4 and 9
supply the complete contradiction above. This is an AUTHOR PROOF awaiting
independent referee review, not a status promotion. Establishing the
source-chart hypotheses for other corners and the unrestricted JC2 theorem
is outside this fixed packet.

### Controls (R4-LIFT-FINAL)

The old angular control is still a genuine angular solution, not a full
H5 witness. Zero-source compositions survive because neither the source
primitive nor section 9 applies at kappa=0. The actual N(2,3,1) control
survives the separate source-equality test. Abhyankar's pair has the wrong
source; automorphisms have the wrong prescribed top forms. Missing descent,
wrong top degree, or a surviving Jacobian row keep the completion,
finite-row, near-Keller and extreme-row controls outside the hypotheses,
exactly as recorded above. No proof of a universal pole lemma or any claim
about their historical scripts is inferred from this fixed result.
