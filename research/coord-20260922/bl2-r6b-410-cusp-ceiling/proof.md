# Sharp cusp ceilings for birational (4,10) curves, by infinity level

MECHANISM: forgotten tool F7 (Puiseux-order cusp ceiling of `research/connector-20260923/r6-46-uniform-cusp-ceiling/`) transported from (4,6) to (4,10).

| field | value |
|---|---|
| CLAIM | Every birational polynomial pair (p,q), degrees (4,10), with a finite branch of type (2,N) has N<=17. With first odd infinity exponent j>=3 it has N<=13. With j>=5 it has N<=11. All three bounds are sharp, with explicit rational curves. N=17 occurs for exactly one curve up to affine moves, and that curve has j=1. |
| STATUS | AUTHOR-PROOF plus EXACT-COMPUTATION-SCOPED (the determinant and two Groebner unit ideals are exact; the F_p scan is only a cross-check). Unreviewed. The R6(b) consequence is CONDITIONAL on the reviewed I=1 entrance (5) of the (4,6) packet holding for (4,10). |
| BASE | `0e45682c7cd22def94ad3639b283b066cdb3e710` (origin/main +5 commits checked; none touch (4,10)) |
| CELL | FA/14-16 R6(b): (i) special (4,10), I=1, j=5; (ii) generic-infinity (4,10), I=1 |
| DEPENDS-ON | Only polynomial algebra for the lemma. Application: entrance (5) (mu=2e, cusp (2,2e-1)), as in the reviewed (4,6) and j=3 packets; the bb7 census (ECS) is used only for comparison. |
| CONTROLS | punctured-plane, Danielewski, Briancon and RK fail at s.4 line A1 (no plane Keller source/entrance); fold cusp: N=3, consistent with the bound; non-birational even pair: s.2 line C1; 3D control: s.4 line A1 (no plane curve D) |
| FIRST GAP | Generic cell still leaves e in 2..9 (e=9 is one explicit curve). The j=5 cell leaves e in 2..6. No cover or cap exclusion for these indices is attempted here. |
| NON-CLAIMS | No exclusion of any whole cell, no j-realizability beyond the examples, no statement for I>=2 or reducible D, and nothing about unrestricted JC2. The local-cusp ramification packet is NOT used. |

Novelty check: `docs/results-registry.md` has the (4,6) ceiling (line 375) and the j=3 sector (376-377); no (4,10) ceiling. The bb7 census (s.3) *declined* this route, citing "(2,9),(2,11),(2,13) occur on special (4,10)" (FA/14 s.5). A ceiling exists all the same.

## 1. Theorem C410

Let p,q in C[t], deg p=4, deg q=10, C(p,q)=C(t). At infinity write
p=sum_i a_i w^(4-i), w=q^(1/10), as in `r6-c25-a17-e5/extension.md` s.6. Let j be the first odd i with a_i!=0.
If a finite point has a branch of type (2,N), N odd, then:

    N <= 17 always;   N <= 13 if j>=3 (a1=0);   N <= 11 if j>=5 (a1=a3=0).

Closed forms (`inf_formulas.py`, q monic): a1=p3-(2/5)p4c9. For p3=c9=0 we get a3=-(2/5)p4c7. The general a3 is in check.log.
The level j is unchanged by y->y+beta x^2 once a1=0. We verified this by hand from the a3 formula, and G2 below includes h1,h2.

## 2. Proof

Move the point to t=0, subtract constants. The multiplicity-two condition forces min(ord p, ord q)=2, and ord p<=4 since deg p=4.
As in (4,6) eq. (1), take x of order two and s^2=x. The branch is (2,N) iff the other coordinate satisfies y=H(x)+O(t^N) with ord exactly N, H in C[[x]].

