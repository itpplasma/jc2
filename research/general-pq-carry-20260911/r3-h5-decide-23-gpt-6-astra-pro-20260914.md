# R3-H5: emptiness of the marked (2,3), d=6 Laurent system

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF: complete at the fixed
system below, unreviewed.** No claim about other corners or unrestricted JC2.
Continues `640f4a13328cf79780e2a4024c6f7a9d5acc72aa` and `d94af78` on
`worker/r3-h5-decide-23-gpt-6-astra-pro-20260914`, originally off
`chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`.

## Working packet

TERMINAL CLAIM: H5 (12)-(13), including the entire marked support and both
faces, has no solution over C at (m,n)=(2,3), d=6, with c*lambda*kappa != 0.
ESTABLISHED: H5 sections 1-5, at the integrated fixed-case scope, and U3
sections 2-5 with their named reviews. The p=4m -> 6m rescaling of the
Type-II support/face input is an explicit hypothesis, NOT a coverage theorem.
FIRST GAP: none in the argument below; independent review remains pending.
FALSIFIER: a missed Newton edge, rational kernel, source-equality case, or
formal germ of section 4 with A=2,m=2,...,5 or A=4,m=1.
FORBIDDEN INFERENCES: generic saturation by b; dropping modes or negative
rows; local regularity as polynomial descent; homogeneous leading bracket
at source equality; finite computation as an unrestricted theorem.
CHECK: `check_r3_h5_decide_23_gpt_6_astra_pro.py`: standalone SymPy, all 18
source-defined residual rows, independent graph and local-slope oracles,
formal-coordinate jets, density transport and explicit terminal cofactors.

## 1. The unchanged system

H5 means `h5-laurent-d6-gpt-6-astra-pro-20260914.md`; U3 means
`u3-h5-residual-23-gpt-6-astra-pro-20260914.md`. The support and faces are

    E_h={(a,b) in Z_>=0^2: 2a-b<=6h, 2b-3a<=6h}, h=2,3;
    [x^3(xy^2-lambda)^15]^h,
    [y(x^2y^3-c)^2(x^2y^3-4c)]^(3h).

Under x=u*v^2, y=v^-1, a source monomial becomes u^a*v^(2a-b).
The exact marked row spaces are therefore

    -3h<=j<=6h, max(0,ceil(j/2))<=a<=6h+2j.                 (1)

The inverse exponent b=2a-j proves actual source descent. Put
B=u(u-lambda)^5 and e=-4c^3. The delivered system is

    F=sum_(j=-6)^12 f_j(u)v^j, f_12=B^6, f_-6=e^6;
    G=sum_(k=0)^9 A_k T_k+sum_(k=1)^9 C_k N_k, A_9=C_9=1;
    T_k=[F^(k/6)]_(v>=0 at infinity),
    N_k=[F^(k/6)]_(v<0 at zero);
    R_t=sum_(i+j=t+1)(j f_i' g_j-i f_i g_j')+kappa*[t=0]=0,
                          -7<=t<=10.                      (2)

All seventeen other endpoint constants, including zero, remain independent.
The WHOLE nonnegative part of G must satisfy (1) and both faces; it is not
enough for it to be rational in u. H5 sections 2-4 prove that the two
endpoint blocks vanish identically and that (2), with this membership,
is equivalent to the actual Laurent identity J_(u,v)(F,G)=-kappa.
In particular g_18=B^9. This fixed-case equivalence, not an all-n rank
extrapolation, is the only upstream reduction used in the proof below.

U3's five source periods and all its coupled resonances remain necessary
conditions, and are replayed. They are not substituted for any row of (2).
The argument uses the actual Jacobian implied by ALL eighteen rows; it does
not construct a new truncated system or discard a coefficient stratum.

## 2. Complete source subtraction and a primitive obstruction

**Source lemma.** Suppose F=s^-D f(z)+higher in C(z)((s)), D a positive integer, f polynomial
of degree L with at least two distinct roots, and
J_(s,z)(F,G)=c_* s^(-C-1)+higher, C a positive integer, c_* !=0. Then there is R in C[z] with

    D R'-C(f'/f)R=c, c=-c_* !=0,
    R has a simple zero at every root of f,
    theta*e !=1 at each root of multiplicity e,
    n=deg R=L*C/D is an integer >= #(distinct roots of f).  (3)

