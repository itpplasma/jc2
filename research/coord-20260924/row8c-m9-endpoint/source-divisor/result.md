# m=9 source-divisor order and conditional cube obstruction

24 September 2026. **NARROWED; AUTHOR-PROOF, independent review requested.**
This sharpens the missing source-to-\(\Gamma_3\) divisor link. It does not
exclude the actual \(m=9\) carrier or construct a Keller pair.

## Exact source-side divisor order

Use the reviewed original-plane chart \(t=xy,\ B=x^3y^2=1+ts\), and one
of the two actual first-exceptional primes \(M_r\) centered at \(s=r\),
\(r\in\{0,1\}\). In its chart \(s=r+tw\),
\[
dx\wedge dy=-\frac{t^2}{1+t(r+tw)}\,dt\wedge dw.
\]
Since the unchanged source pair has \(J(P,Q)=1\),
\[
dP\wedge dQ=-\frac{t^2}{1+t(r+tw)}\,dt\wedge dw. \tag{1}
\]
The reviewed prime restriction maps \(M_r\) to the normalization of the
smooth generic locus of its image cubic \(\Gamma_r=(g_r=0)\). Its
parameterization is birational and immersive generically: the coordinates
have degrees two and three, so they generate the parameter field, and the
derivative is nonzero away from finitely many parameters.

Near the generic point of \(M_r\), take target coordinates \((X,Z)
=(P,g_r(P,Q))\). The target Jacobian of \((X,g_r)\) with respect to
\((P,Q)\) is \(\partial_Yg_r\), nonzero generically on \(\Gamma_r\).
Thus (1) implies that the Jacobian of \((X,Z)\) with respect to \((t,w)\)
has exact \(t\)-order two. Write \(Z=t^k u(t,w)\), where \(u(0,w)\) is
nonzero generically; \(Z\) vanishes on \(M_r\). Also
\(X_w(0,w)\ne0\) generically. The leading term of
\(X_tZ_w-X_wZ_t\) is
\(-kX_w(0,w)u(0,w)t^{k-1}\), nonzero in characteristic zero.
Its order is therefore \(k-1\). Comparing with order two gives
\[
\boxed{\operatorname{ord}_{M_r}g_r(P,Q)=3.} \tag{2}
\]
This uses the full exact Jacobian and actual primes. It is a divisor-order
calculation; it does not use a higher-coefficient recurrence.

In the reviewed \(m=9\) coordinates, set
\[
H(X,Y)=(Y-\theta X-\zeta)^2-
\lambda^2(X-\beta_0)(X-\beta_0-a)^2,
\quad a=3(\beta_1-\beta_0)/4,
\quad \kappa=\lambda^2(\beta_1-\beta_0)^3/16\ne0.
\]
Then \(g_0=H\), \(g_1=H+\kappa\), so (2) yields
\[
\operatorname{ord}_{M_0}H(P,Q)=3,\qquad
\operatorname{ord}_{M_1}(H(P,Q)+\kappa)=3. \tag{3}
\]

## Conditional exclusion and exact missing link

The independently reviewed pencil calculation gives that the actual
third-component normalization \(\nu_3:\mathbb A^1\to\Gamma_3\) has
\(\varphi:=H\circ\nu_3\) nonconstant. Hence both \(\varphi\) and
\(\varphi+\kappa\) have positive degree and each has a nonempty finite
zero divisor.

If a source-normalizer theorem showed that **every** point and multiplicity
in both zero divisors is accounted for by source divisors of transverse
order divisible by three, with no additional branch contributions, then
\(\varphi=f^3\) and \(\varphi+\kappa=g^3\) after rescaling by cube roots
of constants. This is impossible: for a primitive cube root \(\omega\),
\[
(g-f)(g-\omega f)(g-\omega^2f)=\kappa\ne0,
\]
so all three polynomial factors would be nonzero constants, forcing
\(f,g\) constant. Thus an exhaustive tripling correspondence would
exclude \(m=9\).

The reviewed data prove only (3) for the two named primes. They do not show
that these exhaust the divisors over \(g_0=0\) and \(g_1=0\), or identify
all their intersections with the third boundary component. Other source
branches over either target fiber can contribute to the finite divisors of
\(H\circ\nu_3\) and \((H+\kappa)\circ\nu_3\) with multiplicities not
controlled by (2). The missing invariant is precisely the complete
normalizer correspondence, including all branches and their transverse
orders, from \(\Gamma_3\cap\Gamma_i\) to source divisors above \(\Gamma_i\).
Consequently the conditional cube contradiction is not an unconditional
exclusion.

As a target-only check that this multiplicity condition does not follow
from the cubic equations and Chau leading ratio, take
\(\lambda=1,\theta=\zeta=0,\beta_0=0,\beta_1=1,\alpha=-3/4\), and the
birational polynomial curve \((p,q)=(z^2,z^3+z)\). Then
\[
H(p,q)=\tfrac72z^4+\tfrac7{16}z^2,
\qquad H(p,q)+\tfrac1{16}
=\tfrac72z^4+\tfrac7{16}z^2+\tfrac1{16}.
\]
Both have degree four, not divisible by three. This is only a target-curve
control: it has no source pair, full Jacobian, or complete normalizer, so it
does not challenge (3).

## Checkpoint status and limits

The assigned endpoint remains **OPEN**. The source-divisor argument narrows
the first gap from a generic intersection budget to an all-branches,
transverse-order correspondence capable of enforcing (or refuting)
tripling on both fibers. It does not establish that correspondence. The
separate [displayed-scope control](../subclaim-formal/displayed-scope.md)
passes the three reviewed displayed Jacobian coefficients and both prime
restrictions, but its exact Jacobian has a nonzero \(t^{-2}\) residual; it
is not a full-J or full-premise model. The [reviewed pencil result]
(../subclaim-pencil/result.md) remains unchanged.

**Closest controls:** the reviewed two-cubic curve control and the
displayed-scope Laurent control realize the coefficient-level \(m=9\)
equations; neither is an actual Keller source. The closest hostile
source-intersection audit identifies the same missing divisor bridge and
shows that the current all-prime ledger and G17 inputs do not provide it.

**Non-claims:** no actual \(m=9\) Keller source is constructed; no
full-premise formal completion is claimed; no \(m=9\) exclusion, unrestricted
JC2 result, affine-fiber count, all-prime capacity argument, G17 transfer,
or scalar Euler argument is supplied.