**Case A: ord p=2, p3!=0.** Scale t and x so p=t^2+t^3+b t^4, b!=0. Since deg q=10<N, the condition says that q is the degree<=10 truncation of H(p)=sum h_k p^k. It also says the coefficients of H(p) at t^11..t^(N-1) vanish.
The terms h1 p and h2 p^2 have degree<=8, so they give the span(p,p^2) ambiguity only. p^k starts at t^(2k) with coefficient 1.
The t^11 coefficient of p^5 is 5. Hence rows t^11, t^12, t^14, t^16, t^18 solve h5, h6, h7, h8, h9 triangularly.
For example h5=-(3b^2h3+(12b+4)h4)/5. The odd rows t^13, t^15, t^17 become linear forms in (h3,h4):

    r13 = 30b^2 h3 + 2(30b+17) h4
    r15 = -(16/5)b^2(40b+153) h3 - (1/5)(1280b^2+6052b+2839) h4
    r17 = 3b^2(136b^2+1626b+3629) h3 + (816b^3+10796b^2+29400b+12635) h4

If (h3,h4)=(0,0), the triangular solve gives q in span(p,p^2) and deg q<=8, a contradiction. So:

* N>=15 needs r13=0. The coefficients of r13 have no common root, since their gcd is a constant. So the solution line is regular for every b.
* N>=17 needs det(r13,r15)=-(646/5) b^2 (20b+3)=0. With b!=0 this forces b=-3/20.
* N>=19 needs all three 2x2 minors to vanish. Their gcd is b^2, a contradiction. Hence **N<=17** in Case A.
* j>=3 with N>=15: the ideal (r13, a1*c10, c10*z-1, b*u-1) in C[z,u,h1,h2,h3,h4,b] is the unit ideal (Groebner, G1). On the N>=15 line, a1=221/(3(80b^2+88b+85)) is never 0.
* j>=5 with N>=13 (h3,h4 free): the ideal (a1*c10, a3*c10^3, c10*z-1, b*u-1) is the unit ideal (G2).

**Case A0: ord p=2, p3=0.** Then p=t^2+b t^4 is even, and its deck involution is exactly t->-t (C1). So N is the first odd k with c_k!=0.
Birationality needs such a k<=9 (**line C1**: if q is even, both outputs lie in C[t^2]). So N<=9.
In this case a1=-(2/5)b c9, so j>=3 forces c9=0 and N<=7. Then a3=-(2/5)b c7, so j>=5 forces c7=0 and N<=5.

**Case B: ord p=3, ord q=2.** Here p∘sigma_q-p=-2p3 t^3+..., so N=3 (C3).

**Case C: ord p=4.** Then p=t^4 and q=t^2+..., with first odd coefficient d_k.
The q-involution gives sigma^4-t^4=4d_k t^(k+2)+..., so N=k+2 (C2, symbolic for k=3,5,7,9).
Birationality needs k<=9, so N<=11. With p3=p2=0, j>=3 forces c9=0 and N<=9, and j>=5 forces c7=0 and N<=7.

The cases are exhaustive. So N<=17, and N<=13 for j>=3, and N<=11 for j>=5. QED.

**Where the (4,6) proof does not transfer word for word.** In (4,6) the single final determinant (22/3)a^3 b h2 has no admissible root.
The (4,10) analogue -(646/5)b^2(20b+3) does have one. The ceiling is therefore one step above the generic count, N=15, and not below it. Cases B, C and A0 transfer unchanged.
Birationality is used only in lines C1 and C (evenness). Case A needs only deg q=10.

## 3. Sharp examples (independent oracles, `check.log` Part B)

Each curve below is checked three ways. The deck-involution order ord(q∘sigma-q) is found without the H-method. The divided-difference resultant conductor equals N-1 at a unique origin preimage (gcd(p,q)=t^2). The field gcd is s-t, so the curve is birational. The a_i come from a separate numeric inversion (`infinity_j.py`).

| N | j | p | q |
|---|---|---|---|
| 17 | 1 (a1=1105/1104) | t^2+t^3-(3/20)t^4 | -(1656/3125)t^10-(1/125)t^9+(2523/1000)t^8+3t^7+t^6 |
| 13 | 3 (a3=-11/40) | t^2+t^3+t^4 | 2t^10+5t^9+(11/2)t^8+3t^7+t^6 |
| 11 | 5 (a5=13/8640) | t^2+t^3-3t^4 | (72/5)t^10-12t^9-(19/4)t^8+3t^7+t^6 |

