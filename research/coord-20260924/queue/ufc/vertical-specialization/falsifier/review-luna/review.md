# Independent review: UFC vertical-specialization falsifier

**VERDICT: PASS WITH SCOPE.** The exact rational-control calculation is
consistent for (n=2,3). Its minimal pencil resolution has one affine
component and no vertical components over the chosen finite value, so (2)–(4)
are vacuous. This checks the lattice identities in these cases; it does not
test any nonempty vertical-coefficient vector or make an actual-source claim.

## Freeze and provenance

The declared base commit
`3450a34d4f6a132eb9520a61b72d3ab3b33fd60b` exists. The output hashes for
`result.md` and `falsifier.py`, and the combined owned-patch digest, match the
manifest. All listed inputs match the working tree except
`docs/proof-graph.yaml`; at the declared computation base its hash is exactly
the frozen value `2091040151fdfb6ad0bc8f71d78b9059d7cd971dfa4180026110c71191298c61`.
Thus the discrepancy is later working-tree change, not a mismatch with the
frozen base. The two packet-base commits also exist. No authoritative files
were changed.

## Independent reconstruction

For (p=4\alpha/3),
\[
t^4-pt^3+1=(t-\alpha)^2(t^2+2\alpha t/3+\alpha^2/3),
\]
using \(\alpha^4=3\). The quadratic roots are
\(\rho_\pm=\alpha(-1\pm\sqrt{-2})/3\); their sum and product are
\(-2\alpha/3\) and \(\alpha^2/3\), and (G_p(p)=1). In the finite-fibre
equations, (s^n=nG_p(t)/(p-t)), the order at (t=p) is (-1), not
divisible by (n). The Kummer polynomial is therefore irreducible over
\(\bar K(t)\), so there is one geometrically irreducible affine component,
of multiplicity one.

The local infinity substitutions independently give the claimed limits.
For (n=2), (z^2P^*\to(1+2w)/(2w)), the next direction
\(w=-1/2+z\lambda) has (zP^*\to-2\lambda), and the terminal direction
\(w=-1/2+z^2r) has (P^*\to-2r). For (n=3),
\(zP^*\to(1+3w)/(3w)), and (w=-1/3+zr) gives
\(P^*\to-3r). The intermediate generic directions are poles; terminal
directions are finite and nonconstant. Together with the strict boundary
curves (D_0,E_\infty), these account for the finite-valued horizontal
boundary. The (Q=0) divisor maps to the pencil value infinity. No boundary
component over this finite (p) is vertical on the stated minimal
resolution; hence \(\mathcal V_p=\varnothing\), and the (c_V)-vector is
empty. This conclusion is specific to this value and resolution.

Kummer ramification at a place of order (m) has \(\gcd(n,|m|)\) points,
each of index \(n/\gcd(n,|m|)\). The orders at the special fibre are
\((2,1,1,-1,-3)\). Their total ramification is 4 for (n=2), giving
normalization genus 1, and 8 for (n=3), giving genus 2. The double root at
\(\alpha\) gives a node for (n=2) and a \((2,3)\) cusp for (n=3\), each
with delta invariant one. The generic orders \((1,1,1,1,-1,-3)\) give genus
2 and 3, respectively. Flatness of the resolved pencil then gives
\(p_a(A)=2,3\), as claimed.

The intersection and equation checks are:

| (n) | \(\delta=\gcd(n,3)\) | \(p_a(A)\) | (VS) left = right | (7) residual / (D_0\cdot A) |
|---:|---:|---:|---:|---:|
| 2 | 1 | 2 | 2 = 2 | 4 / 4 = 1 |
| 3 | 3 | 3 | 4 = 4 | 8 / 4 = 2 |

Here \(D_0\cdot A=4\), there are \(\delta\) terminal horizontal cuts
with total intersection \(\delta\), and (E_\infty\cdot A=1) with
\(q_E=n\). The coefficients are (k_{D_0}=n-1) and
\(k_{T_j}=n/\delta-1); (A^2=0) because it is the entire fibre. These
values produce the table and (7) exactly. At (t=\alpha), the contact order
on (D_0) is two: for (n=2), it splits into two local branch
intersections (1+1); for (n=3), the normalization has
\(t-\alpha\sim z^3, s\sim z^2), hence (D_0)-contact two. The two simple
roots \(\rho_\pm\) contribute one each, totaling (D_0\cdot A=4), so (5)
has no missing contact or vertical term.

## Disposition and scope

There is no bad bridge in the stated finite-fibre calculations. Equations
(2)–(4) have no instances because there are no vertical components; they
cannot support a conclusion about bounds on nonempty (c_V)-vectors. The
displayed family formula (k_{D_0}=n-1) for all (n\ge2), with fixed
degrees ((4,3)) and polar gap one, obstructs a degree-only bound from the
generic and special lattice identities plus those data. The checked
specializations (n=2,3) are consistent instances, not by themselves a
proof of the all-(n) statement; that statement follows from the explicit
family formulas and divisor accounting.

The control has poles on affine loci and is not polynomial on all
\(\mathbb A^2\). It is not an actual Keller source. Nothing here bounds the
actual-source residual (7), controls a nonempty vertical vector, or implies
a sign or JC2 conclusion.