Proof. If the current G has first term s^r phi and r<D-C, the leading
bracket forces D f phi'+r f'phi=0. A nonzero rational solution is
phi=constant*f^(-r/D). The FULL commuting series constant*F^(-r/D) exists
in C(z)((s)): its leading coefficient is this rational phi and its higher
terms are its binomial unit expansion. Subtract it. The leading integer
s-exponent increases; finitely many such steps reach r=D-C. Skipping that
exponent would make the nonzero source impossible. Its equation is
D f phi'+(D-C)f'phi=c. This retains every rational kernel, of either sign
and every effective-root denominator; none is assumed absent.

Away from f=0 a pole of phi has an uncancelled derivative pole. At an
e-fold root a pole of order t>=e has nonzero leading coefficient
D[e(1-theta)-t] and remains polar, since theta=C/D>0. Thus R=f*phi is
polynomial and vanishes at every root. A zero of order >1 makes (3)'s
left side vanish there; a simple zero requires D-Ce !=0. Since R has
at least two zeros, comparing its leading coefficient at infinity gives
D deg R-C L=0, proving (3).

If the exponents of f are congruent modulo a, the average
(1/a) sum_(zeta^a=1) zeta^-1 R(zeta*z) also solves (3): f'/f transforms
by zeta^-1. It is nonzero and its degree must again be n by (3). Hence

    n=1 mod a.                                          (4)

**Primitive lemma.** If a polynomial H has at least two distinct roots,
1/H has no rational primitive. A simple root already makes a primitive
impossible. Otherwise put N=deg H and let t>=2 be its number of roots.
A rational primitive has poles of orders exactly e_i-1 at these roots
and no others. After subtracting its value at infinity, its denominator
has degree N-t, but its derivative being 1/H requires it to
vanish at infinity to order N-1. A nonzero rational function with that denominator
cannot vanish to order >N-t. This is a contradiction. (Equivalently,
integrating the leading Laurent term z^-N gives a nonzero z^(1-N) term.)

Consequently (3) is impossible whenever f^theta is a polynomial H with
at least two roots: it gives (R/H)'=c/(D H). In particular, if f=h^2
and 2theta is a positive integer, this obstruction applies. The one-root
exception is real and is explicitly retained in the checker.

## 3. The outer pole polygon has one possible edge

Set delta=u-lambda. For wt(delta)=1, wt(v)=-w with w>1, let p,q be the
least weights of F,G. Where p,q<0, both first forms are polynomials in z
divisible by z, because all delta-exponents are nonnegative. The Jacobian
implies p+q<=1-w. Equality is impossible: after delta=s^a,v=s^-b z, the
leading bracket of two polynomials divisible by z is divisible by z,
whereas its required source is a nonzero constant. Thus p+q<1-w.

On a monomial interval the leading bracket gives KJ=LH for vertices
(L,K),(J,H); thus q/p is constant. Continuity carries this ratio across
breaks while p<0. Initially it is 3/2 from (12,30),(18,45). Its component
cannot end at w0>1, since p=q=0 there would contradict p+q<=1-w0. Hence
p<0, q=3p/2<0 for every w>1. All vertices of F in this range have positive
even L and nonnegative even K; their G vertices are (3L/2,3K/2).
The leading bracket on an edge gives g^2=constant*f^3, so f is square.
The last vertex as w decreases to 1 has K<=L. Edges have strictly
decreasing L,K and strictly decreasing slopes. These conclusions allow
zero coefficients; vertices are chosen only from the actual nonzero terms.

For an edge (L,K)->(l,k) write w=(K-k)/(L-l)=b/a in lowest terms and
D=L*b-K*a. In the source lemma C=b-a. The necessary edge tests are

    L,l in {2,4,6,8,10,12}, K,k even, 0<=k<K<=30, l<L;
    b>a, D>0, 5D>2(b-a), n=L*(b-a)/D integer, n=1 mod a;
    d=(L-l)/(2a) is a positive integer;
    for some partition d=r_1+...+r_t:
       n*l!=L, 2*n*r_i!=L for every i, 1+a*t<=n.          (5)

