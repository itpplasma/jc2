# Excluding the R4 double-plus-chain passport

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Research base: `b0664dfa4bbebcf6901dc052053bd4692778b660`.
Review base: `64d9bb08ad73d5e51ca739b196fe63312561f139`; exact patch digest in freeze.json.

## Claim and unchanged source

The exact original-plane R4 `mu=11,f=2,r=4` carrier cannot have
`(a,b,s,n)=(2,1,0,4)`. The four-double-fibre passport `(4,0,0,4)`
is not excluded. Unrestricted R4 and JC2 remain open.

Retain the original polynomial mate (u,v), the same smooth proper
normalizer Z, its three polar sections of positive constant pole orders
m_i summing to 11, and the complete disjoint missing primes E,E'.
Both primes are A1; in parameters w,z their actual projections satisfy

    u|E=w^4, v|E=w^6;       u|E'=U(z), deg U=4.

All individual image branches of E' are immersed. We reuse the reviewed
node allocation and local mate orders: exactly one node is on E over
u=0, with mate branch orders (6,2) and E-intersection orders (3,1);
exactly three nodes are on E', at the three simple critical points of U,
with mate branch orders (1,1). No other nodes occur. The double-plus-chain
passport distributes these four nodes as two single nodes and a pair.

Use the SAME marked stabilization tau:Z->A1_u x P1_t. Its construction
by L=omega_(Z/A1)(P_1+P_2+P_3), proved in
`../r4-node-only-mate/proof.md` with its scoped Luna review, extends
literally to double fibres: L has degree zero on the one-mark terminal
component and degree one on the two-mark component. The same normalization
sequence gives h0=2, H1=0 and global generation. A chain has two contracted
ends. Three disjoint marked image sections trivialize the resulting P1
bundle. For every label i the same divisor formula is

    tau^*(label i) = P_i + sum of terminal components with label i,  (1)

with coefficient ONE on every terminal. Each terminal has square -1,
meets its section once and no other terminal, so intersection proves
that coefficient. No new blowups, source replacement or chosen mate occur.

## 1. Complete finite constraints, including both missing curves

For a terminal component C carrying label i put k=E.C, n=E'.C.
The SAME mate restricts to a polynomial of degree m_i, with one pole.
Polynomial Riemann--Hurwitz and the node orders give

    m_i = 2k+n.                                             (2)

If its node is on E', that node contributes one to n and zero to
ramification of the component mate; all other E' intersections contribute
one to ramification, and each E intersection contributes two. If its node
is on E, its mate order is 2k for k=1 or 3, and all E' intersections are
ordinary. These give (2) separately, without treating a node as an
ordinary critical point.

Let K_i,N_i sum k,n over all terminals with label i. By (1), these are
the finite fibre multiplicities of t|E and t|E' over that label.
Both rational functions are nonconstant, because tau is an isomorphism
on the complete generic fibre and preserves their degree-four residue
fields. For any nonconstant rational map on A1, the maximum of its three
finite labelled fibre counts is positive and attained at least twice:
on its P1 completion all three counts equal its degree, except that the
unique domain infinity point can decrease at most one count. Apply this
criterion SEPARATELY to K and N. When one count is zero, take that label
as infinity; the map is a polynomial and the other two counts equal its
degree. When all counts equal its degree, its value at domain infinity
is none of the three labels.

Here is the full finite enumeration; its bounds follow from (2) and
quartic fibre degrees, not an experimental cutoff. The checker enumerates
every label, including distinct labels with equal pole order.

If the chain is over c!=0, it contains two E' nodes. Its component pole
orders are odd, since the only component critical points are the four E
points, of index three. Thus the unordered positive pole triples are
exactly (1,1,9),(1,3,7),(1,5,5),(3,3,5). Choose its middle label j.
Its two ends contribute

    K_i=(m_i-1)/2, N_i=1 for i!=j;  K_j=N_j=0.

The E-node double over 0 chooses any terminal label and k in {1,3},
with n=m_i-2k in [0,4]. The remaining E'-node double chooses any terminal
label with n in {1,2,3} and k=(m_i-n)/2 a nonnegative integer.

If the chain is over 0, name its E-node components A,B by mate orders
6,2, and the third component C. There are precisely two ordinary E'
points in this fibre in addition to its E' node. Their distribution
ell_A+ell_B+ell_C=2 gives ALL six role-labelled pole triples

    (m_A,m_B,m_C)=(6+ell_A,2+ell_B,1+ell_C).

The middle is A or B, since the E node joins A to B. The other E-node
component is terminal, contributing (k,n)=(3,ell_A) or (1,ell_B).
C is terminal with (k,n)=(0,1+ell_C). Each of the two remaining E'-node
doubles independently chooses any label with n in {1,2,3} and
k=(m_i-n)/2 a nonnegative integer.

Applying the two maximum-count tests leaves exactly the following rows,
up to equal-label swaps and interchange of the two ordinary doubles:

| Chain | Pole labels | Middle | Other double terminals | K | N |
|---|---|---|---|---|---|
| c!=0 | (1,5,5) | 1 | cusp:first 5; other:second 5,n=3 | (0,3,3) | (0,4,4) |
| c!=0 | (3,3,5) | 5 | cusp:first 3; other:second 3,n=1 | (2,2,0) | (2,2,0) |
| 0 | (6,3,2) | 6 | 6 with n=2; 3 with n=1 | (2,2,0) | (2,2,2) |

This table is a necessary source reduction, not a construction. We now
exclude its rows using the actual polynomial residue maps.

## 2. The (1,5,5) row is incompatible with u|E=w^4

