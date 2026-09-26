# Joint coordinate ledger on the R4 degree-eleven carrier

25 September 2026. **Scoped source restriction; the underlying ledger has an independent PASS WITH SCOPE review.**
This is one R4 carrier tracked against open R6/R7 residual adapters. The crosswalk does not prove those transfers, and the residuals are not asserted to be disjoint.

This job output carries forward the frozen ledger at
`research/lane-depth/COVERING_GLOBAL/source-geometry-imports/two-output-geometry/result.md`.
Its direct Luna review is at the matching `review-luna-direct/review.md`; the
review's requested crosswalk wording repair is applied above. The separate
OpenCode review attempt returned no verdict because the provider route was
unavailable.

## Carrier and reconciled scope

Keep the original source plane (X=\mathbb A^2_{a,b}), the same Keller pair
\((u,v)=(y,x)\circ F\), and its degree \(\mu=11\). The complete nonproper
support in this carrier is \(D\cup D'\), with actual missing normalizer primes
\(E\) over \(D\) and \(E'\) over \(D'\), having generic ramification/residue
data \((e_E,f_E)=(3,2)\) and \((e_{E'},f_{E'})=(2,1)\). Retained primes over
these image components, if present, remain in the degree-\(11\) sheet count;
their generic ramification index is one.

The R4 carrier has \(D: v^2=u^3\), so its normalization has coordinate degrees
\((\deg_u,\deg_v)=(2,3)\). The second normalization is \(D'^\nu\simeq\mathbb A^1\)
with \(\deg_u=4\). Chau's common degree-ratio input puts every actual component
on the same \((2,3)\) ray, hence \(\deg_v(D'^\nu)=6\). I do not use the
separate \(\deg_u=5\) control as source coverage: it is off this ray and does
not give a surviving same-slope source contract.

The reviewed three-polar adapter supplies the same three marked sections
labelled (0,1,\infty) on the generic \(u\)-fibre. Its generic compact fibre
has genus \(g_u=0\), with exactly \(k_u=3\) distinct poles of \(v\). This uses
the generic fibre and its three marks only; it does not assert that the full
boundary of a surface compactification consists only of these sections.

The current crosswalk leaves this carrier in the R4 audit and tracks possible
R6/R7 transfers as open adapter questions. The reviewed R4 incidence packet lists six special-fibre
passports; the later independently reviewed R4 v2 proof removes exactly the
three triple-fibre passports, leaving the three node-only passports. It
excludes none of those three. Reviewed R6 closures concern their stated
special \((4,6)\) or \(I=1\) carriers, while depth \(\ge2\) and the broader
protected-rigid class remain open. Reviewed R7 results close named separated-end,
distinct-\(\kappa\), finite-tree, and sole-active trigonal scopes, not this
degree-eleven carrier as a whole. Row8c's historical \(o=1\), \(e_j\mid k_j\)
gate remains open; the distinct-image \(m=7/m=9\) chart does not transfer to it.
For the current \(m=9\) ledger, boundary-tree bounds apply only to missing
primes, while the marked roots are assigned to retained primes. For \(m=7\),
the reviewed two-output capacities still leave the complete same-source
residual unbounded. Neither chart is used below.

## The two directional ramification counts

For a coordinate (w\in\{u,v\}), let (z\) be the other coordinate. On the
normalization of the generic (w\)-fibre, (z) extends to a degree-\(\mu\)
map to \(\mathbb P^1\). Let (g_w\) be the genus of that complete generic
fibre and (k_w\) the number of distinct poles of (z\) on it. Riemann--Hurwitz
gives total ramification (2g_w-2+2\mu\); the polar points contribute
\(\mu-k_w\). On the retained source, (J(u,v)\ne0\), so finite ramification
can occur only at missing normalizer primes. Consequently
\[
 R_w:=\sum_{j\in\{E,E'\}}(e_j-1)f_j\deg(w|D_j)
       =\mu+2g_w+k_w-2.                                      \tag{1}
\]
The residue degree (f_j\) counts all geometric points over the generic
intersection with (D_j). Retained primes have (e=1), so contribute zero
to (R_w), but are not removed from \(\mu\). The three marked poles and all
other poles at infinity are counted in (k_w). No blowup exceptional divisor
is being treated as a prime of the finite normalizer; any later common
resolution would need its own complete exceptional ledger.

For (w=u), the actual-prime contributions are
\[
 (3-1)\,2\,2=8\quad(E),\qquad (2-1)\,1\,4=4\quad(E'),
 \qquad R_u=12.
\]
Equation (1) gives (12=11+2g_u+3-2), consistent with the reviewed
\((g_u,k_u)=(0,3)) carrier.

For (w=v), the same two primes and the same source have
\[
 (3-1)\,2\,3=12\quad(E),\qquad (2-1)\,1\,6=6\quad(E'),
 \qquad R_v=18.
\]
Applying (1) to the (v)-fibration yields the new joint restriction
\[
                 2g_v+k_v=9.                                \tag{2}
\]
Since (g_v\ge0) and the nonconstant function (u) has at least one pole
on the complete generic (v)-fibre, the only numerical pairs are
\[
 (g_v,k_v)=(0,9),(1,7),(2,5),(3,3),(4,1).
\]
Equivalently, summing the two same-source ledgers gives
\[
 R_u+R_v=30=2\mu+(2g_u+k_u)+(2g_v+k_v)-4,
\]
and the reviewed \(u\)-profile reduces this to (2).

## First gap and limits

This is a source-derived two-output restriction on one complete-support
contract: the same \(E,E'\), their residue degrees, and their two coordinate
degrees produce \((R_u,R_v)=(12,18)\). It does not exclude the carrier or
select which of the five \(v\)-profiles occurs. The exact missing datum is the
completed generic \(v\)-fibre of this same source, including its actual
polar-point count (k_v) and all infinity branches. The reviewed \(u\)-side
three-section statement does not determine that (v\)-side completion.

The independently reviewed R4 v2 proof repairs the earlier u-side boundary
exhaustivity gap: over the generic u-fibre it proves the three sections give
all three polar points. That does not complete the symmetric v-fibration,
whose generic fibre must be completed over u=infinity. The present calculation
uses the reviewed generic count (k_u=3) and keeps (k_v) explicit. It does not
infer a shared complete compactification or import a boundary-tree estimate
onto retained primes.

**Falsifier:** an independently reviewed same-source calculation showing that
the directional identity (1) omits a finite ramification point or miscounts
one of \(E,E'\), a retained prime, or an infinity pole. A source realization
with a complete (v)-fibre and its (k_v) would sharpen (2); it is not supplied
by this packet.

**Non-claims:** no actual Keller map is constructed; none of the five pairs is
claimed realized; no R4, R6, R7, Row8c, or JC2 parent is closed.