Indeed f=z^l Q(z^a)^2 up to a nonzero scalar; the r_i are the nonzero-root
multiplicities of Q. The last line is precisely the root resonance and
radical-degree test in (3). Every multiplicity pattern is a partition;
no missing coefficient is saturated. These are necessary, not sufficient,
conditions for edges. Their finite certificate has two independent edge
implementations and separate path traversals in the checker. All first
edges passing (5), with their (slope,n), are

    (2,0):(3,4); (2,4):(13/5,16); (4,6):(3,4);
    (6,12):(3,4); (6,14):(8/3,10); (8,14):(4,2);
    (8,18):(3,4); (10,22):(4,2); (10,24):(3,4).

Exhausting the finite decreasing-slope graph to K<=L gives exactly

    (12,30)->(2,0), slope 3.                             (6)

All other listed first edges have no continuation. This is a finite exact
certificate, not a sampled generic rank. At z=delta^3*v it yields

    F=delta^-6 U(delta,z), G=delta^-9 V(delta,z),
    U,V in C[[delta]][z,z^-1],
    U(0,z)=h(z)^2, V(0,z)=h(z)^3,
    deg h=6, ord_0 h=1,
    J_(delta,z)(F,G)=-kappa*delta^-3.                     (7)

Constant normalizations of h or G do not change nonvanishing of the source.
Applying (3) at (6) gives D=6,C=2,n=4: h has at most four distinct roots.
Its nonzero-root multiplicities sum to five and have at most three parts.
Therefore some nonzero root of h has multiplicity m in {2,3,4,5}.
We now exclude EACH such root using the full local pair, not just (3).

## 4. Preparation and the first local face

Consider germs at a nonzero root in (7). A formal coordinate in z makes
h=X^m: if h=Y^m a(Y), take X=Y*a(Y)^(1/m), whose derivative is a unit.
The germs consequently have the form

    F=t^-6 U(t,X), G=t^-9 V(t,X), U,V in C[[t,X]],
    U(0,X)=X^(2m), V(0,X)=X^(3m),
    J_(t,X)(F,G)=t^(-A-1) epsilon(t,X), epsilon(0,0)!=0.  (8)

Here t=delta and A=2. We will also need the case A=4,m=1.
The source is permitted to be a UNIT times the monomial; it need not stay
constant after a formal coordinate change. Laurent terms cause no issue
at the chosen nonzero root, where their coefficient functions are regular.

We may, by RIGHT coordinate changes only, arrange

    U=X^(2m)+sum_(j=0)^(2m-2) a_j(t) X^j,
    a_j in t C[[t]].                                    (9)

Here is a constructive proof, avoiding multiplication of F by a unit.
At t-order r split the current coefficient into its part of X-degree
<2m-1 and a tail X^(2m-1) H_r(X). The coordinate change
X=Y-t^r H_r(Y)/(2m) removes that whole tail at order r, because the
leading derivative is 2m Y^(2m-1). Lower t-orders are unchanged. Iterate
in the t-adic topology. Every coordinate Jacobian is 1 modulo t;
the limiting change is invertible, V remains regular, and epsilon stays
a unit. The sole divisors are the nonzero integers 2m. This proves (9)
with all zero a_j allowed and with no polynomial-descent assertion.

Give t weight 1 and X weight w>0. Before the first edge of (9), the
weights of F,G are p=-6+2mw, q=-9+3mw. To justify the G assertion:
initially it holds; a first G-only edge before an F-edge and before the
source threshold would have zero leading bracket with f=z^(2m).
The homogeneous equation with ratio 3/2 has only the monomial solution
g=constant*z^(3m), contradicting such an edge. The source threshold is

    w_c=(15-A)/(5m-1), from p+q=w-A.                     (10)

