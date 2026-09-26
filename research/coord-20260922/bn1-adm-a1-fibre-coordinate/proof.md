# Row-8c admission (a): A1 fibres from Keller data, and why they do not give v_E(f)=-1

| Card | |
|---|---|
| Claim | (1) Lemma L1: for étale F, an embedded-A1 component of F^-1(T) maps isomorphically to the normalization of T, and every branch of T is smooth. (2) Cor. 2: under (K)+Keller, NO fibre of phi=Q^2/P^3, of P^3-lam Q^2, or of F^-1(line) contains an embedded A1: routes (i) and (iii) cannot produce Gamma. (3) Route (ii) on c3 produces Gamma={y=0}, which IS an A1 component of F^-1(F(M)), with J=1 on Gamma and AMS coordinate f=y, but v_E(f)=+3. Nonconstant J blocks no line of the construction, so mechanism (a) is INADMISSIBLE as posed (no-go model c3). |
| Status | (1),(2) AUTHOR-PROOF. (3) EXACT-COMPUTATION-SCOPED (check_c3.py, two oracles). The target implication (K)+Keller => Gamma with v_E(f)=-1 stays OPEN. |
| Base commit | task base 18ce45e3; checkout HEAD edefa694 (it adds only stray packets); check_c3.py sha256 ae5c2ae60f3b23d3... |
| Cell | FA row 8c, admission adapter (C_20260923_ROW8C_ADJACENT_COORDINATE_ENTRANCE producer) |
| Removed hypothesis vs short-stub | E^2=-1 and full valence two of E (the stub). Replaced by: Keller + an A1 component of a preimage curve. |
| Mechanism | Étale pullback of immersed lines (L1), then AMS, then the pole of the AMS coordinate at E. |
| Depends on | AMS (char 0); Gwozdziewicz line injectivity (alg-geom/9305008, Thm 1.1, as reviewed in row8c-admission-max s.5); coordinate-pole lemma (row8c-stub-producer-low s.3) |
| Controls | c1 fails at L1 (J=0); c2 at L1 (formal outputs, no closed preimage curve); c3 passes L1 and AMS, fails only at step E (s.3), with J=1 on Gamma; c4 fails at "Gamma=A1" (k=2) and AMS; c5 fails at L1 (J=0); c6/3D: L1 holds, Cor. 2(iii) fails (the 3D control is injective on x=y=0 and noninvertible). The rest are in s.4 |
| Consumer | Theorem A (EM)/(DT) of row8c-admission-max, then the floors: chart even d>=24, NQ h_N>=80. NOT reached. |
| First gap | Step E: get v_E(f_Gamma)=-1 (or any pole-one coordinate) from an A1 component Gamma of F^-1(F(M)). c3 shows this needs constant J OFF Gamma, and needs data beyond (K), the E residue and étaleness near Gamma. |

## 0. Setting and a standard leading-form fact

The setting is (K) of research/autonomous-20260923/row8c-admission-max/proof.md: M is a (-1) leaf
with unique neighbour E, ord_M(omega)=2 (so ord_E(omega)=1), and F=(P,Q) is Keller with
v_M(P),v_M(Q)>=0 and v_E(P)=-2, v_E(Q)=-3. Take a local equation z of E and a
coordinate s on E. Write P=z^-2 p0(s)+..., Q=z^-3 q0(s)+.... Then
dP^dQ = z^-6 (3 p0' q0 - 2 p0 q0') dz^ds + O(z^-5).
Since ord_E(kappa omega)=1>-6, (q0^2/p0^3)'=0. So phi|E is a constant lam, and
p0=g^2/lam, q0=g^3/lam with g the residue of z*Q/P. This is the dependent (2,3) leading
form of every control. The rational function Q/P has E-pole one, but it is not polynomial.
The fact uses only ord_E(J omega)>-6, not global constancy of J. c3 has ord_E(J omega)=-2 and phi|E=1
(check_c3.py), so the fact does not separate c3 from a Keller pair.

## 1. Lemma L1 (étale pullback of an embedded line)

