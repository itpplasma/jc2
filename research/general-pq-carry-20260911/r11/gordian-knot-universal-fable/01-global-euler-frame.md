# R11-01: the global Keller frame, the Euler lift, and its zeros

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
Nothing here proves H9, H10 or JC2; this file fixes the global objects used by
`02` and `03` and proves the elementary structure theorems they consume.

Throughout: `P,Q in C[x,y]`, `J(P,Q)=P_x Q_y-P_y Q_x=kappa in C^*`,
`Phi=(P,Q):A^2 -> A^2`, and `1<m<n` are the coprime weights supplied by the
H6/GGV front end. Nothing below uses the front end except the two integers
`m,n>0`; every statement is valid for arbitrary coprime positive `m,n`.

## 1. The frame

Define
```
partial_P := -J(Q,-)/kappa,    partial_Q := J(P,-)/kappa,
```
i.e. `partial_P(f)=(Q_y f_x-Q_x f_y)/kappa`, `partial_Q(f)=(P_x f_y-P_y f_x)/kappa`.

**Theorem 1.1 (Keller frame).** `partial_P,partial_Q` are C-derivations of
`C[x,y]` and
```
partial_P(P)=1, partial_P(Q)=0, partial_Q(P)=0, partial_Q(Q)=1,   (1)
[partial_P,partial_Q]=0,                                          (2)
```
and `{partial_P,partial_Q}` is a free basis of the `C[x,y]`-module
`Der_C C[x,y]`, dual to `(dP,dQ)`.

*Proof.* (1) is direct substitution, e.g.
`partial_P(P)=(Q_y P_x-Q_x P_y)/kappa=J(P,Q)/kappa=1`. The transition matrix
from `(partial_x,partial_y)` to `(partial_P,partial_Q)` is `(1/kappa)` times
the adjugate of the Jacobian matrix of `Phi`, whose determinant is
`kappa in C^*`; hence the pair is a free basis. For (2): `[partial_P,partial_Q]`
is a derivation; by (1) it kills `P` and `Q`; writing any derivation `D` as
`D=D(P)partial_P+D(Q)partial_Q` (legitimate because the frame is free and dual
to `(dP,dQ)`) gives `[partial_P,partial_Q]=0`. QED

**Definition.** The *weighted Euler lift* is
```
V := m P partial_P + n Q partial_Q.                               (3)
```

**Theorem 1.2 (Euler lift).** With
```
A:=(m P Q_x-n Q P_x)/kappa,     B:=(m P Q_y-n Q P_y)/kappa,       (4)
```
one has
```
V = B partial_x - A partial_y,                                    (5)
V(P)=mP,  V(Q)=nQ,  V(Q^m/P^n)=0,                                 (6)
[V,partial_P]=-m partial_P,  [V,partial_Q]=-n partial_Q,          (7)
div V = B_x-A_y = m+n,                                            (8)
L_V(m P dQ-n Q dP) = (m+n)(m P dQ-n Q dP).                        (9)
```
Consequently `g:=C V + C partial_P + C partial_Q` is a 3-dimensional solvable
Lie algebra of polynomial vector fields on `A^2`, isomorphic to the Lie algebra
of the group `C^2 |x| C^*` acting on the target by
`(p,q) |-> (t^m p+alpha, t^n q+beta)`, and `V` is `Phi`-related to the target
weighted Euler field `E=m p partial_p+n q partial_q`.

*Proof.* (5): substitute the expressions for `partial_P,partial_Q`. (6): first
two by (1) and (3); the third by the Leibniz rule,
`V(Q^m P^{-n})=mQ^{m-1}(nQ)P^{-n}-nQ^m P^{-n-1}(mP)=0`. (7): both sides are
derivations; evaluate on `P` and `Q`. E.g.
`[V,partial_P](P)=V(1)-partial_P(mP)=-m=(-m partial_P)(P)` and
`[V,partial_P](Q)=V(0)-partial_P(nQ)=0`. Two derivations agreeing on `P,Q`
agree (Theorem 1.1). (8): expanding, the second-derivative terms cancel and
`B_x-A_y=(m J(P,Q)+n J(P,Q))/kappa=m+n`. (9): `L_V(PdQ)=(VP)dQ+Pd(VQ)=(m+n)PdQ`
and likewise for `QdP`. `Phi`-relatedness is exactly (6). QED

`(9)` is equivalent to `(8)` because `m P dQ-n Q dP=kappa(A dx+B dy)` and
`i_V(dx^dy)=A dx+B dy`; it is recorded as a sign control for the checker.

## 2. The zeros of the Euler lift

**Theorem 2.1 (zero locus and spectrum).**
```
Zero(V) = Phi^{-1}(0,0),                                         (10)
```
this set is finite, and at every `zeta in Zero(V)` the pair `(P,Q)` is a local
analytic coordinate system centred at `zeta` in which `V` is *exactly*
```
V = m P partial_P + n Q partial_Q                                (11)
```
(no higher-order terms). In particular every zero of `V` is nondegenerate with
eigenvalues `(m,n)`, `V` is analytically linearizable at `zeta`, and the
induced operator on `hat O_zeta = C[[P,Q]]` is diagonal with spectrum the
numerical semigroup
```
S(m,n) := { i m + j n : i,j in Z_{>=0} } subset Z_{>=0}.         (12)
```

