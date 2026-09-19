# Independent review: total-degree-two Keller component

19 September 2026. This is an independent review of the untracked Lane E
packet in 117-parameter-component-lane/. The base field is \(\mathbb C\), as
in the candidate. No assertion below concerns degree \(\ge 3\) or unrestricted
JC2.

## Verdict and frozen scope

**VERDICT: PASS.** No unsupported load-bearing implication was found in the
candidate's bounded-degree argument. The converse parameterization covers all
four quadratic-degree strata, the image argument proves irreducibility of the
underlying reduced coefficient variety, and the displayed inverse is
component-wide. The verdict is strictly scoped to total degree at most two.

**REVIEWED SCOPE:**

* the parameterization (1) of every pair \(P,Q\in V_2\) with \(J(P,Q)=1\);
* the cases \(P_2\ne0\), \(P_2=0\ne Q_2\), \(Q_2=0\ne P_2\), and
  \(P_2=Q_2=0\);
* irreducibility of the reduced coefficient locus via the irreducible source
  \(Z\) and surjectivity on closed/geometric points;
* the explicit polynomial inverse and the component-wide conclusion.

**NON-CLAIMS:** This review does not extend the parameterization to degree
\(\ge3\), does not infer anything about arbitrary Keller components, and does
not alter the unrestricted JC2 status.

The review was loaded at
HEAD=23ee7f08c977b77a1483676811768c6fb691c851; the worktree already had
unrelated dirty changes in PLAN.md, docs/proof-graph.yaml, and
docs/route-ledger.md, which were not edited. The reviewed untracked inputs
were frozen by these SHA-256 digests:

~~~text
fa4190d09db3be1893a1242d6407c1577e199cecbecb5e158d9c5ac375beac8c  research/r30-general-polar-rules/117-parameter-component-lane/degree-two-keller-component.md
acc333b3e5750e4aa1acc2ab3dcfa2a8140fe233ff1274ec198324e072e2ff3d  research/r30-general-polar-rules/117-parameter-component-lane/check_degree_two_keller_component.py
~~~

## Exact replay

The required command was run with SymPy 1.14.0:

~~~text
timeout 300 python3 research/r30-general-polar-rules/117-parameter-component-lane/check_degree_two_keller_component.py
~~~

It exited 0 and printed:

~~~text
PASS degree-two Keller component exact replay
4 independent QQ controls
~~~

The four controls include a generic quadratic pair, \(P_2=0\ne Q_2\),
\(Q_2=0\ne P_2\), and another rational-parameter pair; each had
generic_degree=1 and all four inverse identities verified. The checker is
behavioral evidence for the displayed family, not a proof of surjectivity or
irreducibility.

As an additional direct control, the independent certifier accepted the
both-affine pair

~~~text
P=2*x+3*y+5,    Q=x+2*y-2,    J(P,Q)=1,
~~~

with generic degree one and all four inverse identities. This fills a replay
coverage gap, not a proof gap in the note.

## Converse parameterization audit

Write \(P=P_2+P_1+P_0\) and \(Q=Q_2+Q_1+Q_0\). If

~~~text
P2 = a*x^2+b*x*y+c*y^2,
Q2 = d*x^2+e*x*y+f*y^2,
~~~

then the degree-two part of \(J(P,Q)=1\) is

~~~text
2(ae-bd) x^2 + 4(af-cd) x*y + 2(bf-ce) y^2 = 0.
~~~

Thus the two coefficient triples have all \(2\times2\) minors zero, so they
are proportional whenever one is nonzero. This is the first nontrivial
bridge, and it is exact; no genericity or nonvanishing top coefficient is
being silently assumed.

### \(P_2\ne0\)

Set \(Q_2=\rho P_2\) and \(R=Q-\rho P\). Then \(R\) has degree at most one,
and \(J(P,R)=1\), so its linear part \(\ell\) cannot vanish. The degree-one
part is

\[
J(P_2,\ell)=0.
\]

For \(\ell=\alpha x+\beta y\), this is the directional derivative of
\(P_2\) in direction \((\beta,-\alpha)\). Hence \(P_2\) is constant along
the kernel lines of \(\ell\), and, because it is homogeneous of degree two,

\[
P_2=A\ell^2.
\]

This implication also holds on the boundary \(\alpha=0\) or \(\beta=0\);
for example, if \(\alpha=0\), the equation forces the \(x^2\) and \(xy\)
coefficients to vanish. Therefore taking \(L=\ell\) loses no chart.

### \(P_2=0\ne Q_2\)

The symmetric argument is valid with no sign problem: take \(R=P\) (or,
equivalently, \(R=P-\rho Q\) with \(\rho=0\)). Then \(R\) is linear with
nonzero linear part \(\ell\), \(J(R,Q)=1\), and the degree-one equation
\(J(\ell,Q_2)=0\) is equivalent to \(J(Q_2,\ell)=0\). Thus
\(Q_2=A\ell^2\). This is the \(P_2=0\) branch the note summarizes as
“interchanged”; it is not an omitted case.

