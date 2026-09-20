# Saturation dichotomy for a transverse hyperbolic seed

20 September 2026. **AUTHOR-PROOF / SCOPED ALGEBRAIC REDUCTION.**
Base inspected: `main@d557c7f9995f62cd24831be80e6cb47d1fd7353b`.

This note sharpens the saturation gap isolated in
`06-mixed-hyperbolic-assembly-audit.md`.

Let
[
B=mathbf C[x,y],
]
and let (H,Sin B) be algebraically independent. Put
[
A=mathbf C[H,S]simeqmathbf C[U,V].
]

The negative-layer assembly can produce a polynomial (Kin B) for which
[
H^mKin A.
]
The question is when such an ambient (H)-division creates a genuinely new
polynomial outside (A).

## 1. Trivial-saturation theorem

Consider the restriction map
[
ho:mathbf C[Z]longrightarrow B/(H),
qquad
Zlongmapsto ar S.
]

**Theorem.** If (ho) is injective, then
[
oxed{
A[H^{-1}]cap B=A.
}
	ag{1.1}
]

Equivalently, for every (mge0),
[
H^mKin A,quad Kin B
Longrightarrow
Kin A.
]

### Proof

Suppose
[
H^mK=F(H,S)
]
with (Finmathbf C[U,V]).

For (m>0), reduce modulo (H):
[
F(0,ar S)=0
]
in (B/(H)).

Injectivity of (ho) gives
[
F(0,Z)=0
]
as a polynomial in (mathbf C[Z]). Hence (Umid F(U,V)), so
[
F(U,V)=U F_1(U,V).
]

Cancelling the nonzero polynomial (H) in the domain (B),
[
H^{m-1}K=F_1(H,S).
]

Iterate (m) times. Then
[
K=F_m(H,S)in A.
]
QED.

Thus a nontrivial generator transition through ambient division by (H)
requires failure of injectivity on the divisor (H=0).

## 2. Exact obstruction to injectivity

If the saturation is nontrivial, there exists a nonzero
[
p(Z)inmathbf C[Z]
]
with
[
oxed{
Hmid p(S)
}
	ag{2.1}
]
in (mathbf C[x,y]).

Geometrically, (S) is algebraic over (mathbf C) on the scheme (H=0).
On every reduced irreducible component on which the image is reduced, (S)
is therefore constant.

This is the precise reason the countercontrol
[
S=Hy
]
escapes: (Sequiv0pmod H).

## 3. Nonzero-weight homogeneous consequence

Now suppose (H,S) are homogeneous for one integer grading and
[
w(S)
e0.
]

The principal ideal ((H)) is homogeneous. If
[
p(S)=sum_i c_iS^iin(H),
]
then the summands (c_iS^i) have pairwise distinct weights. Therefore every
homogeneous component separately belongs to ((H)).

A nonzero constant term is impossible, so for every nonzero coefficient with
(i>0),
[
Hmid S^i.
]

Hence failure of saturation implies

[
oxed{
Hmid S^n
	ext{ for some }nge1.
}
	ag{3.1}
]

In the UFD (B), every irreducible factor of (H) must therefore divide
(S).

If (H) is squarefree, this strengthens to
[
oxed{Hmid S.}
	ag{3.2}
]

For nonsquarefree primitive (H), (3.1) still forces the full reduced support
of (H=0) into (S=0); only multiplicities can differ.

## 4. Consequence for the finite negative-chain problem

After the first transverse seed (S) is chosen, there are only two cases.

### Case I: divisor-nonconstant seed

If
[
mathbf C[Z]	o B/(H),qquad Zmapstoar S
]
is injective, then the entire (H)-saturation is trivial. Any relation
[
H^mKinmathbf C[H,S]
]
already has
[
Kinmathbf C[H,S].
]

Therefore the specific gap that invalidated the proposed Theorem 7
disappears. In this case a two-generator Poisson closure argument can be
attempted honestly.

### Case II: divisor-constant seed

If saturation grows, then
[
Hmid p(S).
]
At nonzero seed weight this implies
[
Hmid S^n.
]

Thus all irreducible components of (H=0) occur in (S=0). The next
Hamiltonian term
[
J(H,S)
]
must then carry corresponding factor/divisibility information.

This is now the exact residual target: prove that repeated negative-layer
cancellation in Case II accumulates enough (H)-divisibility in every
Hamiltonian contribution to make the eventual constant layer impossible.

## 5. Boundary and controls

The theorem does not assume (B) is finite over (A), and it does not use
normality of the image algebra.

It is an exact statement about
[
Bcapoperatorname{Frac}(A)
]
after localizing only at (H).

The earlier control
[
H=x(1+xy),qquad S=Hy
]
lies in Case II because
[
Sequiv0pmod H.
]
Thus it does not contradict (1.1).

Weight-zero seeds require separate treatment: distinct powers of (S) no
longer have distinct weights, so (2.1) does not reduce to a monomial
divisibility statement.

**Status:** exact saturation dichotomy proved; the remaining mixed-hyperbolic
problem is reduced to the divisor-constant / (Hmid S^n) branch (plus the
separate weight-zero seed branch).
