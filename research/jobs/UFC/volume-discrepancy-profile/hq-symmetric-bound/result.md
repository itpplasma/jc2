# The $H_Q$ source-volume identity and common-pole scope

**Disposition: proved symmetric identity; scoped no-go for a joint G08
contradiction.** For an actual polynomial Keller pair and $E\in H_Q$,
the exact source-volume identity is
\[
 p=3M-A_E,
\]
where $p=-v_E(P)>0$, $M=\max(-v_E(x),-v_E(y))$, and $A_E$ is the
log discrepancy over the original source plane. Polynomial extension makes
the center a closed point at infinity and gives $p\le 2M-\rho$. In
particular, if only one source coordinate has a pole, $p\le M$; if both
pole orders equal $M$, $p\le2M-1$. A divisor polar for both outputs
belongs to neither G08 target-polar set, so the two identities cannot be
applied jointly to that valuation. G08's separate degree sums remain
compatible and do not force a contradiction.

## Proof for $H_Q$

Let $F=(P,Q)$ be polynomial on the whole original plane with
\(dP\wedge dQ=\kappa\,dx\wedge dy\), \(\kappa\ne0\). Take $E\in H_Q$:
$p=-v_E(P)>0$, while $Q|_E$ is finite and nonconstant. Put
\[
 \alpha=-v_E(x),\quad \beta=-v_E(y),\quad M=\max(\alpha,\beta)>0.
\]
Interchange the source coordinates $(x,y)$, if needed, so that
\(\alpha=M\). At the generic point of $E$, choose a uniformizer $s$ and
a parameter $t$ along $E$. Then
\[
 P=s^{-p}U(s,t),\quad U(0,t)\ne0,\qquad
 Q=Q_0(t)+O(s),\quad Q_0'(t)\not\equiv0.
\]
The term of lowest order in $dP\wedge dQ$ is the normal derivative of
the pole of $P$ wedged with $Q_0'(t)dt$. Its order is exactly
\(-p-1\); the other term has order at least \(-p\). Thus
\[
 \operatorname{ord}_E(dx\wedge dy)=-p-1. \tag{1}
\]

In the $x$-chart of the original \(\mathbb P^2\), set
\(u=1/x,\ v=y/x\). Since $Q$ is a nonconstant polynomial, it has a
pole along the generic line at infinity. The assumption that $Q|_E$ is
finite therefore excludes the generic point of that line as the center of
\(E\); the center is a closed point \((u,v)=(0,c)\). Set
\(\xi=v-c\) and \(\rho=v_E(\xi)>0\). The chart identity
\(dx\wedge dy=-u^{-3}du\wedge dv\), together with
\(v_E(u)=M\) and \(\operatorname{ord}_E(du\wedge d\xi)=A_E-1\), gives
\[
 \operatorname{ord}_E(dx\wedge dy)=-3M+A_E-1.
\]
Comparing with (1) proves
\[
 \boxed{p=3M-A_E.} \tag{2}
\]

At a closed point of a smooth surface,
\(A_E\ge v_E(u)+v_E(\xi)=M+\rho\). For example, write
\(u=s^MU,\ \xi=s^\rho V\) with units (U,V); then
\(du\wedge d\xi\) has order at least (M+\rho-1). Consequently
\[
 \boxed{p\le2M-\rho.} \tag{3}
\]
If \(\beta<M\), then (v_E(v)=M-\beta>0), so (c=0) and
\(\rho=M-\beta\), giving (p\le M+\beta\). Thus \(\beta\le0\)
implies (p\le M), and a positive gap requires (0<\beta<M). If
\(\beta=M\), then (v_E(v)=0), (c\ne0), and \(\rho\ge1\), hence
\(p\le2M-1\). The assumptions used here are specifically (P) polar and
(Q) finite nonconstant on (E), as required by (H_Q).

## G08 compatibility and exact next falsifier

