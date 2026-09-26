# m=9 split-prime source adapter: discrepancy bound

24 September 2026. **AUTHOR-PROOF; NARROWED; independent review pending.**
The reviewed split curve ledger cannot be realized on two actual degree-three
normalizer primes with small generic ramification: the same-source blowup
history forces each such prime to have generic ramification index at least
four. This yields the conditional bound \(\mu\ge24\). It is not a contradiction
unless an independent source theorem gives \(\mu<24\), and it constructs no
actual normalizer primes or Keller pair.

## Exact claim and scope

Assume the reviewed literal m=9 source chart, its full smooth boundary
completion by point blowups from the original source line at infinity, the
actual primes \(M_0,M_1\), the finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), and the source-Jacobian identities in the
frozen inputs below. Let \(C_B\) be the strict transform of an actual
finite-normalizer prime \(B\) over \(\Gamma_3\), and set
\[
r_C=\operatorname{ord}_C(dx\wedge dy),\qquad
\epsilon_B=\operatorname{ord}_B(\pi^* f_{\Gamma_3}),\qquad
\delta_B=\deg(q_B).
\]
Here \(f_{\Gamma_3}\) is a reduced equation at a smooth generic target point.
If \(C_B\) meets either \(M_i\), then
\[
\boxed{r_{C_B}\ge3,\qquad \epsilon_B=r_{C_B}+1\ge4.} \tag{1}
\]
The reviewed split ledger assigns one simple-root marked incidence to each
of two distinct degree-three slots \(B_0,B_1\). If both slots are realized by
actual primes, then \(\delta_{B_0}=\delta_{B_1}=3\), each meets its indicated
\(M_i\), and the generic-DVR degree formula gives
\[
\boxed{\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B
       \ \ge 3\epsilon_{B_0}+3\epsilon_{B_1}\ \ge24.} \tag{2}
\]
All omitted primes in (2) contribute their own nonnegative terms. The
single-prime tree result already rules out one \(B\) carrying both marks.
There is no upper bound for \(\mu\) among the frozen inputs, so (2) is a
cross-prime source restriction, not an m=9 exclusion.

## Source-boundary adjacency and form-order proof

In the common source chart, \(E=(t=0)\) and
\[
dx\wedge dy=-\frac{t}{1+ts}\,dt\wedge ds,
\]
so \(r_E=1\). Each \(M_i\) is created by blowing up a distinct smooth point
of \(E\). Its only neighbor immediately after its creation is \(E\), and
the chart \(s=i+tw\) gives
\[
dx\wedge dy=-\frac{t^2}{1+t(i+tw)}\,dt\wedge dw,
\]
so \(r_{M_i}=2\).

For a point blowup at a smooth point of one boundary component \(C\), the new
exceptional curve has form order \(r_C+1\). At a crossing of components
\(C,D\), it has order \(r_C+r_D+1\): in local coordinates with
\(\Omega=u^{r_C}v^{r_D}\cdot\text{unit}\,du\wedge dv\), the blowup
\((u,v)=(x,xy)\) gives order \(r_C+r_D+1\) along \(x=0\).

Induct along the actual point-blowup sequence after \(M_i\). At creation,
the only neighbor is \(E\), with order one. A blowup away from \(M_i\)
cannot create a new neighbor of it. A blowup at a smooth point of \(M_i\)
creates a neighbor of order \(2+1=3\). A blowup at a crossing \(M_i\cap E\)
replaces that adjacency by a new neighbor of order \(2+1+1=4\). At a crossing
with any other current neighbor, that neighbor has order at least three by
induction, so the new order is at least \(2+3+1=6\). Thus every neighbor of
\(M_i\) other than \(E\), at every later stage, has form order at least
three.

The final boundary is SNC, so meeting \(M_i\) means being its neighbor.
The strict transform \(C_B\) cannot be \(M_i\), whose image is \(\Gamma_i\),
not \(\Gamma_3\). It cannot be \(E\): the generic target-coordinate orders
on \(E\) are \((-2,-3)\), whereas a finite-normalizer prime over the affine
target has nonnegative orders of \(P,Q\). No older component other than \(E\)
could become adjacent to \(M_i\): at its creation \(M_i\) meets only \(E\),
and point blowups never make two previously disjoint strict transforms meet.
Consequently any \(C_B\) meeting \(M_i\) is one of the later exceptional
components covered by the induction. This proves \(r_{C_B}\ge3\).

For the same actual source, the unchanged Jacobian gives the reviewed
divisorial identity \(a_B=r_{C_B}+1\), where \(a_B\) is the order along \(B\)
of the pullback of a reduced local equation of the generic smooth branch of
\(\Gamma_3\). By definition of the finite-normalizer DVR, \(a_B=\epsilon_B\).
This proves (1). The residue ramification \(e_b(q_B)\) along \(C_B\) is a
different index; (1) places no value on it.

## The split profile, with every root and local term retained

Use the already reviewed frame
\[
H=y^2-x(x-3/4)^2,\quad \kappa=1/16,\quad \nu_3(z)=(z^2,z^3+z),
\quad \varphi_0=\tfrac7{16}z^2(8z^2+1),\quad
\varphi_1=\varphi_0+\tfrac1{16}.
\]
The complete finite root sets are
\[
Z_0=\{0\text{ (multiplicity 2)},a_+,a_-\},\quad
a_\pm=\pm i/(2\sqrt2),
\]
\[
Z_1=\{b_{\sigma,\tau}:\sigma,\tau\in\{\pm1\}\},\quad
b_{\sigma,\tau}=\tau\sqrt{(-7+5\sigma i\sqrt7)/112}.
\]
They are disjoint. The selected branches are smooth and have
\((m,k)=(1,0)\) at each simple root and \((2,1)\) at the double root.
Choose \(a\in\{a_+,a_-\}\) and \(b\in Z_1\). The two separate complete
residue maps are
\[
q_0:\mathbb P^1_u\to\mathbb P^1_z,\ z=a+u^3,\qquad
q_1:\mathbb P^1_v\to\mathbb P^1_z,\ z=b+v^3.
\]
Each has degree three; its only ramification is index three over its selected
finite root and index three over infinity. The affine restrictions are
finite. The complete fibers, including every finite root, and the assigned
local source terms of the ledger are:

| Slot and complete root fiber | Preimages and \(e_b(q_B)\) | \((m,k)\) | Assigned \((\rho,\beta)\) | Full contact at each preimage |
|---|---:|---:|---:|---|
| \(B_0,\ a\in Z_0\), marked \(M_0\) | \(1;\ 3\) | \((1,0)\) | \((2,0)\) | \(3=3I(M_0)+T=3+0\), \(I=1\) |
| \(B_0,\) other simple root of \(Z_0\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) |
| \(B_0,\ 0\in Z_0\), double | \(3;\ 1\) | \((2,1)\) | \((0,0)\) | \(2=T\) |
| \(B_0,\) each of all four roots of \(Z_1\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) |
| \(B_1,\) each of both simple roots of \(Z_0\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) |
| \(B_1,\ 0\in Z_0\), double | \(3;\ 1\) | \((2,1)\) | \((0,0)\) | \(2=T\) |
| \(B_1,\ b\in Z_1\), marked \(M_1\) | \(1;\ 3\) | \((1,0)\) | \((2,0)\) | \(3=3I(M_1)+T=3+0\), \(I=1\) |
| \(B_1,\) each of the other three roots of \(Z_1\) | \(3;\ 1\) | \((1,0)\) | \((0,0)\) | \(1=T\) |

The entries \(\rho,\beta,T\) outside the two marked rows are the curve-ledger
assignment under test, not asserted actual-source data. In particular, \(T\)
is the full sum over all other pullback components at that point. Per slot,
the complete root counts are \(7,12\) over \((Z_0,Z_1)\) for \(B_0\), and
\(9,10\) for \(B_1\). The separate full divisor sums are
\[
B_0:\ (12,12)=(3d_0,3d_1),\qquad
B_1:\ (12,12)=(3d_0,3d_1),\qquad d_0=d_1=4.
\]
No \(\rho,T,\beta,k\), root, or branch term is transferred between these
slots.

For completeness the reviewed all-root RH entries, with finite-out and
infinity terms retained separately, are:

| Slot/index | \((K_i,\nu_i,\rho_i,\beta_i,R_i)\) | \((R_i^{out,fin},R^\infty)\) | RH divisor equation | Complete Eq. (4) |
|---|---|---|---|---|
| \(B_0,0\) | \((1,7,2,0,2)\) | \((0,2)\) | \(9=2+7\) | \(3(3-4+1)+2+0+2=4\) |
| \(B_0,1\) | \((0,12,0,0,0)\) | \((2,2)\) | \(12=0+12\) | \(3(4-4)+0+2+2=4\) |
| \(B_1,0\) | \((1,9,0,0,0)\) | \((2,2)\) | \(9=0+9\) | \(3(3-4+1)+0+2+2=4\) |
| \(B_1,1\) | \((0,10,2,0,2)\) | \((0,2)\) | \(12=2+10\) | \(3(4-4)+2+0+2=4\) |

Each finite branch contribution is counted in its own indexed root or
finite-out term, and infinity contributes two on each slot. Each map has
total ramification \(2+2=4=2\cdot3-2\). These are the reviewed curve-ledger
constraints; they do not realize actual primes.

At either marked row, the source-Jacobian point identity is
\[
e_b(q_B)(m-k)=\rho_b+1-\beta_b,\qquad 3=2+1,
\]
and the full divisor restriction is \(S=e_bm=3=3I(M_i)+T\), with \(T=0\).
For an actual incidence this gives the local residue index three. Independently,
(1) gives generic normalizer index at least four. The two indices concern
different valuations and are compatible.

## Exact first gap and discriminating datum

The reviewed equation ledger and same-prime tree no-go permit the two marks
only on separate slots. The new source adapter says that if those slots are
actual, then each must satisfy \((\delta_B,\epsilon_B)=(3,\ge4)\), and the
whole extension degree is at least 24. This is the exact implication of the
currently reviewed identities; no local terms from distinct primes were
combined to obtain it.

The missing datum that discriminates this profile is the actual generic-DVR
decomposition over \(\Gamma_3\), including the list of primes \(B\), their
\((\epsilon_B,\delta_B)\), and which strict transforms meet \(M_0,M_1\).
The same-source blowup history determines \(r_B\) from the actual divisor
valuation; a computed \(r_B\) sharpens \(\epsilon_B=r_B+1\). If a separate
source theorem gives \(\mu<24\), the exact two-slot profile is impossible.
If \(\mu\ge24\), realization still requires the complete actual root-by-root
incidence table on each \(B\), with every \((\rho,T,\beta,k)\) and every
retained, missing, and exceptional component. No m=9 or JC2 exclusion follows.

## Frozen provenance and review state

- Author source pin: base commit 8c323cc2c1ef730da32a274d1510796bc0b1d03d.
- Input files and exact content hashes are recorded in the sibling
  freeze.json; relevant reviewed controls remain in their original paths.
- The source-adjacency induction in this result has not received an independent
  review. The requested direct Luna review could not be launched because the
  agent-thread cap was full; no wrapper or substitute reviewer was used.
- Status is **AUTHOR-PROOF / NARROWED**, not independent proof promotion.
