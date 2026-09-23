# Primary quotes (read by me, helpy pdf text mode; OCR noise marked [sic]/[ocr])

Base 6f745727. PDFs: literature/heitmann-1990.pdf (JPAA 64, pp. 35-72), heitmann-1993-corrigendum.pdf,
moh-1983-configurations.pdf (Crelle 340, pp. 140-212). Moh page render failed (pdf v1.2 CA entry); printed page = pdf page + 139;
Moh quotes are OCR text; symbols garbled by OCR are marked [ocr].

## Heitmann 1990
H1 (p.35, Introduction). "The underlying strategy is the minimal counterexample approach. We assume the
Jacobian conjecture is false and derive properties which a minimal counterexample must satisfy."
-> No formal definition of "minimal counterexample" appears anywhere in the paper (grep of all 38
   pages: the word occurs only at H1, H3, H4, H6, H7 and in unrelated index choices on pp. 55, 63, 64, 67).
H2 (p.36). "This paper attacks the same problem with a number of computational results and a computer
search which reduces the problem to exactly the same four cases. We do not have an analogue for the
reduction of degree trick and do not reprove Moh's result." ... "Theorem 2.23 is proved by hand but the
results after that require a computer search."
H3 (p.46, first use of minimality). "So F1 = beta x^i (y+zeta x^a)^j. Replacing x,y by new variables
x, y+zeta x^a, we reduce the degree of f from n = i+aj to i+j. Thus, if F has only one linear factor, we
can make a change of variable reducing the degree of f (and likewise g). In a minimal counterexample, F
will have two distinct linear factors."
H4 (p.47, Prop 1.13). "If (f,g) is a minimal counterexample to the Jacobian conjecture, we may assume N(f)
is contained in the quadrangle with vertices (0,0),(0,E),(D,E),(D-E,0). In fact the slope of any edge on
the right side is <= 1." Proof uses: translation y -> y - zeta; Props 1.3, 1.8; no further minimality.
H5 (p.48, Prop 1.14). "Let (f,g) be a minimal counterexample ... with N(f) as in Proposition 1.13. Then
N(g) is a rational multiple of N(f). It is not an integral multiple ..." Proof, last sentence: "if N(g)
were in fact an integral multiple of N(f), then the highest degree term of g would be zeta(x^D y^E)^n.
Then we contradict the minimality of (f,g) by producing a counterexample of lower degree, namely
(f, g - beta f^n)".
H6 (p.49, Notation). "For the remainder of this section and the second half of Section 2, we will assume
{f,g} is a fixed minimal counterexample as given in Proposition 1.13."
H7 (p.65). "Now suppose {f,g} is our minimal counterexample. Let deg(f) = p[gcd(deg(f),deg(g))] and
deg(g) = q[gcd ...]. Then, by Proposition 1.14, there is a polygon P such that N(f) = pP and N(g) = qP."
H8 (p.69). "Theorem 2.23. gcd(deg(f), deg(g)) >= 16."
H9 (p.70). "We submit without proof the possibilities for some of the smaller cases. Theorem 2.25. If
(D1,E1) = (12,4), (p,q) = (3k+1,2k+1). ..." then "Corollary 2.26. If deg(f), deg(g) are both less than
100, then we must have (deg(f), deg(g)) in {(64,48), (75,50), (84,56), (99,66)}." then "These are
precisely the four exceptional cases obtained by Moh [3]. He disposes of them by hand, using a reduction
of degree technique. We have no nice way to handle these cases."

## Heitmann 1993 corrigendum (JPAA 90, pp. 199-200)
C1. "The proof of Theorem 2.5 in [1, pp. 52-53], is flawed." ... "Theorem 2.5 is also quoted in the
Introduction but is not used to prove any other results and so the remainder of the article is
unaffected." -> T2.23, T2.25, C2.26 untouched.

## Moh 1983
M1 (p.143, Introduction). "There is a simple Computer program ... to determine the possible
counterexamples to the Jacobian conjecture for all polynomials of degrees less than or equal to 100. In
fact there are only very few possibilities. ... In Appendix II we give some theoretic arguments to reduce
the number of coefficients to at most 12. ... The direct computation is presented in Appendix II."
M2 (p.149, s.2 normal form). "Let f(x,y) and g(x,y) be two polynomials monic in y with deg_y f(x,y) = m,
deg_y g(x,y) = n."
M3 (Prop 5.5, printed p.186; same phrase p.183). "... then either k[x,y] = k[T_f, g] = k[f,g] or there exists an automorphism of
k[x,y] which reduces the degrees of T_f(f(x,y),g(x,y)), g(x,y) and f(x,y) simultaneously."
M4 (pp.200-201, end of s.6; the quantifier of the search). "One application ... is to solve the Jacobian
conjecture for all polynomials of degrees less than 100. For this purpose we consider a pair of
polynomials f and g with the nonrestrictive assumption that f = T_f. We shall search for the sequences
of integers {n, M1, ..., Mr} with
 (1) deg f(x,y) = m = -M1 < deg g(x,y) = n <= 100,
 (2) [ocr: "ηφι, Af, = /i-2"; illegible, presumably a non-divisibility condition],
 (3) J_{x,y}(f(x,y),g(x,y)) = 1 and the degrees of f(x,y) and g(x,y) can not be reduced simultaneously,
 (4) {n, M1, ..., Mr} is the part of characteristic data of (f,g) which are less than n-2, ..."
M5 (p.202). "The Computer program produces only the following exceptions which satisfy the necessary
numerical restrictions." Table rows (n, m): (64,48), (84,56), (75,50), (99,66). "The treatment of these
four exceptional cases will be presented in Appendix II."
M6 (App II, printed p.207). "A simple Computer program shows that the only possible counter-examples to the
Jacobian conjecture for polynomials of degrees less than 100 are of degrees (64, 68) [sic; table M5 and
Heitmann H9 give (64,48)], (84, 56), (75, 50) and (99, 66) with some special data attached." ... "We shall
apply Proposition 6.4 to the first three cases" (table after it: (16,12), (21,14), (15,10), Jacobian
column no longer 1).
M7 (App II, printed pp.210-211). "This establishes the impossibility for n = 15, m = 10, M2 = 11 and F2 = 3. All
other cases can be computed directly as above. There is no counter-example of polynomials of degrees
less than or equal to 100 for the Jacobian conjecture."