For A=2,m=2,...,5, and A=4,m=1, one has 0<w_c<min(3/m,A).
Its reduced denominator is respectively 9,14,19,24, and 4, larger than
2m. A first F-edge has denominator dividing 2m-j for some j<2m, so it
cannot occur at w_c. If there is no earlier F-edge, at w_c the first
F-form is z^(2m); even allowing a G-edge exactly there, the leading
bracket is divisible by z^(2m-1) and cannot equal the nonzero constant
source. Thus the first F-edge necessarily occurs at 0<w<w_c.
This handles also all a_j=0 and a possible G-only equality face.

At this first edge p,q<0 and p+q<w-A. Its leading bracket therefore
vanishes, giving f=h_0^2 and g=h_0^3, with deg h_0=m. The missing
X^(2m-1) coefficient in (9) means h_0 has no degree-(m-1) coefficient.
Since the face is nonmonomial, h_0 cannot have only one root: a single
root would give (z-alpha)^m, forcing alpha=0 and a monomial. Thus f has
at least two distinct roots. For w=b/a reduced, put t=s^a,X=s^b z.
Its determinant a*s^(a+b-1) changes the density in (8) to
a*epsilon(0,0)*s^(-(Aa-b)-1)+higher. The source lemma applies with

    D=6a-2mb>0, C=Aa-b>0, theta=C/D,
    n=2m*C/D integer >=2, n=1 mod a.                     (11)

All f-exponents are congruent modulo a. Its square factorization shows
that its degree drop is a positive multiple of 2a, hence a<=m.

## 5. Seven slopes, one ramification, and the terminal cofactor

For A=2, enumerate 1<=a<=m and positive coprime b with b/a<w_c in
(11). This finite test gives exactly the following necessary candidates.
The checker independently obtains the same list from lower even vertices
(l,K), with 0<=l<2m and K=2 or 4. These are exhaustive because homothety
makes K,l even and K=w(2m-l)<6.

| m | w | n | theta |
|---|---:|---:|---:|
| 2 | 1 | 2 | 1/2 |
| 3 | 1/2 | 3 | 1/2 |
| 3 | 2/3 | 4 | 2/3 |
| 4 | 1/3 | 4 | 1/2 |
| 4 | 2/3 | 16 | 2 |
| 5 | 1/4 | 5 | 1/2 |
| 5 | 1/2 | 15 | 3/2 |

Six rows have 2theta a positive integer and are impossible by the
primitive lemma: f^theta=h_0^(2theta) is polynomial with at least two roots.
For the remaining row m=3,w=2/3, square factorization and congruence modulo
3 force f=(z^3-d)^2, g=(z^3-d)^3 with d!=0. (The lowest exponent must
be even and congruent to 0 modulo 3; a nonmonomial face forces it to be 0.)
This angular equation is genuinely solvable: R=z(z^3-d) gives
6R'-4(f'/f)R=-6d. Its existence is checked, not mistaken for a full germ.
Choose zeta^3=d and make the ramified substitution

    t=s^3, X=s^2(zeta+Y).                                (12)

The first-edge inequalities are 3K+2j>=12 for U and >=18 for V.
Thus the new pair again has poles s^-6,s^-9, with regular coefficient
germs and first forms ((zeta+Y)^3-d)^2 and its cube. The square root now
has a SIMPLE zero at Y=0 because 3zeta^2!=0. Moreover the exact coordinate
determinant is 3s^4; the old t^-3 density becomes 3s^-5 times a unit.
After the same root coordinate and preparation this is (8) with A=4,m=1.

For A=4,m=1, (9) is U=X^2+a_0(t). Section 4 forces a first square face
strictly before w_c=11/4. It has f=z^2+c with c!=0, impossible for a
square polynomial. Here c denotes a NEW local first-edge coefficient,
not the original polar-face parameter. An explicit cofactor certifies this statement
without a factorization assumption: with arbitrary
g=z^3+alpha*z^2+beta*z+gamma and W=2f g'-3f'g, direct differentiation gives

    E2=[z^2]W=6c-4beta, E0=[z^0]W=2beta*c,
    c^2=(c/6)E2+(1/3)E0.                                (13)

The homogeneous bracket makes both E2,E0 zero, contrary to the NONZERO
first-edge coefficient c. This is not saturation by a free parameter:
c=0 would mean this was not the first edge, a case already treated in
section 4. All four multiplicities m=2,3,4,5 in (8) with A=2 are excluded.

