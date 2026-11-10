# Independent review of section 8 (elliptic-pencil proof of Orevkov's Proposition 4.1)

Object: `result.md` section 8 at commit 0d9f6ece1, with the data of sections 1
and 3, `check.py` and `genus.mpl`. Source: Orevkov, "Counter-examples to the
Jacobian Conjecture at Infinity" (`jci-e.pdf`), pages 20-26 read as rendered
images. Reviewer scripts: `review_valuations.py`, `review_symbolic.py`,
`review_genus.mpl`, `review_genus.sing`, `review_linear.sage`, with logs
`review_*.log`. No existing file was edited. Reviewer: fresh Opus agent,
2026-11-09, without the author's context.

## Verdict: PASS for the mathematics, REPAIR for two sentences

The proof is correct. Every step was reconstructed from the paper without
using `check.py`. Two statements around it claim more than the proof gives,
and one parenthetical is mislabelled:

1. "This ... settles the position (3,6,4) left open in section 3." The open
   question in section 3 was whether the repository rows C4/Cc10 remove that
   position, which depends on whether the point of D~ on E5 is one of the eight
   special parameters. Section 8 does not decide this. It reproves that Orevkov's
   data cannot be realized at that position, which his Proposition 4.1 already
   covered, because his Lemma 4.2 holds for every alpha2, alpha3. Repair: replace the
   sentence with "It covers every position, including alpha2=0!=alpha3 (profile
   (3,6,4)), by an argument outside the repository rows. Whether C4/Cc10 remove
   that position stays open (section 7)."
2. Step 3, "(equivalently, deg Q=90 and J(P,Q) constant would force Q linear in
   rho, of degree 30)". This is a second, valid contradiction: Q=g(rho) and
   g'(rho)J(P,rho)=1 force g' to be constant. It uses P, J and (24), however, so
   it is not equivalent to the first one, and it contradicts the sentence "the
   Jacobian and P are not used". Repair: replace "equivalently" with
   "alternatively, using P and the Jacobian".
3. Minor: "VERIFIED independently" in step 1 refers to the author's own Maple
   run, not to an independent review, and it does not identify which place lies
   on E17 and which on E6. This review supplies that identification (section (d)).

## (a) tau, sigma, rho: read from the page image, all signs agree

Page 24, rendered: t=x^-1, u=x^2y-alpha2 x-alpha3, y=x^-3(1+z)^-1,
tau=xu-1, sigma=u^3-2xyu+y+2alpha2 u+alpha3 xy-alpha2 alpha3, rho=sigma^2 tau^3.
These agree term for term with `check.py`. The Newton-polygon vertices of Fig. 23
are consistent with them: rho(x,y) has (0,0),(12,0),(21,9),(0,2), and
rho^3=(36,0),(63,27),(0,6) is the Q quadrangle for a=3. The proof uses only
that rho is this polynomial, so a sign error in the paper would change rho but
would not affect the computations below.

## (b) Boundary graph and pole orders: read, then rederived

Read (Figs. 17 and 20): the chain E11-E17-E19-E18-E16-E15-E14-E13-E12-E10-E7-E0-E1-E2-E3-E6-E5-E4
with the branch E10-E9-E8. Self-intersections: -7,-3,-1,-2,-3,-2,-2,-2,-2,-3,-4,-1,-2,-2,-4,-1,-2,-2
along the chain, and -2,-2 for E9,E8. The Q arrows are E11 (1), E19=v1~ (1) and
D~ (9). Fig. 20 gives q17=1 and q6=0. The packet's table in section 1 matches
both figures.

Rederived: from the blow-up order and the self-intersections, the centres of
sigma5, sigma6, sigma9, sigma10 and sigma12..sigma19 are forced corners. The
only free centres are those of sigma3 (alpha2), sigma4 (alpha3) and sigma11 (scaled to 1).
The chart weights follow: E4,E5,E6 = (1,1),(2,1),(3,1) in (t,u);
E11..E19 = (1,1),(2,1),(3,2),(4,3),(5,4),(6,5),(7,6),(13,11),(20,17) in (x,z).
As a check, the divisors of x and y computed from these weights are principal,
with affine parts meeting E8 (x=0) and E2, E3 or E4 (y=0, depending on the case).

Solving M q = (arrows) for the Q pencil alone (M = intersection matrix,
det -1) returns Fig. 20 exactly, except q4=q5=0 where Fig. 20 has -6,-3.
So q6=0 and q17=1 follow from Fig. 17 alone and do not depend on the anomalous
E4,E5 entries. The coefficient at the vertex (-1,1) of Q10' in Fig. 22, marked as
present, gives weight -7+6=-1 at E17, which is a third agreeing source for q17=1.

## (c) Orders of rho on the 20 curves: computed (`review_valuations.py`, `review_symbolic.py`)

At alpha=(2,5),(-3,1/2),(2,0) (alpha2!=0), (0,5) (alpha2=0!=alpha3) and (0,0):

| E | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v(rho) | -30 | -21 | -12 | -3 | 2 | 1 | 0 | -9 | -2 | -4 | -6 | 1 | -5 | -4 | -3 | -2 | -1 | 0 | -1 | -1 |

When alpha2=alpha3=0 the only change is v4=6, v5=3, because sigma then vanishes
to order 3 on E4 and E5. This agrees with `check.log`.