Let F: X=A2 -> A2 be étale (J nowhere zero). Let T be an irreducible target curve and Gamma
a component of F^-1(T) with Gamma isomorphic to A1. Then F|Gamma lifts to an ISOMORPHISM
Gamma -> T~ (the normalization of T). T~ is A1, and every local analytic branch of T is smooth.
Proof. At x in Gamma, F is a local analytic isomorphism carrying the germ of F^-1(T)
to the germ of T at F(x). The germ of Gamma is a union of branches. It is smooth and hence
irreducible, so it is one SMOOTH branch of T. Hence Gamma -> T~ exists (Gamma is normal) and is
a local analytic isomorphism, so it is étale and nonconstant. A nonconstant A1 -> T~ makes
T~ rational (Lüroth), say P1 minus k>=1 points. For k>=2 a nonconstant unit of T~ pulls back
to a nonconstant unit of C[t], which is impossible. So T~=A1. An étale polynomial map A1->A1 has
a nowhere-vanishing derivative, so it has degree one. Since Gamma maps onto T~, it passes over
every point of T, and each branch there is smooth. QED.
Use of J: only that J does not vanish at the points of Gamma.

## 2. Corollary 2: routes (i) and (iii) cannot produce Gamma

(i) phi-fibres. For c in C*, {Q^2=cP^3}=F^-1(T_c) with T_c: v^2=c u^3. T_c has a cusp
at 0, so L1 excludes any A1 component. The key-root pencil gives {P^3-lam Q^2=c}=F^-1(u^3-lam v^2=c).
For c!=0 that curve is smooth of genus one, so T~ is not A1. For c=0 it is cuspidal. Both are
excluded by L1. This needs only that F is étale; (K) is not used.
(iii) Lines (in particular the lines through the node of F(M)). Suppose T is any
smooth T~=A1 curve, for example a line, and Gamma is an A1 component of F^-1(T). By L1, F|Gamma
is injective. By AMS, Gamma is a coordinate line. After a source automorphism,
Gamma={y=0}, and Gwozdziewicz's theorem makes F an automorphism. Its inverse is polynomial,
so x and y lie in C[P,Q], and they are M-regular by (K). Then M would have a centre on X, a
contradiction. Global constancy of J enters only through Gwozdziewicz (a global Keller
hypothesis). Dimension two enters through AMS and Gwozdziewicz.
Consequence. Under (K)+Keller, an A1 component of F^-1(T) exists only when T is a SINGULAR
immersed line, that is, an immersed A1 with at least one multi-branch point. Of the three
candidate constructions only (ii) survives: T=F(M), the nodal (2,3) curve.

## 3. First checkpoint: route (ii) run exactly on c3

Control c3 (row8c-nonmonomial-poleone-max s.5): B=x^3y^2, W=x^2y, G=x(1-B),
H=W^3(B-1)^2, S=G+H, P=S^2-y, Q=S^3+S-(3/2)xy. The chart is x=B/t^2, y=t^3/B,
E: B=1+ts, M: s=tw. Output of `timeout 120 python3 check_c3.py`:
- Step A, (K) data: v_E(P,Q)=(-2,-3) with leading coefficients (s(s-1))^2 and (s(s-1))^3, and
  (P,Q)|M=(w^2,-w^3-w). v_E(x)=-2, v_E(y)=3 and v_E(S)=-1, where S is polynomial but not a coordinate.
- Step B, s.0 residue: phi|E=1, v_E(J)=-3, so ord_E(J omega)=-2>-6. This passes.
- Step C, target curve: T=F(M)=N: v^2=u(u+1)^2, a nodal (2,3) immersed line with its node at (-1,0).
  h=v^2-u(u+1)^2 has h(P|M,Q|M)=0.
- Step D, the A1 component: y divides h(P,Q) exactly, so Gamma={y=0} is a component of F^-1(N).
  F|Gamma=(x^2,x^3+x) is the same parametrization as F|M (w=-x). J(x,0)=1, so F is étale
  along the whole of Gamma and L1 applies verbatim. The cofactor R has R(x,0)=x^2+1. It meets Gamma
  exactly at the two preimages x=+-i of the node, which is the second branch that L1 predicts.