G08 defines $H_P$ by $Q$ polar and $P|_E$ finite nonconstant, and
defines $H_Q$ by $P$ polar and $Q|_E$ finite nonconstant. These sets
are disjoint by their defining conditions. A common-pole divisor has
\(v_E(P)<0\) and \(v_E(Q)<0\), so both restrictions are infinite there;
it lies in neither set. In particular, neither the formula
\(k_E=-q_E-1\) on (H_P) nor \(k_E=-p_E-1\) on (H_Q) is justified
on a common-pole divisor: each formula uses a finite nonconstant residue
for the other output to obtain the exact leading differential order.
There the Keller identity only gives the chart order
\(k_E=-3M+A_E-1\), without identifying it with either \(-p_E-1\) or
\(-q_E-1\).

For distinct divisors $E_P\in H_P$, $E_Q\in H_Q$, the bounds
\(q_{E_P}\le M_{E_P}\) and \(p_{E_Q}\le M_{E_Q}\) concern different
valuations. No common $A_E$, $M_E$, or pole order may be substituted
between them. G08 gives the separate complete polar-degree identities
\[
 \sum_{H_P}q_Cd_P(C)=\mu,
 \qquad
 \sum_{H_Q}p_Cd_Q(C)=\mu.
\]
Because common-pole components are outside both sums and G08 imposes no
relation between the coordinate maxima $M_C$ and these weighted sums,
the two desired bounds are compatible with the dictionary; no joint
inconsistency follows. G08's signed degree formulas retain their
nonpositive-(m_C) terms, so they do not add the missing pointwise sign.

The exact next falsifier for the remaining $H_Q$ sign problem is a
source-valid divisorial valuation on a polynomial Keller pair with
\(P\) polar, (Q|_E) finite nonconstant, and
\(A_E<2M\) (equivalently (p>M)); it must respect the closed-center and
polynomial-extension hypotheses above. A rational full-J example with an
affine pole would only test the need for those hypotheses, not falsify the
source statement. For any proposed extension of the $H_Q$ identity to a
common-pole divisor, the immediate falsifier is failure of the required
finite nonconstant restriction, which is automatic when both outputs have
poles.

Scope: this proves the symmetric formula and the stated coordinate-pole
bounds. It does not prove $A_E\ge2M$ on all $H_Q$, assert both bounds on
one divisor, exclude common-pole divisors, or imply UFC_SIGN/JC2.
Inputs: the continuation source-volume computation at
`research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`,
and G08 at
`research/coord-20260924/strategy-execution/G08-ufc-divisor-dictionary/result.md`.

## Source-falsifier audit (T1 only)

The falsifier search remains open at the polynomial-source realization step.
The identities above reduce a putative violation to an actual polynomial
Keller pair and valuation with
\[
 p=M+\delta,\quad \delta\ge1,\quad A_E=2M-\delta<2M,
 \quad \delta+\rho\le M.
\]
For the unequal source-pole branch \(0<\beta<M\), one has
\(\rho=M-\beta\), so this necessary range is \(\delta\le\beta\); for
\(\beta=M\), it is \(\delta+\rho\le M\) with \(\rho\ge1\). The
closed-center inequality alone therefore leaves numerical profiles. It does
not realize any of them by polynomials, and the local differential-germ or
rational full-J controls do not meet the original-plane polynomial-source
hypothesis.

No source theorem in the inspected H_Q, chart, center-chain, or G08 inputs
implies \(A_E\ge2M\) on this residual range. The first missing implication
for exclusion is precisely that whole-affine-plane polynomial extension and
the Keller condition force \(A_E\ge2M\) for every such H_Q valuation (or a
stronger source restriction eliminating these residual profiles). The
alternative falsifier is one actual polynomial Keller source realizing a
residual profile with finite nonconstant \(Q|_E\), with the center closed on
the original line at infinity. No common-pole divisor is admitted, and no
H_P identity or pole order is transferred to this H_Q divisor. This is a
T1-only disposition; T2's conditional sign-to-\(\mu=1\) consumer is separate
and untouched.
