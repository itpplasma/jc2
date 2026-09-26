# Plane adjunction turns the retained cofactor identity into a pointwise ledger

25 September 2026. **NON-DEGREE DIVISOR RELATION; m=9 profile remains open.**
On the same actual retained source-plane factor as the reviewed cofactor
identity, plane adjunction gives an equality of effective divisors. Away from
the source line at infinity and the two target-node fibers, it forces the
residue map to be unramified and the factor to have neither a singular branch
nor a cofactor intersection. The seven forced defects are retained explicitly
at their actual points. This does not determine their global prime partition
or exclude the m=9 carrier.

## Frozen input and hypotheses

Fix one actual Keller pair and one factor from the reviewed adapter:
\[
J(P,Q)=1,\qquad G(P,Q)=Q^2-P(P+1)^2=f_BK_B,
\]
where \(f_B\) is reduced irreducible, occurs with multiplicity one, and its
projective plane closure \(C_B\) has degree \(d\). Write \(k=\deg K_B\),
let \(\nu:\bar B\to C_B\) be the normalization, and use the same finite map
\(q_B:\bar B\to\mathbb P^1_z\) of degree \(\delta\), with
\((P,Q)=(z^2,z^3+z)\). All statements below are conditional on this actual
same-source adapter; no polynomial pair is constructed here.

Let \(H=\nu^*(C_B\cap L_\infty)\), retaining the full intersection orders
with the source line at infinity. Plane adjunction defines an effective
adjunction/conductor divisor \(A\) on \(\bar B\) by
\[
\operatorname{div}(\eta_B)=(d-3)H-A.
\]
Locally, the coefficient of \(A\) is the conductor order of the branch; it
is zero on a smooth affine branch. Homogenize \(K_B\) to degree \(k\), and
let \(Z_K\) be the divisor cut out by that homogeneous cofactor section on
\(C_B\), pulled back to \(\bar B\). This is effective and includes every
cofactor zero, with its actual multiplicity, both at finite source points and
at infinity. Consequently
\[
\operatorname{div}(K_B|_{\bar B})=Z_K-kH.
\]
In particular, if \(K_B\) factors into other source components and a
residual factor, \(Z_K\) keeps all their intersections with \(C_B\); no
component or multiplicity is dropped.

## Complete pointwise relation

Use the reviewed identity
\[
\operatorname{div}(\eta_B)-\operatorname{div}(K_B|_{\bar B})
 =R_q-E_+-E_-,
\]
where \(R_q=\sum_b(e_b-1)[b]\) is the complete ramification divisor and
\(E_\pm=q_B^*[\pm i]\) are the two complete node fibers, including every
point and multiplicity. Substitution of the two plane-divisor formulas gives
the non-degree relation
\[
\boxed{R_q+A+Z_K=E_++E_-+(d+k-3)H.} \tag{1}
\]
Every term in (1) is a divisor on this one normalization. In particular,
\(A\) retains singular-branch defects, \(Z_K\) retains all intersections
with the complete cofactor, and \(H\) retains every source-infinity order.

At any point \(b\), writing \(h_b=\operatorname{ord}_b(H)\),
\(a_b=\operatorname{ord}_b(A)\), \(c_b=\operatorname{ord}_b(Z_K)\), and
\(\iota_b=1\) if \(q_B(b)\in\{i,-i\}\) (zero otherwise), the coefficient of
\(E_++E_-\) at \(b\) is \(e_b\iota_b\), so (1) reads
\[
\boxed{e_b-1+a_b+c_b=e_b\iota_b+(d+k-3)h_b.} \tag{2}
\]
This retains both node fibers separately through their full supports: at an
affine point over either node, \(h_b=0\), so \(a_b+c_b=1\); the fiber
coefficient \(e_b\) cancels the ramification contribution \(e_b-1\). At an
affine point over neither node, \(e_b-1=a_b=c_b=0\). Thus all finite
unmarked ramification,
singular-branch defects, and intersections with other actual components are
excluded away from the two node fibers; this conclusion uses the same
cofactor and curve, not a selected list of factors.

For every forced marked point \(b\), the reviewed adapter has \(e_b=3\) and
the mark is outside both node fibers. Equation (2) therefore keeps its
positive defect as
\[
2+a_b+c_b=(d+k-3)h_b. \tag{3}
\]
In particular every such mark lies over source infinity, and its full
intersection order there pays for the forced \(+2\), the adjunction defect,
and any cofactor contact. No sign is assigned to an unmeasured term and no
marked defect is deleted. For every remaining point over infinity, including
unmarked points and points over either node, (2) is the retained order ledger;
its \(h_b\), \(a_b\), \(c_b\), \(e_b\), and node indicator must all be supplied by the
same source pair.

## Degree check and exact scope

Taking degrees in (1) gives
\[
2g_B-2+2\delta+\deg A+dk
 =2\delta+(d+k-3)d,
\]
which reduces to \(2g_B-2+\deg A=d(d-3)\), the plane-curve genus/adjunction
formula. Thus the sum alone gives no additional degree or RH bound. The
information gained is the pointwise equality (2), especially its vanishing
away from source infinity and the two node fibers. It constrains the support
and orders of every component intersection on the same actual factor, but
the evidence does not provide the infinity orders or the global partition
needed to turn it into an m=9 exclusion.

**First remaining bridge:** compute or bound \(H,A,Z_K\) pointwise at all
infinity points for one unchanged exact Keller pair, with the seven marked
points assigned to its actual factors and all other factors retained. No
such simultaneous source estimate is present in the frozen evidence. This
result proves neither realizability of a divisor table nor a contradiction
for every admissible partition; it makes no m=9 or JC2 conclusion.