The \(Q_2=0\ne P_2\) branch is already included in the first argument with
\(\rho=0\), so no separate division by \(Q_2\) is needed.

### Both quadratic parts zero

If \(P_2=Q_2=0\), then \(P,Q\) are affine and the linear coefficient matrix
has determinant \(J(P,Q)=1\). Choose any \(S\in\operatorname{SL}_2(\mathbb C)\),
write \((L,T)^T=S(x,y)^T\), and express the affine pair as

\[
(P-p_0,Q-q_0)^T=M(L,T)^T,
\qquad M\in\operatorname{SL}_2(\mathbb C).
\]

This is exactly (1) with \(\lambda=0\). The supplied checker did not include
a both-affine control, but the symbolic formula and the direct control above
verify this boundary independently. One-polynomial degree drops are also
covered: when \(\lambda\ne0\), \(r=0\) makes \(P\) affine and \(u=0\)
makes \(Q\) affine; both cannot occur because \(\det M=1\). Thus the phrase
“affine degree-drop locus” should be read as the both-affine stratum
\(\lambda=0\), not as the only possible individual degree drop.

### Common coordinate form and parameter recovery

Choose \(T\) with \(J(L,T)=1\). In these coordinates every branch has

\[
P=AL^2+pL+rT+p_0,\qquad
Q=BL^2+qL+uT+q_0.
\]

Direct expansion gives

\[
J(P,Q)=2(Au-rB)L+(pu-rq).
\]

Consequently \(pu-rq=1\), so
\(M=(\begin{smallmatrix}p&r\\q&u\end{smallmatrix})\in\operatorname{SL}_2\),
and \(Au-rB=0\). Since \((r,u)\ne(0,0)\), there is a unique \(\lambda\)
with \(A=\lambda r\) and \(B=\lambda u\), which gives exactly (1). No
illegal division is used: use \(A/r\) only if \(r\ne0\), and \(B/u\)
otherwise.

## Reduced-locus irreducibility

The source

\[
Z=\operatorname{SL}_2\times\operatorname{SL}_2\times\mathbb A^3
\]

is irreducible over \(\mathbb C\) (\(\operatorname{SL}_2\) is the standard
irreducible determinant-one group). Formula (1) is a polynomial morphism and
the preceding argument is surjective on closed points of \(\mathcal K_2\).
Since its image is contained in the closed set \(\mathcal K_2\), the closure
of the image is exactly the underlying topological space of \(\mathcal K_2\).
The closure of an irreducible image is irreducible. Hence the *reduced*
coefficient variety is irreducible. This conclusion does not require the raw
Jacobian ideal to be radical; the note correctly limits the claim to the
underlying reduced locus.

The same coefficient argument over any algebraically closed extension of
\(\mathbb C\) establishes the claimed geometric-point statement. In
particular, this is stronger than checking only rational or sampled points.

## Explicit inverse and component-wide conclusion

For \(M\in\operatorname{SL}_2\),

\[
L=u(U-p_0)-r(V-q_0),\qquad
T_\lambda=-q(U-p_0)+p(V-q_0).
\]

Then \(T=T_\lambda-\lambda L^2\), and

\[
(x,y)^T=S^{-1}(L,T)^T.
\]

Every displayed operation is polynomial in \(U,V\). Substitution gives both
source identities \(x(U,V),y(U,V)\) and target identities
\(P(x(U,V),y(U,V))=U\), \(Q(x(U,V),y(U,V))=V\). Therefore each member of
the image is a polynomial automorphism, including all degree-drop strata.
Since the converse puts every closed/geometric point of \(\mathcal K_2\) in
this image, this is component-wide pointwise evidence, not a specialization
from one automorphism. The generic inverse discussion is correct; in fact it
is logically redundant after the pointwise inverse has been established, but
it correctly supplies a rational inverse over the component function field.

## First bad bridge and surviving suffix

**FIRST BAD BRIDGE:** none inside the reviewed degree-\(\le2\) theorem.

**CONDITIONAL SUFFIX THAT SURVIVES:** the entire stated suffix: the reduced
total-degree-two Keller locus is irreducible, every point is an automorphism,
and its geometric generic point is invertible and dominant. The exact checker
and finite controls remain behavioral support rather than the source of this
classification proof.

**UNNECESSARY DEPENDENCIES:** numerical/control-pair replay is not needed for
the algebraic converse or irreducibility; the generic-chart paragraph is
redundant for invertibility but useful for the generic-point formulation.

**REOPENING CONDITION:** any degree-\(\ge3\) Lane E claim requires a new
parameterization or a separately proved component argument. Nothing in this
review supplies that bridge.

No PLAN, proof graph, route ledger, frozen registry, or lane source file was
edited, and no commit was made.