## 6. Conclusion and exact scope

If (1)-(2) had a solution, section 3 would supply (7) and a repeated
nonzero root of multiplicity 2,...,5. Sections 4-5 rule out its actual
local germ. This contradiction proves the stated fixed-system emptiness.
In particular it closes the order-27/b-order-12 stratum left by 640f4a1;
it does not assume that stratum or delete the others. The proof covers
all of them simultaneously through the actual Newton polygon.

Universal-mechanism instances are the complete rational-kernel subtraction,
the source-driven pole test, formal right-preparation, and transport of the
Jacobian density under ramification. The finite lattice (12,30), pole pair
(6,9), seven slopes and discrepancies A=2,4 are specific to this fixed
calibration. No all-corner pole theorem, coverage theorem or JC2 conclusion
is asserted. U3's five periods and the previous regular-multiplier criterion
remain valid regressions, but are no longer needed to force the last cut.

## 7. Replay and provenance

233 exact checks pass in 18.56 seconds, exit 0; the replay log records
the complete output. The hard deadline is 55 seconds. The checker now
incorporates the d94af78 baseline and 640f4a1 graph instead of requiring
Git or an extra baseline file. It reconstructs all eighteen generic rows
from the endpoint definitions, verifies U3's independent row hashes and
172248 Laurent monomials across nineteen bases, and retains the separate
original-source/Newton-root controls. New oracles independently enumerate
both graphs, differentiate coordinate changes and source operators, and
verify (13) with tamper rejection. These checks support the written lemmas;
they are neither Lean verification nor an independent mathematical review.

The read-back 640f4a1 note/checker blobs were exactly
7da54680d9f9670d499adde5b4cecadc74d7afa6 and
04cc17f8b2ac6b6eaee658963cc700cddff8352d. H5's fixed-case review and U3's
`u3-astra-opusreview.md` are unchanged inputs. The integrated Opus review
`r3-h5-decide-23-astra-opus.md` reviews d94af78 only, NOT this new proof.
No existing dashboard, graph, other note, or other checker is changed.

Prediction differences: none of the new executed exact checks disagreed
with P9-P12. The earlier run-cap event and 4z versus 4z^2 oracle correction
are preserved as history in d94af78/640f4a1, not silently reclassified.
Shell cloning fails DNS and the current connector exposes reads only;
this continuation is committed in a two-file local export with git-am
patches against the verified remote blobs. No remote push or repository-wide
integration gate is claimed. Independent review is required before promotion.
Final checker SHA256: `cdb2bef7f48990a41f96cb8b19b5710984d77d84176ed9efc027d4d5ce6a71a7`.

## First gap

None within the fixed-system argument above. Independent review is pending.

## Controls

All b-orders 0,...,13 retain the full-face J=0 compositions P=H_q^2+1,
Q=H_q^3 of d94af78. Nonzero source is indispensable to (3), (10) and (13);
these controls are not incorrectly excluded. The angular control
h=z(z-1)^5 still satisfies 6R'-4R h'/h=-28/9 for its displayed R in
640f4a1, but section 5 obstructs a lift at its multiplicity-five root.
A genuine local nonzero-source control also survives:
F=t^-6(X^2+a t^4), G=t^-9(X^3+3a t^4 X/2) has J=-3a^2 t^-8.
It has A=7 and first-edge/source equality w=2, NOT A=2 or A=4; treating
all equality faces as homogeneous would falsely exclude this control.
One-root reciprocal polynomials have rational primitives and are retained.
The Abhyankar pair has J(C,D)=C, not constant; the square-face steps here
use the actual Jacobian and coprime ratio 2:3, not a leading coefficient
alone. Laurent automorphisms retain J=-1 and fail the prescribed faces.
Completion f+alpha*w lacks descent; max's finite-row control has the wrong
top; the (32,48) and extreme-row controls retain nonzero J_11 and row-2
defects under the injective chart. Those four historical scripts were not
rerun and are not represented as d=6 fixtures or counterexamples.
