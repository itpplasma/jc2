# m=9 residue extensions: retained versus missing primes

24 September 2026. **AUTHOR-PROOF; independent review requested.** At each
marked simple-root point, the unchanged finite normalizer contains a unique
local component over \(\Gamma_3\), and that component is retained. Its
residue map has local ramification index three. The reviewed marked-crossing
contradiction applies to a missing/boundary prime, not to this retained prime.
The global residue degree and the complete map on the fixed normalizer remain
undetermined.

## Exact claim and source

Assume the reviewed literal m=9 source hypotheses. Write
\(R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\), \(K=\operatorname{Frac}R\),
\(L=\operatorname{Frac}S\), \(\mu=[L:K]\), and let
\(Y=\operatorname{Spec}(\overline R^{\,L})\) be the unchanged finite
normalizer. The original source \(X=\operatorname{Spec}S\) is the open
Keller locus in \(Y\). Keep \(\epsilon_B\) for the coefficient of
\(\pi^*f_3\) at a prime \(B\mid\Gamma_3\), \(\delta_B\) for its residue
degree, and \(e_b(q_B)\) for pointwise ramification of its normalized
residue map. These indices are different.

For each \(i\in\{0,1\}\), let \(\alpha_i\in Z_i\) be the marked simple
root. Thus \((m_i(\alpha_i),k_i(\alpha_i))=(1,0)\), the corresponding point
\(q_i=\nu_3(\alpha_i)\) is smooth on \(\Gamma_3\), and \(\Gamma_i\) and
\(\Gamma_3\) meet transversely there. Let \(M_i\) be the actual source prime
over \(\Gamma_i\), with
\(\operatorname{ord}_{M_i}(g_i\circ\pi)=3\) and
\(\operatorname{ord}_{M_i}(dx\wedge dy)=2\).

**Claim.** There is a unique local irreducible component \(B_i\) of
\(\pi^{-1}(\Gamma_3)\) through the point \(p_i\in M_i\) over \(q_i\).
It is retained, with
\[
\epsilon_{B_i}=1,\qquad I_{p_i}(B_i,M_i)=1,
\qquad e_{b_i}(q_{B_i})=3,\qquad \delta_{B_i}\ge3.
\]
At this point the complete divisor terms satisfy
\[
\rho_{b_i}=2,\qquad \beta_{b_i}=0,\qquad
3=e_{b_i}m_i(\alpha_i)=3I_{p_i}(B_i,M_i)+T_{i,B_i,b_i},
\qquad T_{i,B_i,b_i}=0.
\]
The global primes \(B_0,B_1\) may be equal or distinct. The result does not
show \(\delta_{B_i}=3\), identify the rest of either map, or exclude any
unmarked missing prime over \(\Gamma_3\).

## Proof in the unchanged normalizer chart

The reviewed open chart for \(M_i\) has coordinates \((t,w)\),
\[
D_i=1+it+t^2w,\qquad U_i=\operatorname{Spec}\mathbb C[t,w,D_i^{-1}],
\qquad M_i=(t=0),
\]
and source form
\[
\Omega=dx\wedge dy=-\frac{t^2}{D_i}\,dt\wedge dw.
\]
The reviewed normalizer-admission result embeds this same \(U_i\) as an
open subset of \(Y\), with \(U_i\setminus X=M_i\). In particular, any
missing prime that meets \(U_i\) must equal \(M_i\).

Let \(f_3\) be a reduced equation of \(\Gamma_3\). The restriction
\((f_3\circ\pi)|_{M_i}\) has a simple zero at \(p_i\): the normalized map
from \(M_i\) to \(\Gamma_i\) is unramified there and the two target curves
meet transversely. The divisor of \(f_3\circ\pi\) on the smooth chart
\(U_i\) is effective. Its local restriction equation is therefore
\[
1=\operatorname{ord}_{p_i}((f_3\circ\pi)|_{M_i})
  =\sum_{D\ni p_i} n_D I_{p_i}(D,M_i),\qquad n_D\in\mathbb Z_{>0}.
\]
All summands are positive integers. Exactly one component \(B_i\) passes
through \(p_i\), and \(n_{B_i}=I_{p_i}(B_i,M_i)=1\). Finiteness of \(\pi\)
implies that \(B_i\) maps onto \(\Gamma_3\). It is not \(M_i\), whose
image is \(\Gamma_i\); since \(U_i\setminus X=M_i\), its generic point lies
in \(X\). Thus \(B_i\) is retained and \(\epsilon_{B_i}=n_{B_i}=1\).

Now choose local target coordinates \((f_3,g_i)\) at \(q_i\); their
Jacobian relative to \((P,Q)\) is a unit. Because \(B_i\) and \(M_i\) are
smooth and transverse, use local source coordinates \((t,v)\) with
\(M_i=(t=0)\), \(B_i=(v=0)\), and rescale \(v=f_3\circ\pi\). Put
\(\psi=g_i\circ\pi\). The full Jacobian equation on \(U_i\) gives
\[
d v\wedge d\psi=U(t,v)t^2\,dt\wedge dv,\qquad U(0,0)\ne0.
\]
The actual generic divisor order along \(M_i\) gives \(\psi=t^3h(t,v)\).
Comparing the coefficient of \(t^2dt\wedge dv\) in the last display
forces \(3h(0,0)\ne0\). Hence \(h\) is a unit at \(p_i\), and
\(\operatorname{ord}_{b_i}(\psi|_{B_i})=3\). Since \(g_i|_{\Gamma_3}\)
is a local parameter at the transverse simple intersection, this is exactly
\(e_{b_i}(q_{B_i})=3\). The degree bound \(\delta_{B_i}\ge e_{b_i}=3\)
follows.

