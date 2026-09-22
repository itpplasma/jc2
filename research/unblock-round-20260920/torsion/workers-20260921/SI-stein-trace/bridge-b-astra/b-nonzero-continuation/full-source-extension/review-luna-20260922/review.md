# Independent audit: full-source finite-complement obstruction

22 September 2026. Fresh independent audit of the frozen full-source
extension packet. I did not edit the author packet, PLAN, proof graph, route
ledger, or any authoritative status file. The current checkout advanced after
the author commit while this audit was in progress; the audited proof and
checker bytes remain the exact frozen files below.

## Freeze and verdict

```text
AUTHOR COMMIT: e2ced7f265e611b8bf5cbb530523ca3d7ff65ada
BASE:         0ce464e80ac210e7d4d30244b19a061a627f4cc8
proof.md:     7148773ca7d8f97d6db04300b59b2b9e66d106c356998984381f1ec7835c57f1
check_extension.py:
              03cc056cc2db81f87ab64a73dc32e7dc7d539f7dcb24241ecb496f7c2a4f03e9
```

```text
VERDICT: PASS
```

This is a scoped PASS for the claimed factorization obstruction for the
explicit polynomial curve and the frozen nine-sheet based end action. It is
not a finite-Keller-source theorem, a source realization, or a JC2 result.

## Reviewed scope

I independently reconstructed, in dependency order:

1. the complete finite off-diagonal pair calculation, tangent
   transversality, and the implication from the squarefree t^5 resultant
   to the absence of triple images;
2. the literal infinity charts and all fourteen blowups, including the four
   multiplicity-one terminal blowups, boundary flags, and the resulting
   Ctilde^2=92;
3. the hypotheses, direction, and use of Nori, Proposition 3.27, on the
   actual blown-up projective surface;
4. normal meridian generation and the deduction
   pi_1(C^2 minus C)=Z;
5. the based end inclusion and its linking-number exponents in the inherited
   connector frame; and
6. the fixed word
   w=m_0*m_1^(-4)=x*y^(-1)*t^(-4), including its nontrivial frozen
   permutation image.

The scope does not assert or construct any node-by-node based van Kampen
system, finite normalization containing an original polynomial plane, Keller
coframe, source Euler/defect ledger, or global source map.

## Evidence and reconstruction

### 1. Finite pairs, nodes, and no triples

For

```text
p(T)=T^12+T^7,
q(T)=T^16+(4/3)T^11+(2/9)T^6-(4/81)T,
```

the zero-parameter case is excluded exactly: if S != 0 and p(S)=0,
then S^5=-1 and q(S)=(5/81)S != 0. On the remaining locus,
put z=S/T and u=T^5. The p-equality gives

```text
u=(z^7-1)/(1-z^12).
```

The denominator is nonzero for every admissible off-diagonal solution. The
second equality reduces, after excluding the diagonal/infinite factors, to
the displayed degree-18 polynomial (F(z)). Exact gcds give

```text
gcd(F,F')=1,
gcd(F,z(z-1)(1-z^12)(z^7-1))=1.
```

Thus there are 18 distinct valid ratios and five distinct T's for each,
hence 90 ordered normalization pairs. The (T,S) <-> (S,T)
swap is not being chosen independently: the separate exact finite-data packet
at commit `2502d3cb` reconstructs the divided-difference pair ideal, a
fixed-point-free algebraic involution, and the 90-dimensional reduced scheme.
Its SymPy resultant and Singular ideal checks both passed. This is
corroboration only; it supplies no connector or global complement relation.

The ratio-coordinate Jacobian argument is valid because T != 0, the map
(T,S) -> (u,z) is etale, and 1-z^12 != 0. At a root of F,
squarefreeness after the excluded factors makes the two equations' Jacobian
nonzero. The independent original-derivative wedge check is consistent and
coprime to (F); the Singular tangent incidence ideal is also the unit
ideal. Therefore all 90 ordered pairs are the two orderings of 45 distinct
image points, and every image point is an ordinary transverse node.

For the no-triple step, the exact resultant

```text
R(u)=Res_z(F(z),u(1-z^12)-(z^7-1))
```

is a nonzero scalar times
prod_i(u-u(z_i)), because 1-z_i^12 != 0. Its primitive part is
squarefree, so all 18 values u(z_i) are distinct. A fixed nonzero T
therefore has exactly one partner S; three parameters over one image
would give two distinct partners for the same (T). This is a valid global
no-triple argument, not a count inferred only from the genus formula.

### 2. Literal infinity resolution

Birationality and the parametrization give a degree-16 projective closure with
one point at infinity ([0:1:0]). In the chart

```text
a=p/q=v^4(1+v^5)/A(v),   b=1/q=v^16/A(v),
A(v)=1+(4/3)v^5+(2/9)v^10-(4/81)v^15,
```

the line at infinity is (b=0). I replayed the rational blowup rule used in
the checker, retaining the old boundary component exactly when its strict
transform passes through the branch. The rows are

```text
(4,16)b, (4,12)ab, (4,8)ab, (4,4)ab,
(4,20)a, (4,16)a, (4,12)a, (4,8)a, (4,4)a,
(4,5)a, (4,1)a, (3,1)ab, (2,1)ab, (1,1)ab, (1,5)a (terminal).
```

The first fourteen rows are the blowups. Their multiplicities are ten 4's
followed by four 1's. The terminal branch is smooth and transverse to the
sole boundary component; the multiplicity-one blowups at rows 10--13 are
therefore load-bearing for the Nori application. No affine point is blown up,
so with (E) the full reduced infinity boundary,

