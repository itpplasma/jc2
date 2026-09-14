# Frozen working packet, 2026-09-14
Base read through GitHub connector: d8e46b5c2d0d591909fa0cf90309ff5564ac257f.
Task scope: post-B16 alpha=1 shifted polynomial charts; no coverage/classification theorem is used.
TERMINAL CLAIM: For b>=3, 2<=m<n, gcd(m,n)=1, b<=m+n, polynomial descended F,G with total-degree top forms (epsilon*r*w^b)^m,(epsilon*r*w^b)^n and w-degrees bm,bn, and J(F,G)=-kappa*(r+w)^(b-2), kappa!=0, prove deg_r F=m.
ESTABLISHED: finite support, formal polynomial-part high-row expansion, reviewed H3/H4 only at their scopes. No r-collapse assumed.
FIRST GAP: prove the weighted rational-companion obstruction at a first exposed edge, including repeated roots and every centralizer resonance.
PREDICTION P1 BEFORE COMPUTATION: weighted determinant equals (U*h*k'-V*h'*k)/a under r=t^a,w=t^c*v.
PREDICTION P2 BEFORE COMPUTATION: for Q of weight D=a+bc with w-leading coefficient epsilon*r, any rational homogeneous centralizer of Q is const*Q^integer; ord_r Q=1 is load-bearing.
PREDICTION P3 BEFORE COMPUTATION: a rational homogeneous companion U of weight lambda=(b-2)a-(b-1)c solving J(Q,U)=nonzero*r^(b-2) forces Q=epsilon*r*w^b. The proposed proof uses gamma=lambda/D>-1, pole bound ord_pole(N)<=e-1, the leading-w lattice at the infinity resonance, and subtraction of const*Q^gamma only when gamma is a nonnegative integer.
FALSIFIERS: a rational companion for a nonmonomial permitted weighted Q; a root-correction step with noninteger exponent in the base field; a failure of the projection/top-face interchange; any hostile control excluded despite satisfying every used hypothesis.
FORBIDDEN: finite tests imply universal theorem; rational digits imply descent; an unreviewed proof promoted to PROVED HERE; omission of negative root modes in the auxiliary cancellation; work on excluded routes.
CHECK: derive all identities in two independent ways (direct SymPy differentiation vs coefficient arithmetic); test repeated-root and infinity resonances, non-lattice countercontrol, all AGENTS hostile controls, and exact A-adic reconstruction. Finite tests are regression/falsification only.