- Step E, AMS and the pole: Gamma={f=0} with f=y already a coordinate, but
  v_E(f)=v_M(f)=+3, so E and M lie in the ZERO fibre of f, not at its poles. By the
  coordinate-pole lemma (v_E(x)=-2, v_E(y)=3), every polar coordinate of c3 has an even E-pole,
  so no choice of Gamma or f can reach v_E(f)=-1.
Oracle B, independent of the series and charts: exact rational evaluation gives
h(F(x0,0))=0 and J(x0,0)=1 at 6 random x0. Direct evaluation at t=1e-6 on three s-values gives
phi=1.000000000, y/t^3=1 and x t^2=1, which confirms v_E(y)=3 and v_E(x)=-2.
Where does nonconstant J enter? J(0,y)=1-3y/2 vanishes at (0,2/3), off Gamma. Steps A-D
use J only on Gamma and at the E leading order, and c3 passes both. Step E uses no information
about J. So NO line of construction (ii) is blocked by the failure of constant J: Gamma is
produced, and it is the wrong coordinate. By the task's rule, mechanism (a) in the form
"A1 component of F^-1(F(M)), then AMS, gives v_E(f)=-1" is inadmissible, and c3 is the no-go model.
Retired implication (exact): (K) data + ord_E(J omega)>-6 + an A1 component Gamma of
F^-1(F(M)) with F|Gamma = F|M (the normalization of the nodal curve) + J nonzero and constant on Gamma
==> the AMS coordinate of Gamma has v_E=-1. This is false, as c3 shows. The version that uses
global constant J OFF Gamma is NOT retired, and it is not refuted. Under JC2 the hypotheses (K)+Keller are
vacuous (Theorem B, s.5 of admission-max: an automorphism cannot be M-regular). So no Keller
counter-model to the target implication can exist unless JC2 fails. A no-go can only be a
non-Keller model such as c3, and it retires only the local implication above.

## 4. Controls (control | failing line)

| Control | Failing line |
|---|---|
| c1 stub-producer, G^2,G^3 (J=0) | L1 (not étale anywhere; F^-1(N) is a union of G-level curves); step E is also blocked by the coordinate-pole lemma (poles divisible by 3) |
| c2 formal nonstub | L1/step D: the outputs are formal on M, and no closed curve F^-1(F(M)) exists in X. Its polynomial approximants have nonconstant J |
| c3 nonmonomial (s.3) | passes s.0, L1, steps A-D; fails ONLY at step E (v_E(y)=3). This is the no-go model |
| c4 étale C* x A1 map | L1 holds, but the component normalization omits 2 places (not A1), and the source is not A2, so AMS is unavailable |
| c5 bb2 Morrow-Ramanujam, P^3=Q^2 | L1 (J=0; the image is a cusp curve and phi is constant 1 globally) |
| c6 3D control-normalization | L1 holds in dim 3, but Cor. 2(iii) fails: the map is injective on x=y=0 and noninvertible, so the Gwozdziewicz step is dimension two. AMS is also a plane theorem |
| Danielewski étale A2->Y_(l+1) | Cor. 2(iii): the target is not A2, and injectivity on a line does not invert |
| fold cusp W=(z^3+wz,w) | L1: J=3z^2+w vanishes on the fold |
| Briançon | L1 hypothesis: there is no Keller mate |
| punctured plane C* x C pairs | AMS step: the source is not A2 |
| RK maps (rational, defined on Omega != C^2) | step D: F^-1(T) is not closed in A2, so AMS is inapplicable |

## 5. Dimension-two property, and the next bridge

Dimension two is used in AMS (embedded lines in A2 are coordinates) and Gwozdziewicz (Cor. 2(iii)).
L1 itself is dimension-free, and the 3D control shows that the line-inversion step is not.
The surviving shape is route (ii) only. A Keller proof must relate Gamma (or its node partner R)
to E through global étaleness OFF Gamma. In c3, the zero locus of J lies on x=0, which is a
concrete place to look. An example is the second sheet R through the node preimages x=+-i and its
closure at E. No such argument is claimed here, and an unproved idea is not refuted. No rho search
arose, so filters F1-F3 do not apply. check_c3.py runs in about 10 s under timeout 120. The other
components of R were not factored.