```text
Sbar \ E = C^2,
Sbar \ (Ctilde union E) = C^2 \ C.
```

The exact intersection arithmetic is

```text
sum m_b^2 = 10*16+4 = 164,
Ctilde^2 = 16^2-164 = 92,
delta_infty = 10*(4*3/2) = 60,
105-delta_infty = 45.
```

The genus identity is only a cross-check; the finite pair and tangent
calculations above establish the 45 affine ordinary nodes.

### 3. Nori, the affine group, and the based map

The exact imported statement used is Nori, Proposition 3.27 (Ann. Sci. ENS
16 (1983), p. 331): for curves (D,E) on a smooth projective surface (X)
that meet transversely, with (D) nodal and every irreducible component
(C\subset D) satisfying (C^2>2r(C)), the kernel of

```text
pi_1(X \ (D union E)) -> pi_1(X \ E)
```

is abelian (and its centralizer has finite index). The direction in the proof
is the natural inclusion of the smaller complement into the complement with
(D) restored; it is not reversed.

Here (X=\overline S), (D=\widetilde C), and (E) is the complete reduced
infinity boundary. The strict curve is irreducible, nodal with exactly 45
nodes, smooth at infinity, and transverse to (E). Its sole component has

```text
Ctilde^2 = 92 > 2*45 = 90.
```

Since (X\setminus E=\mathbf C^2) is simply connected, Nori's kernel is the
whole group

```text
G = pi_1(C^2 \ C),
```

so (G) is abelian. Meridians of the smooth locus normally generate the
complement group; the smooth locus of this irreducible nodal curve is
connected, so those meridians are conjugate. Thus abelianity makes (G)
cyclic. A reduced irreducible defining polynomial (f) gives

```text
f : C^2 \ C -> C*,
```

whose positive smooth meridian has winding number one. The resulting map
(G\to\mathbf Z) proves that the cyclic generator has infinite order and
is exactly the positive meridian. Hence (G\cong\mathbf Z), with no appeal
to node-by-node relators.

For a sufficiently large representative of the same actual end, the frozen
exterior has the literal based inclusion

```text
j : E(J) -> C^2 \ C.
```

The resolution was entirely outside the affine pair, and the inherited
connector/basepoint is unchanged. The positive cable meridian (m_1) maps
to the positive generator (m). Since the target group is cyclic, the full
based map is determined by the linking homomorphism:

```text
j_*(g)=m^(lk(g,J)).
```

The actual cable winding gives (lk(m_0,J)=4), while
(lk(m_1,J)=1), so

```text
j_*(m_0*m_1^(-4)) = m^4*m^(-4) = 1.
```

This is a relation in the global finite complement obtained from the global
Nori factorization. It is deliberately not presented as a product of the 45
local node relators, and no independent rebasing or alternate action is
introduced.

### 4. Frozen image and obstruction

The reviewed action has

```text
rho(m_1)=t=(0 1),
rho(m_0)=rho(x y^(-1))=(0 1 5 6 3).
```

Therefore (t^{-4}=1), but

```text
rho(m_0*m_1^(-4))=(0 1 5 6 3) != 1.
```

The checker reproduces this exact cycle and also includes a positive cyclic
factoring control. Consequently no homomorphism from the full finite
complement group can restrict to the frozen based end action. The conclusion
is reached before any retained/missing orbit or source Euler ledger is used.

## Required audit record

```text
VERDICT: PASS
REVIEWED SCOPE:
  The frozen explicit polynomial, all finite normalization pairs, no-triple
  and tangent tests, literal infinity resolution and intersection numbers,
  Nori Proposition 3.27 with its exact map direction, the deduction
  pi_1(C^2 minus C)=Z, and the based fixed-word obstruction.

FIRST BAD BRIDGE: none.

EVIDENCE:
  The frozen exact checker exited 0. An independent SymPy+Singular packet
  independently reconstructed the reduced 90-point pair scheme, the
  fixed-point-free swap, 45 nodes, and tangent transversality. The rational
  infinity-chart replay gives the frozen 14-row sequence and multiplicities
  [4]*10+[1]*4. Nori's primary statement/proof was checked at Proposition
  3.27, printed pp. 330--331; its hypotheses and inclusion direction match
  the constructed surface. The inherited end connector is unchanged, and
  the fixed word has trivial global image but nontrivial frozen permutation.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES:
  The reusable criterion in Section 4: for an actual irreducible nodal
  compactification transverse to the complete infinity boundary with
  Ctilde^2>2*nodes, every based end action extends exactly when it factors
  through linking number. This is an application of Nori, not a new theorem.

UNNECESSARY DEPENDENCIES:
  The checker is arithmetic support only and does not certify Nori or the
  based inclusion. The h, q_c, b, and c_inf exponent table is consistent but
  the fixed obstruction needs only m_0=4m_1 and the inherited m_0,m_1 action.

NON-CLAIMS:
  No node-by-node based van Kampen derivation; no independent rewhiskering;
  no finite Keller normalization or source realization; no Keller coframe,
  source Euler/defect ledger, universal special-infinity coverage, or JC2
  conclusion.

REOPENING CONDITION:
  Reopen if the frozen polynomial, infinity chart/boundary sequence, Nori
  hypotheses, based connector/orientation, or the parent end-action input
  changes. A proposed replacement must supply the changed map or relation,
  not merely a new finite table.
```