*Proof.* `V=B partial_x-A partial_y` vanishes at a point iff `A=B=0` there. By
(4) this is the linear system `M w=0` with `M=[[Q_x,P_x],[Q_y,P_y]]` and
`w=(mP,-nQ)^T`; `det M=-kappa != 0`, so `w=0`, i.e. `P=Q=0` (as `m,n != 0`).
Conversely `P=Q=0` gives `A=B=0`. This proves (10). If `P,Q` had a common
irreducible factor `h`, then `J(P,Q)` would be divisible by `h` (expand
`J(hp,hq)=h[h_x p q_y+h_y p_x q-h_y p q_x-h_x p_y q]+h^2 J(p,q)`), contradicting
`J(P,Q)=kappa in C^*`; hence `Zero(V)=V(P) cap V(Q)` is finite.
`Phi` is etale because `det D Phi=kappa in C^*`; therefore `(P,Q)` are local
analytic coordinates at each point, in particular at `zeta`, where they vanish.
(11) is then the definition (3) read in those coordinates. The rest is
immediate: the linear part of (11) is `diag(m,n)`, and on `C[[P,Q]]` the
operator (11) is diagonal in the monomial basis with eigenvalue `im+jn` on
`P^i Q^j`. QED

**Remark 2.2 (first integral, foliation).** By (6) the rational function
`R:=Q^m/P^n` is a first integral of `V`; the associated foliation is defined by
the polynomial 1-form `omega=m P dQ-n Q dP=kappa(A dx+B dy)`, and its leaves
are the connected components of the fibres of `R`, i.e. of
`Phi^{-1}(C^*-orbit)` for the target `C^*`-action `t.(p,q)=(t^m p,t^n q)`. Every
leaf carries an etale map to its orbit, and `Zero(V)=Phi^{-1}(0,0)` is exactly
the base locus of the pencil, through which every fibre passes. This is used in
`03`; it is not used in `02`.

## 3. Target translation is free

**Lemma 3.1.** For `(a,b) in C^2` put `V_{a,b}:=m(P-a)partial_P+n(Q-b)partial_Q`.
Then Theorems 1.1, 1.2, 2.1 hold verbatim for `V_{a,b}` with `(P,Q)` replaced by
`(P-a,Q-b)`, and `Zero(V_{a,b})=Phi^{-1}(a,b)`. Moreover
`V_{a,b}=V-m a partial_P-n b partial_Q`, so
`V_{a,b}=B_{a,b}partial_x-A_{a,b}partial_y` with
```
A_{a,b}=A-(m a Q_x-n b P_x)/kappa,   B_{a,b}=B-(m a Q_y-n b P_y)/kappa.  (13)
```

*Proof.* `J(P-a,Q-b)=J(P,Q)=kappa`, and `partial_{P-a}=partial_P`,
`partial_{Q-b}=partial_Q`. Everything is the previous theorems applied to the
translated pair. (13) is (4) for the translated pair. QED

**Lemma 3.2 (a nonempty, unramified value exists).** There is a nonempty
Zariski-open `W subset C^2` with `Phi^{-1}(W) -> W` a finite etale covering of
degree `mu:=[C(x,y):C(P,Q)]`. For every `(a,b) in W`, `Phi^{-1}(a,b)` is
nonempty with exactly `mu` points.

*Proof.* `Phi` is dominant (`P,Q` algebraically independent because
`dP ^ dQ=kappa dx^dy != 0`) and quasi-finite, so by generic finiteness there is
a dense open `W_0` over which `Phi` is finite of degree `mu`; `Phi` is etale, so
the covering is etale and every fibre over `W_0` has exactly `mu` points. Take
`W=W_0`. QED

**Convention 3.3.** Below we always translate the target so that
`(a,b) in W`, i.e. **we assume `Phi^{-1}(0,0)` is nonempty with `mu` points**.
Lemma 3.1 shows this costs nothing: the weights `m,n`, the constant `kappa`,
the Newton polygons of `P,Q` outside the origin, the top forms, and hence the
GGV starting corner and every H6 chart datum are unchanged by a target
translation. `02` section 4 (Lemma 4.1) records exactly which terminal-contact
marks survive under that translation: all of them.

## 4. Controls

- `P=x, Q=y`: `A=-ny`, `B=mx`, `V=m x partial_x+n y partial_y`,
  `Zero(V)={(0,0)}`, eigenvalues `(m,n)`. All identities hold.
- `P=x, Q=y+x^2` (an automorphism, `kappa=1`): `A=x^2-3y`, `B=2x` for
  `(m,n)=(2,3)`; `V(P)=2x`, `V(Q)=3(y+x^2)`, `div V=5=m+n`.
- `P=x+y^n, Q=y`; `P=x+y^N, Q=y+P^k`: automorphism controls, all identities
  hold (checker).
- Abhyankar weight-(1,0) control `C=x^2y(y+1)^3, D=xy(y+1)`: `J(C,D)=C`, not a
  unit, so Theorem 1.1 does not apply; the checker verifies that the frame
  construction genuinely fails there (division by `J` is not allowed), which is
  the intended behaviour: no statement of this file is available to it.
- Zero-Jacobian composition controls (`Q=p(P)`): `J=0`, frame undefined.

## First gap

None inside this file: Theorems 1.1, 1.2, 2.1 and Lemmas 3.1, 3.2 are complete
elementary proofs. The file proves no H9/H10/JC2 statement.

## Checker

`check_r11_euler_frame.py`: independent oracle. It builds `partial_P,partial_Q`
from the *definitions* (Jacobians), not from the formulas of this note, and
verifies (1),(2),(5)-(9) symbolically on several independent polynomial
fixtures including genuine automorphisms and non-automorphism Keller-like
pairs, plus `Zero(V)=Phi^{-1}(0,0)` and the eigenvalue claim on explicit
examples.