Symbolic alpha2, alpha3 (`review_symbolic.log`), and a fourth stratum. *This
paragraph was written by the controller on 2026-11-10 from the reviewer's
completed logs; the reviewer was interrupted before writing it.* With alpha2,
alpha3 as symbols, the orders of the table hold generically on every curve, and
the leading coefficient vanishes identically only on E4 and E5, exactly on the
curve alpha2=-alpha3^2. The sentence above is therefore incomplete. On that
curve the two tested points (-1,1) and (-4,2) give v4=4, v5=3
(`review_valuations.log`), and (0,0), which lies on it, gives v4=6. The
position (0,5) of the earlier case list is generic in this sense. On every
other curve the order of rho is the same for every alpha; in particular
v6=v17=0 and every pole order. At the two tested points the statements of (d)
and (e) were rerun and hold unchanged: the generic level meets only E6 (3) and
E17 (1) with F^2=K.F=0, no zero curve is adjacent to a pole curve, the E6
edge polynomial is s^3-c' with three distinct nonzero roots, the genus is 1 in
Maple and Singular at both points, and the linear-algebra test returns 2 and 3
at (-1,1). "All three cases" below should read "all four strata".

## (d) The generic level curve: computed

From (c) and the graph: the poles of rho are E0-E3, E7-E10, E12-E16, E18 and E19,
the zeros are E4, E5, E11, and rho has order 0 on E6 and E17. For the generic level
F, F.E6=3, F.E17=1 and F.E_j=0 for every other curve, with F^2=0 and K.F=0
(K.E_j=-2-E_j^2), so p_a=1. This holds in all three cases.

There is no base point on the boundary. The closure of sigma=0 meets only E6 (1)
and E11 (2), or E4 (3) and E11 (2) when alpha2=alpha3=0. The closure of tau=0 meets
only E4 and E11. No zero curve of rho is adjacent to a pole curve. Hence
rho: X19 -> P^1 is a morphism, and by Bertini its generic fibre is smooth. The
generic fibre is irreducible because rho|E17 has degree 1: a composite
h(r) with deg h >= 2 would make every dicritical degree divisible by deg h.
So the generic L_c is a smooth irreducible curve of genus one.

Places at infinity, identified by valuation (`review_genus.mpl`, six (alpha, c)
choices covering all three cases). In the (t,u) chart, the weight-(3,1)
initial form of rho-c is a cubic in s=u^3/t. It has nonzero constant term and
nonzero discriminant, which gives three places with ord t=3, ord u=1 at three
distinct points of E6 with s not 0 or infinity. These are general points, off
E5 and E3, each met transversally. In the (x,z) chart the weight-(7,6)
initial form is a z^7+b x^6 with ab!=0, which gives one place with ord x=7,
ord z=6 at a point of E17 with z^7/x^6 not 0 or infinity. In the plane the
E17 place lies at [0:1:0] with multiplicity 21 and the E6 places lie at [1:0:0]
with multiplicity 3 each. Since 21+3*3=30=deg rho, there are no other places.
Genus 1, irreducibility over Q and multiplicity 1 come from Maple `algcurves` (6 cases)
and Singular `normal.lib` (4 cases: (2,5),(0,5),(0,0),(-3,1/2)).

## (e) Logical steps

(i) Valid. On L_c the only places at infinity are the three E6 points and the one
E17 point. Q is a polynomial, so its polar locus lies in the boundary, and Q has
finitely many indeterminacy points there. For generic c the moving points avoid
them. Q is then regular at the E6 places (q6=0) and has a pole of order exactly
q17 x 1 = 1 at the E17 place. L_c meets no other boundary curve, so the orders of Q
elsewhere, including the base point of the Q pencil on E19 and the E4,E5 entries,
play no role.

(ii) Valid. A nonconstant function with a single simple pole would give a degree-one
map L_c -> P^1, which is impossible in genus one.

(iii) Valid but not needed. Q|L_c has exactly one simple pole, so (ii) already
contradicts. The packet's route also holds: J(rho,Q)=0, C(rho) is algebraically
closed in C(x,y) because the generic fibre is irreducible, and
C(rho) intersected with C[x,y] is C[rho].

(iv) Valid. v17(rho)=0 gives v17(g(rho))>=0, which contradicts q17=1.

Independent falsifier of the whole claim (`review_linear.sage`). The proof
implies {Q in C[x,y] : v6(Q)>=0, v17(Q)>=-1} = C[rho]. In degree <=35 over Q,
and <=65 over GF(1000003), the dimension of this space is 2 and 3, which equals
#{k : 30k<=N}, for all four test alphas. As a sensitivity control, relaxing to
v17>=-2 gives 5 at N=65, so the test detects poles of order two.

## Hypotheses and the E4/E5 entries

Section 8 uses less than Orevkov's Proposition 4.1. It needs the compactification
X19 in his normalized frame (sigma11 centre scaled to 1, alpha2 and alpha3 free),
a polynomial Q with v6(Q)>=0 and v17(Q)=-1, and nothing about P or the Jacobian.
The frame and these two orders do come from Orevkov's reduction (section 4.1),
which assumes a Keller realization of the immersion, so the entry hypothesis is
the same and the lemma is stronger. The argument does not depend on the
anomalous E4,E5 entries (see (b) and (e)(i)).

## Limits

- The intersection graph, the arrows and q6, q17 were read from the figures and
  then checked for internal consistency. Fig. 7 and the reduction in section 4.1 were
  not reconstructed.
- The checks on the generic level curve use six numerical (alpha, c) choices
  and the symbolic order computation of (c). Genericity in c follows from
  the base-point-free pencil, not from sampling. The GF(p) rank is a modular
  check.
- The linear-algebra test is bounded by degree 65 and is a falsifier, not a
  proof. The proof is the pencil argument.
