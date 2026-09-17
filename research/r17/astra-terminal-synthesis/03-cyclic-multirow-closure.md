# Cyclic multi-row closure, explicit inverses, and the exact remaining transfer

17 September 2026. AUTHOR-PROOF for the compositions below; independent review pending. The external one-line theorem is QUOTED-CHECKED at its exact hypotheses. Terminal JC2: OPEN. No novelty claim is made.

## 1. Shorter intersection proof inside the original cyclic connection

In note 02 the exact scalar equation is

    d*f*(p-x)*q_x-[f+(p-x)*f']*q=-kappa*f.

The finite-pole calculation and the original polynomial lattice give q in C[p,x]. At any root a of nonconstant f, that calculation also gives q(a,p)=0 identically. On the other hand, substituting p=x in the displayed POLYNOMIAL identity gives

    f(x)*(q(x,x)-kappa)=0,

hence q(x,x)=kappa. Evaluating at x=a contradicts q(a,a)=0. Thus simultaneous regularity at the intersecting divisors x=a and p=x supplies a shorter proof of polynomial nonexistence. This does not apply to q=x/p in the sharp rational control: evaluation at their intersection is then not licensed. The highest-x and highest-p proof in note 02 remains an independent algebraic route and still proves the stronger rational degree obstruction.

## 2. Precise external tool consumed

Janusz Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1 (19 May 1993), Theorem 1.1: over an algebraically closed field of characteristic zero, a polynomial plane map with nonzero constant Jacobian that is injective on one affine line is a polynomial automorphism.

Primary source: https://arxiv.org/pdf/alg-geom/9305008 . Both pages were read, including rendered pages, on 17 September 2026. Its proof uses Abhyankar-Moh and the Newton-polygon homothety theorem, stated there as Theorem 2.1 with references to Abhyankar and Lang. The field, Jacobian and line-injectivity hypotheses are checked below; none is replaced by a generic or local injectivity hypothesis. The one-line implication is quoted, not claimed as a new proof in this packet.

## 3. Complete arbitrary-rank, arbitrarily many-row classification

**Theorem C.** Let d>=2, P in C[x,y^d], and Q in C[x,y] satisfy J(P,Q)=kappa!=0. Then there are a nonzero constant a and polynomials B,h in C[t] such that

    P=a*x+B(y^d),
    Q=(kappa/a)*y+h(P).                              (C1)

In particular every such pair is a polynomial automorphism. There is no bound on the number of powers of y^d, on total degree, or on the degree of the mate.

**Proof.** On y=0, P_y=0. The Jacobian equation gives

    P_x(x,0)*Q_y(x,0)=kappa.

Both factors are polynomials in x, so P(x,0)=a*x+b with a!=0. Therefore x -> (P(x,0),Q(x,0)) is injective. Theorem 1.1 applies to the actual original plane map.

Project Q to character one under y -> zeta*y as in note 02:

    Q1=(1/d) sum_(zeta^d=1) zeta^(-1) Q(x,zeta*y).

Then Q1=y*S(x,y^d) is polynomial and J(P,Q1)=kappa. The same affine first restriction makes (P,Q1) injective on y=0, so Theorem 1.1 applies separately to this map too. Since Q1 is a coordinate of a polynomial automorphism, it is irreducible. Its displayed factorization therefore forces S=c in C*. Thus Q1=c*y and c*P_x=kappa. Integrating in x, and retaining the invariance of P, gives

    P=a*x+B(y^d), a=kappa/c.

Use the explicit polynomial coordinates (U,Y)=(P,y), with x=(U-B(Y^d))/a. In these coordinates J(P,Q)=kappa becomes partial_Y Q=kappa/a. Consequently Q=(kappa/a)*y+h(P). This proves (C1), without invoking a centralizer theorem or assuming the original Q equals its character projection. QED.

## 4. Explicit construction and all four inverse identities in this sector

For a given pair in Theorem C, extract

    a=P_x,
    B(y^d)=P(0,y),
    h(U)=Q((U-B(0))/a,0).

These operations use only polynomial substitution and division by nonzero constants. Set

    Y(U,V)=(a/kappa)*(V-h(U)),
    X(U,V)=(U-B(Y(U,V)^d))/a.                        (C2)

From (C1), direct substitution gives separately

    Y(P,Q)=y,
    X(P,Q)=x,
    P(X,Y)=U,
    Q(X,Y)=V.

These are unconditional for the inputs satisfying Theorem C, not for arbitrary RNS inputs. The checker verifies four cyclic multi-row families with nontrivial h, in addition to the other automorphism controls.

## 5. Actual consequence for the RNS search

A hypothetical RNS pair has nondivisible total degrees r(u+v), s(u+v), with coprime r,s>1. Theorem C excludes it whenever one first coordinate belongs to C[x,y^d] for some d>=2; the exchanged-variable and exchanged-component versions apply as well.

Indeed the theorem makes the first component affine in x, whereas an RNS first component has x-degree ru>=2. Thus no appeal to an unproved degree-divisibility theorem is needed for this exclusion. Arbitrarily many cyclic lower rows are excluded, not just the one-block family of note 02.

Every surviving RNS component must therefore have gcd one among its positive y-exponents, and gcd one among its positive x-exponents. For example, merely preserving all corrections in powers of y^v when v>1 cannot produce a counterexample. This is an exact support restriction, not a statement that arbitrary support admits such a symmetry.

## 6. Why the continuation is not terminal

A general U in RNS can contain x, y and arbitrary mixed terms; rectangular support does not force membership in C[x,y^d] or C[x^d,y]. Nor does the current U2 connection construct a global finite-order symmetry from its local branching. The required remaining assertion would be a LEGAL degree-lowering operation or an actual global symmetry/line-injectivity producer for those primitive mixed supports. It has not been established.

The rational family in note 02 separates original polynomiality from regularity over C(p). The multi-row automorphism P=x+y^d+y^(2d), Q=y falsifies replacing a multiple-block connection by the one-block scalar equation, but it is correctly handled by Theorem C. The mixed common-power control in note 01 retains every Jacobian-zero row while violating the proposed small power-difference cap. None of these controls is a polynomial Keller counterexample.

The RNS Wronskian bound still lacks the opposite upper bound; the general U2 lattice still lacks a simultaneous denominator-removal argument for primitive coupled rows. On the independent Poisson alternative, the integrated (4,6) controls have exact bottom differentials at arbitrary genus but zero mutual bracket. They do not fill the intervening rows, and the marked (2,3) theorem still leaves the original two-root sector. No terminal composition of these facts is asserted.

## 7. Evidence and provenance boundary

Startup main: 8176093bf1f9687b69b1d4e2d674e2fcad58d0c3. Reads included PLAN, the full active proof graph, U5 exact nonlinear rows/inverse consumer, U3 descent, U2 original-field connection, D1's local different falsifier, G1's full finite-end consumer, X1's Poisson exclusions, U4's all-genus composite endpoint control, and the marked square-free (2,3) theorem. The graph's R14 `04-native-poisson-producer.md` path returned 404 at this pinned main; its containing current-main tree did not contain that file. No missing file or deleted branch was treated as read, and no unverified decoder was used in our proofs.

The local checker is executed independently of the repository graph gate. Finite certificates are limited to their explicitly listed supports. Author proofs await an external hostile review; no main-branch status, full repository gate, or Lean theorem is promoted.