At b=-3/20 the N=17 kernel is one-dimensional modulo span(p,p^2), and the N=19 matrix has full rank.
So up to x->alpha x+beta, y->gamma y+h(x) with deg h<=2, and affine t, **the (2,17) curve is unique, and its infinity is generic**.

## 4. Application to R6(b), and comparison with the census

**Line A1 (entrance).** The (4,6) packet s.2 eq. (5) and the Luna-reviewed j=3 extension s.6 use the I=1 multibranch entrance: X=A2, Y smooth, M=A1 of residue degree one and index e, and cusp (2,2e-1).
We assume, as the j=3 extension does, that this entrance holds without a degree restriction. This is CONDITIONAL on that reading, which a reviewer should confirm for (4,10). Then N=2e-1, and Theorem C410 gives:

| cell | census (bb7, ECS) | ceiling (here) | residual (e,N) |
|---|---|---|---|
| generic (4,10), j=1 | e<=13, N<=25 | e<=9, N<=17 | (2,3),(3,5),...,(9,17); e=9 is the single curve above; e=8 is the 1-parameter N>=15 line (b free) |
| special j=5 | e<=11, N<=21 | e<=6, N<=11 | (2,3),(3,5),(4,7),(5,9),(6,11) |
| special j>=5 (all) | e<=(27-j)/2 | e<=6 | min of the two bounds; the census bound is stronger only for j>=17 |
| special j=3 (closed) | e<=12 | e<=7 | cross-check only; the cell is already closed |

The j=5 cell is therefore **not** excluded; it shrinks from e<=11 to e<=6.
The local-cusp ramification relation e=(s+1)l with N=2s+1 gives l=1 on this entrance, so it adds nothing and is not used.

## 5. Controls (where each argument stops)

* Non-birational (4,10): the even pair p=t^2+t^4, q=t^10+3t^8+2t^6+t^4 has field degree 2. It satisfies y in C[[x]] to all orders (involution order None in check.log), so it has no finite N. The proof stops at **line C1**, the evenness exclusion. Case A itself is degree algebra and does not produce a contradiction for a non-birational pair; it only bounds N.
* 3D control (`docs/control-normalization.md`): its nonproper set is a surface in C^3, and there is no rational plane curve D of degrees (4,10). The theorem has no input there, and the application stops at **line A1**. Nothing here proves invertibility, so there is no conflict.
* Punctured-plane C*xC pairs, Danielewski étale maps A2->Y_(l+1), Briancon (no mate), RK maps: the lemma is pure polynomial algebra and holds for their curves. Any consequence stops at **line A1**, which needs an actual plane Keller source on A2 with the smooth one-prime M=A1 entrance.
* Fold cusp W=(z^3+wz,w): its discriminant is a (2,3) cusp of degrees (2,3). That is outside the (4,10) scope and consistent with every bound.

## 6. Checks and files

`check_cusp_410.py` produces `check.log` and `checks.json` (PASS, exit 0).
Part A covers row reduction, the minors, and G1 and G2. Part B covers the three curves with independent oracles. Part C covers cases A0, B, C and the non-birational control.
`fp_scan.py` produces `fp_scan.log`, an independent deck-involution rank scan over F_2003 for all b!=0. The N=15 kernel is 3-dimensional for every b. The N=17 kernel exceeds span(p,p^2) only at b=-3/20 (=100). The N=19 kernel never does. This is a finite cross-check, not proof.
`explore.log` holds exploratory runs (`h_method.py`, `special_fiber.py`, `special_ceiling*.py`, `find_examples.py`, `rank_scan.py`).
Library: `ts.py` (series, involutions) and `inf_formulas.py` / `infinity_j.py` (a_i). All runs are under `timeout 120`.

**Review gates.** A fresh reviewer should check the triangular solve (the rows chosen for h5..h9), the regularity of the r13 line at every b, the exhaustiveness of Cases A-C, the invariance of j under the moves, and the scope of line A1 for (4,10).
**Next decisive step.** Run the j=3 cable/companion assembly (D_i<=5L_i/3, Hermite lattice, S3 homology) for the j=5 marked end at e<=6, and for generic infinity at e<=9. Treat e=9 by direct inspection of the unique (2,17) curve: its finite delta is 13 = 8 + 5.