The same calculation retains every contact term: the full pullback of
\(g_i=0\) has coefficient three on \(M_i\), and \(I(B_i,M_i)=1\).
The unit \(h\) shows that no other component meets this local branch, so
\(T_{i,B_i,b_i}=0\). Equivalently, the full-J identity has
\(\rho=2,\beta=0\) and gives \(e=\rho+1-\beta=3\); the complete divisor
restriction is \(3=3I+T\). No term is borrowed from another prime.

## Missing-prime exclusion and the precise distinction

If an actual **missing** prime \(B\mid\Gamma_3\) carries the marked
incidence \(I(B,M_i)=1\), its strict transform is a boundary component.
The reviewed blowup-history bound gives
\(r_{C_B}=\operatorname{ord}_{C_B}\Omega\ge3\), hence
\(\epsilon_B=r_{C_B}+1\ge4\). Restricting the effective divisor of
\(f_3\circ\pi\) to \(M_i\) then gives
\[
1\ge \epsilon_B I(B,M_i)\ge4,
\]
which is impossible. This is the valid scope of the reviewed
\(1\ge\epsilon_B\ge4\) argument. The missing-prime separation result gives
the same no-crossing conclusion for distinct missing primes under its stated
hypotheses.

For a **retained** prime, its generic point lies in \(X\), so \(F\) is
étale there and \(\epsilon_B=1\). The same effective-divisor restriction is
then the equality \(1\ge1\), not a contradiction. The actual open-chart
argument above shows that the marked simple-root intersection is carried by
just such a retained prime. Thus the reviewed missing-prime exclusion does
not exclude the corresponding retained residue extension.

The precise transfer that must not be made is the boundary-neighbor bound
\(r_{C_B}\ge3\): it is proved for a component of the boundary created over
the original line at infinity. A retained prime has a strict transform whose
generic point lies in the original affine source, where \(dx\wedge dy\) has
order zero; it is not one of those boundary vertices. Hence its valid
generic coefficient is \(\epsilon_B=1\), not \(r_{C_B}+1\ge4\). This
narrows the application of the existing local-rings argument to its
boundary/missing-prime hypotheses; it does not invalidate its missing-prime
conclusion.

The degree-three curve candidates
\(q_0(u)=\alpha_0+u^3\) and \(q_1(v)=\alpha_1+v^3\) are therefore
locally admissible as retained primes: if an actual \(B_i\) has
\(\delta_{B_i}=3\) and this full global profile, then its marked ramification
and all local m=9 equations agree with the forced data. This is conditional;
the source chart proves only \(\delta_{B_i}\ge3\) and the local germ, not
that either global degree-three map occurs.

If \(B_0\ne B_1\), their two retained terms in the full valuation identity
contribute \(\delta_{B_0}+\delta_{B_1}\ge6\). If \(B_0=B_1\), there is
one term \(\delta_{B_0}\ge3\) and the same map has index three at two
distinct points. For a projective normalization of genus \(g_B\), keep the
full Riemann--Hurwitz equation
\[
R_B=2g_B-2+2\delta_B.
\]
One marked index-three point costs two units; two distinct such points cost
four. For \(\delta_B=3,g_B=0\), both the one-mark map with its other
ramification at infinity and the two-mark map
\(u\mapsto\alpha_0+(\alpha_1-\alpha_0)u^3/(u^3+1)\) are compatible with
the total \(R_B=4\). Retained genus and further ramification are otherwise
uncontrolled. The complete DVR identity remains
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B;
\]
all other retained and missing prime terms remain in the sum. The former
conditional \(\mu\ge24\) uses two marked **missing** primes with
\(\epsilon_B\ge4\); it does not apply to these retained primes.

## Scope, first gap, and hostile control

**Established:** in the unchanged finite normalizer, each marked simple-root
point on \(M_i\) lies on a unique retained \(B_i\mid\Gamma_3\) with
\((\epsilon_B,I,e_b,T,\rho,\beta)=(1,1,3,0,2,0)\) and \(\delta_B\ge3\).
The corresponding incidence is impossible for a missing/boundary \(B\).

**First global gap:** compute or constrain, for the fixed \(Y\), whether
\(B_0=B_1\), each complete residue degree \(\delta_B\), the full
normalizations and branch divisors including infinity, and all other primes
over \(\Gamma_3\). A degree-three curve map or a local germ does not provide
that global extension certificate. No source-valid upper bound for \(\mu\)
or retained genus is supplied.

**Closest control:** the reviewed local-rings no-go and its source-boundary
index bound; the reviewed normalizer-admission chart; the all-root source
Jacobian/contact ledger. This result narrows the no-go to boundary/missing
primes and supplies an actual-source retained-prime adapter. It does not
exclude the m=9 carrier, remaining no-crossing missing profiles, or JC2.

**Local model, not a JC2 source.** The finite map
\(\pi_0(t,w)=(p=w,q=t^3)\) on \(Y_0=\mathbb A^2\) has degree three.
For \(X_0=Y_0\setminus\{t=0\}\), it is étale; \(X_0\cong\mathbb G_m\times
\mathbb A^1\), not \(\mathbb A^2\). The missing divisor \(M=(t=0)\) maps
to \(\Gamma_i=(q=0)\) with coefficient three, while the retained
\(B=(w=\alpha_0)\) maps to \(\Gamma_3=(p=\alpha_0)\) with
\(\epsilon_B=1\) and residue map \(t\mapsto t^3\). Its point over the
transverse intersection has \(e=3\); the pulled-back volume form
\(dp\wedge dq=-3t^2dt\wedge dw\) has order two on \(M\), and the total
ramification of the completed degree-three map is four (at zero and
infinity). This verifies the local finite-normalizer equations and the
retained/missing distinction. It is not the JC2 source or the m=9 global
normalizer, so it proves no global realization.
