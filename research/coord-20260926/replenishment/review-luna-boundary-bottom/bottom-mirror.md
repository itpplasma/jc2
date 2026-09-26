# Bottom nonresonance obstruction (candidate; independent Luna review required)

Source base fee96b67c543684cac7a329bba8dca8c3d714fb7. Derived from the literal
Poisson bracket {F,G}=q^2(F_q G_w-F_w G_q) on C[q,q^-1,w].
No source-transfer or external theorem is used in the finite-Laurent conclusion.

Claim. If F is a finite Laurent polynomial whose exact least q exponent is -2
and coefficient there is H=lambda*w^3*(w-1), lambda nonzero, then no finite
Laurent polynomial G with coefficients in C[w] satisfies {F,G}=1. All higher
coefficients of F are arbitrary. In particular this excludes native B2 mates
for both frozen section4A and4B families, independent of their positive rows.

Proof. Suppose G nonzero, with least exponent n and nonzero coefficient g.
If n<1, the unique lowest bracket row is q^(n-1), so
  -2H g' - n H' g = 0.
At the simple root w=1, if k=ord_1(g), the first nonzero coefficient gives
2k+n=0. Therefore n is even and nonpositive. The differential equation then
implies (g/H^(-n/2))'=0 in C(w), so g=c H^(-n/2) with c nonzero constant.
Replace G by G-c F^(-n/2). The bracket remains1, the lowest q exponent
strictly increases, and every expansion remains finite. A zero result would
already contradict bracket1. Since the least exponent increases among
integers below1, after finitely many steps it reaches n>=1.
If n>1, every bracket exponent is positive, contrary to bracket1. If n=1,
the unique constant row is -2H g'-H'g. Both H and H' are divisible by w^2,
so this row cannot equal1. Contradiction.

Scope. This rules out finite polynomial-in-w Laurent mates, including B2.
It does not rule out rational coefficients in w or arbitrary nonnative plane
mates. Native membership of subtracted powers follows from native F; the
proof in fact takes place in the larger Laurent polynomial ring. Top support
may grow during subtraction, but this is irrelevant to strictly increasing
integer minima and finite termination.

Controls for the mechanism. Removing the simple-root hypothesis permits
F=w^4/q^2=(w^2/q)^2; the kernel coefficient w^2/q has odd bottom -1 and
cannot be subtracted as an integer power of F. This is a control against the
normal-form argument, not a bracket1 example. Removing the repeated-root
endpoint obstruction gives F=w/q^2,G=-q and {F,G}=1; H=w no longer has
common divisor with H'. A rational-in-w mate for just H/q^2 is
G=-q/(lambda*w^2), directly giving bracket1; it is not a Laurent polynomial
in the stipulated coefficient ring and fails native membership.

Two Astra workers independently reconstructed the argument on receipt and
reported no gap. Their checks are evidence only; fresh Luna review and
controller promotion remain required. A dedicated bottom-coupling worker
will supply the durable job artifact and independent exact controls.