Take the omitted degree-1 label as infinity; choose the cusp-terminal
label as 0 and the other label as 1. Then h=t|E is a cubic polynomial.
Its zero fibre consists of w=0 and two distinct fourth roots a,b of c;
its one fibre consists of the other two fourth roots r,s of c and one
point q over the remaining double fibre. All multiplicities are one.
Put S=a+b, P=ab, Q=rs. Since a,b,r,s are all roots of w^4-c,

    r+s=-S,       P+Q=S^2.

Equal quadratic coefficients of h and h-1 give q=2S. Equal linear
coefficients then give P=Q-2S^2, hence 2P+S^2=0. But a,b are either
opposite fourth roots, when S=0, or adjacent fourth roots, when S^2=2P.
In both cases P!=0 contradicts the required equality. This row fails.

## 3. The (3,3,5) row forces incompatible critical-value ratios

Again both residue maps are polynomials, now of degree two. Choose the
first degree-3 label as 0, the second as 1, and the degree-5 label as
infinity. The E map has zeros 0,r and ones s,t, where

    r^4=s^4=c,       t^4=d,       r!=s,

and d is the remaining E'-node double value. Equal linear coefficients
give t=r-s. Since s/r is -1,i or -i,

    d/c is 16 or -4.                                      (3)

For E', the two critical parameters over c can be put at 1,-1.
Their equal critical value forces the third critical parameter to be 0:
integrating a derivative proportional to (z-1)(z+1)(z-lambda) between
-1 and 1 gives a nonzero constant times lambda. Thus

    U(z)=c+A(z^2-1)^2,      d=c+A, A!=0.

The degree-two marked polynomial k=t|E' has k(1)=0, k(-1)=k(0)=1.
It is therefore `k=1-z(z+1)/2`, whose other zero is -2. That other
zero lies on the cusp-terminal component over u=0, so U(-2)=0.
Consequently A=-c/9 and d/c=8/9, contradicting (3).

## 4. The (6,3,2) row has an exact coprimality obstruction

Use marked values 1,0,infinity for labels 6,3,2 respectively. On E,
h=t|E is quadratic. Its zeros are 0,r over u=0,d, while its ones s,t
are two distinct fourth roots of c, where c is the degree-6-terminal
double value and d the degree-3-terminal double value. Hence r=s+t.
Opposite fourth roots would give r=0, impossible; adjacent roots give

    d=-4c,       c!=0.                                    (4)

On E', k=t|E' is rational of degree two with all three finite counts
equal to two. Normalize its critical parameters for U to 0,1,lambda,
lying over 0,c,d respectively, and scale all u-values by the same
nonzero constant to make U monic. Then

    U=z^4-S z^3+2lambda z^2, S=4(1+lambda)/3,
    c=(2lambda-1)/3, d=lambda^3(2-lambda)/3.

Equation (4) says

    F(lambda)=lambda^4-2lambda^3-8lambda+4=0.                (5)

Let a,b be the two ordinary roots of U=0. The chain degree-2 terminal
contains its E' node 0 and one such root a; its degree-3 terminal
contains the other root b. Thus k has poles {0,a} and zeros {b,lambda}.
The degree-6-terminal double contains its node 1 and one ordinary U=c
point p, which are the two points with k=1. Therefore

    a+b=S, ab=2lambda,
    p^2-(S-2)p-c=0,
    k(z)=q (z-b)(z-lambda)/[z(z-a)],
    q(z-b)(z-lambda)-z(z-a)=(q-1)(z-1)(z-p).                (6)

These are complete labelled fibre identities, including all node
multiplicities. No value at domain infinity belongs to these fibres.
Comparing coefficients in (6), without dividing by a possibly zero
expression, gives pC=D, where

    C=a-b-lambda+b lambda,    D=b lambda(a-1).

Consequently `D^2-(S-2)DC-c C^2=0`. Reducing this expression modulo
`b^2-Sb+2lambda` gives exactly

    (2lambda-1)/27 * [A-12lambda B b]=0,
    A=24lambda^3-49lambda^2+64lambda-16,
    B=2lambda^2-4lambda+3.

Since c!=0, take the quadratic norm of A-12lambda B b to obtain

    G(lambda)=384lambda^7-1696lambda^6+2480lambda^5
      -815lambda^4-1584lambda^3+2336lambda^2-1280lambda+256=0.

These displayed polynomial identities are verified exactly by check.py.
There are no common complex roots of F,G: the remainder of G modulo F is
`-6(589lambda^3-1840lambda^2-4044lambda+2294)`. Modulo 5, successive
Euclidean remainders, up to nonzero scalar factors, are

    lambda^3+4lambda+1, lambda^2+4lambda+1, 4lambda, 1.

This certifies coprimality over Q: F is monic integral, so any common
nonconstant factor can be chosen monic integral and retains positive
degree modulo 5. Thus (5) and G=0 are incompatible over C as well.
The final scalar survivor is excluded, completing the theorem.

## Evidence and remaining scope

check.py exhausts the finite necessary equations with all labels and
verifies the elimination and modular certificate. Independent polynomial
and rational-map controls calibrate the fibre-count filter and the two
critical-value ratios. These are separate controls, not a synthesized
Keller source. No degree scan is used: sum m_i=11, the node allocation,
and both actual quartic residue maps prove all enumeration bounds.

The generic rational mate control fails the A1 residue and special-fibre
contract. The present contradiction uses both actual residue maps after
same-source stabilization and retains every special fibre. The remaining
four-double passport does not enter the three-row table and stays open.
