# E continuation: the Bezout infinity matrix has exactly the old residue obstruction

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Pre-write main: `2dbc314378aad99caf6fd7eb84ff129325e554b6`.
No CAS, gate, Lean or independent review is claimed.

## 0. Result

Packet 06 reduced division by (Delta_q) to a finite infinity repair matrix.
The natural hope was that whole-plane polynomiality might make that matrix
surjective. It does not: its unique cokernel coordinate is EXACTLY the
already-known E residue functional (Lambda), multiplied by the base
discriminant.

Thus the Bezout/Hamiltonian route is now completely evaluated. It neither
adds nor removes the generic obstruction.

## 1. Strong finite condition for a harmless repair

At a finite omitted point (b), write
[
q=alpha+u z^e,qquad ege1.
]
Then
[
v_b(D_qr)ge v_b(r)-e.
]
To ensure
[
D_qrinmathcal F
]
at every finite omitted point it is sufficient and sharp at the valuation
level to impose
[
v_b(r)ge1-e.                                           	ag{1.1}
]

Because
[
K_q=operatorname{div}(dq)
]
has coefficient (e-1) at such a point, (1.1) is exactly the finite
condition
[
rin L(K_q+	ext{an infinity divisor}).
]
This is stronger than the (mathcal A) finite allowance
(v_bge1-2e).

## 2. Infinity repair is a canonical principal-parts problem

Let (J_infty) be the smallest effective divisor supported at the
(Q)-poles such that the forbidden infinity principal part of
[
C_f=BDelta_t f
]
from packet 06 is represented by a section of
[
L(K_q+J_infty)/L(K_q).
]

A repair (r) satisfying (1.1) and matching those forbidden coefficients
exists exactly when this principal-part class lifts through
[
L(K_q+J_infty)	o
L(K_q+J_infty)/L(K_q).                                 	ag{2.1}
]

Serre duality gives
[
H^1(C,mathcal O(K_q))
simeq H^0(C,mathcal O)^*
simeq k.
]
Therefore (2.1) has a ONE-DIMENSIONAL cokernel. Under the canonical
identification using (dq), its obstruction is the total residue
[
oxed{
sum_{ain S_infty}
operatorname{Tr}_{kappa(a)/k}operatorname{Res}_a(C_f,dq).
}                                                       	ag{2.2}
]

If (J_infty=0), there is no repair to perform and the same conclusion is
read as zero obstruction.

This is the standard full principal-parts exact sequence, with all closed
points and residue traces retained.

## 3. Evaluate the obstruction exactly

Let
[
ho(f)(alpha)
=
sum_{b:q(b)=alpha}operatorname{Res}_b(f,dq)
]
be the source residue vector in the finite value algebra
[
V=k[T]/(Delta).
]
Let (	au=operatorname{Tr}_{V/k}).

The global residue theorem gives
[
sum_{infty}operatorname{Res}(C_f,dq)
=
-	au(BDelta_t,ho(f)).                              	ag{3.1}
]

On a root (T=alpha(t)) of (Delta),
[
Delta_t(t,alpha)+Delta_q(t,alpha)alpha'=0.
]
The Bezout identity of packet 06 reads
[
ADelta+BDelta_q=delta(t),
]
so on the same root
[
B(t,alpha)Delta_q(t,alpha)=delta(t).
]
Hence
[
B(t,alpha)Delta_t(t,alpha)
=
-delta(t)alpha'(t).                                  	ag{3.2}
]

Substitute (3.2) in (3.1):
[
oxed{
sum_{infty}operatorname{Res}(C_f,dq)
=
delta(t),
	au(alpha'ho(f))
=
delta(t)Lambda(f).
}                                                       	ag{3.3}
]

All repeated source points above one value are already summed inside
(ho(f)); all distinct values and residue-field traces are retained.

Because (delta(t)
e0) in (k=mathbf C(t)),
[
oxed{
	ext{Bezout infinity repair exists}
iff
Lambda(f)=0.
}                                                       	ag{3.4}
]

## 4. Consequence

Packets 06--07 now prove that denominator clearing by the discriminant and
the source-global Hamiltonian is EXACTLY equivalent to the original bounded
one-step criterion. It supplies no hidden extra whole-plane relation.

In particular the following inference is retired:

> source-global stability of
> (I_M^{-1}(A^ee)^2), plus a polynomial Bezout inverse for
> (Delta_q), forces the bounded E correction.

It forces that correction if and only if the old distinguished residue
class already vanishes.

This is useful negative progress: the finite infinity matrix need not be
computed on unknown sources. Its only cokernel coordinate is known in closed
form.

## 5. Relation to the filtered polynomial core

Packet 05 identifies the remaining class as
[
Theta(f)in
M_B/(M_F+D_qM_A).
]
Packet 07 shows that the Bezout/Hamiltonian construction evaluates the free
generic coordinate of this class as
[
delta(t)Lambda(f).
]
Thus it does not create a second independent evaluation of (Theta(f)).

Any terminal E proof must now add genuinely new whole-plane information:
for example a source theorem killing this filtered class, or a different
source invariant whose value is incompatible with (Lambda(f)
e0).

## 6. Controls and review obligations

The localized hyperelliptic controls can have (Lambda
e0); equation
(3.3) then predicts a nonzero infinity principal-parts obstruction, exactly
as required. No plane hypothesis was used to erase it.

Fresh Luna review should verify:

1. the finite strengthening (v(r)ge1-e);
2. the divisor identification with (K_q);
3. the Serre-dual one-dimensional cokernel;
4. the sign in (3.1)--(3.3);
5. the rootwise Bezout substitution;
6. that no field trace, source trace, or source-cover monodromy is conflated.

No E closure or JC2 conclusion is claimed.
