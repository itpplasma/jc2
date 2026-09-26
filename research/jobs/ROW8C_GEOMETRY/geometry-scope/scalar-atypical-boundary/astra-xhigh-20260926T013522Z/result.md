# A finite target discriminant controls the full scalar boundary

**AUTHOR-LEVEL — genuine narrowing; independent Astra xhigh review pending.**
Worker 6.5, consumer `ROW8C_GEOM_CONSUMPTION`, 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Exact claim and scope

Keep the original polynomial source $X=\mathbb A^2_{x,y}$,

\[
F=(P,Q),\quad J(P,Q)=1,\quad s=P-\beta,\quad
V=Q-\theta P-\zeta,\quad
H=g(P,Q)=V^2-\lambda^2s(s+\rho)^2,\qquad \lambda\rho\ne0.
\]

Here (s,V) also denote the corresponding fixed target coordinates.
Let $D=A_F$ be the **complete reduced** nonproper-value curve, possibly
empty. For each component take its normalization
$\nu_i:\mathbb A^1_{z_i}\to D_i$, and put
$h_i=g\circ\nu_i\in\mathbb C[z_i]$.
The existence of this normalization is justified below, not assumed from
mere rationality. Put $\kappa=4\lambda^2\rho^3/27$, and define the finite set

\[
\boxed{\Delta_D=\{0,\kappa\}\ \cup\ g(\operatorname{Sing}D)
\ \cup\!\bigcup_{h_i\text{ nonconstant}} h_i(\{h_i'=0\}).} \tag{1}
\]

**Theorem.** $H:X\to\mathbb A^1$ is a smooth locally trivial fibration
over $\mathbb A^1\setminus\Delta_D$. In particular its finite topological
bifurcation set, and hence its Euler-atypical set, is contained in $\Delta_D$.
No connectedness of its fibres is required. All finite source-boundary
effects are covered by (1); unknown residue degrees do not add values to it.

More strongly, **the boundary above target infinity is locally trivial
over $\mathbb A^1\setminus\{0,\kappa\}$**: a normalizer model of the same
source has a smooth product pair there, with no boundary critical,
constant, or crossing strata over these values. Horizontal ends still
take every finite scalar value on this open set.
This is an existence statement about a suitable model, not a claim that
arbitrary extra blowups have no artificial constant boundary strata.

The theorem uses no marked-prime deletion or changed polynomial source.
It applies to the capsule's d=0/no-contact branch, preserving its two marked
missing primes and every other prime. It does not by itself exclude that
branch, cover m=7/m=9, or reach the historical central gate.

## Proof

**1. Polynomial parametrization, not just rationality.** Chau's published
2004 paper, pp. 203–204, recalls polynomial parametrization of each component
of $A_F$, and Theorem 1 supplies it for a Keller pair. Its leading-degree
hypotheses can be arranged in auxiliary linear source coordinates: choose
a y-direction off the zeros of both leading forms and a complementary
direction of determinant one. Precomposition is an isomorphism of the
same source, leaves $J=1$ and $A_F$ unchanged, and is undone immediately;
no target frame, field extension, or prime is replaced. Only existence of
polynomial parametrizations is used, not their degree ratio.

For completeness, a nonconstant polynomial parametrization
$\phi:\mathbb A^1\to D_i$ is finite and surjective: a nonconstant
coordinate (p$z$) makes $\mathbb C[z]$ finite over
$\mathbb C[p]$, hence finite over the intermediate coordinate ring of
$D_i$. It factors finitely through its normalization. The projective
extension from $\mathbb P^1$ forces the normalized target to have genus
zero by Riemann–Hurwitz; every point omitted from its affine normalization
has a preimage among the single omitted point of the source. It therefore
has exactly one omitted point and is $\mathbb A^1$.

If $h_i$ is nonconstant, $D_i\to\mathbb A^1_g$ is finite: its coordinate
ring is a submodule of the finite $\mathbb C[h_i]$-module
$\mathbb C[z_i]$. If $h_i=c$ is constant, $D_i$ is the entire
irreducible cubic $g=c$. (A cubic in $s$ cannot be a square in
$\mathbb C[s]$, proving irreducibility of the quadratic in $V$.)
Its only singular levels are $c=0,\kappa$; every other projective level
is smooth of genus one and cannot have this rational normalization.
Thus every constant component has value (0) or $\kappa$.

**2. A target compactification with one controlled infinity section.** Set

\[
T=\{W^2Z=\lambda^2 S(S+\rho Z)^2+tZ^3\}
\subset\mathbb P^2_{[S:W:Z]}\times\mathbb A^1_t.
\]

The morphism $p:T\to\mathbb A^1_t$ is proper; its affine chart $Z=1$
is exactly the target plane, with $t=g(s,V)$. Its complement is the
section $I=\{[0:1:0]\}\times\mathbb A^1$.
In coordinates $u=S/W,w=Z/W$ the equation is

\[
w=\lambda^2u(u+\rho w)^2+tw^3. \tag{2}
\]

The derivative with respect to $w$ at $I$ is one. Hence $T$ is smooth
there, with local coordinates ((u,t)), and $p=t$ is a submersion there
at **every finite** $t$. It is also smooth as a surface on $Z=1$.
The only nonsmooth fibres of $p$ are $t=0,\kappa$, since

\[
g_V=2V,\qquad g_s=-\lambda^2(s+\rho)(3s+\rho).
\]

Every nonconstant $D_i\to\mathbb A^1_t$ is proper by step 1. Its inclusion
into the separated $T/\mathbb A^1_t$ is therefore proper, so its image
is already closed in $T$ and **does not meet $I$**. The constant
components can meet $I$ only over $0,\kappa$. Consequently the closure
$\overline D^T$ is disjoint from $I$ over
$U=\mathbb A^1\setminus\{0,\kappa\}$.

**3. Normalize in the original field, keeping the affine source.** Let
$R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]$, $K=\operatorname{Frac}R$,
$L=\operatorname{Frac}S$, and $\mu=[L:K]$. Normalize $T$ in **this $L$**,
obtaining a finite map $\pi:N\to T$. Over the target affine plane its
restriction is the project's $Y=\operatorname{Spec}\overline R^{\,L}$.
The quasi-finite étale $F$ factors as the existing open immersion
$X\hookrightarrow Y$ followed by this finite map. Thus $X\subset N$,
and $\bar H=p\pi$ is proper and extends the same $H$.
Over the target complement of $D$, this finite map equals $F$ and is
étale. The image of $Y\setminus X$ is contained in $D$.

We also need that $Y\setminus X$ has no isolated components. Both $Y$
and $X$ are affine, and $Y$ is a normal surface. If an isolated omitted
point existed, choose a principal affine neighborhood $Y_f$ avoiding
the divisorial omitted components. Then $X_f\subset Y_f$ is affine and
omits only a nonempty finite set. Normality extends regular functions
across that set, giving equal coordinate rings. The open immersion between
these affine schemes would be an isomorphism, a contradiction. Therefore
all omitted finite points lie on actual omitted divisors.

**4. The local finite-cover lemma removes uncontrolled boundary maps.**
Let a finite normal analytic cover of a bidisc be étale off its smooth
axis $z=0$. Each connected cover of the punctured bidisc
$\Delta^*\times\Delta$ is, since its fundamental group is $\mathbb Z$,
the cover

\[
(a,t)\longmapsto(z=a^e,t),\qquad e\ge1. \tag{3}
\]

The holomorphic identification follows by lifting local inverse charts;
its unique finite normal extension across the axis is the displayed
bidisc. Thus the original finite normal cover is a disjoint union of
these models after shrinking. In particular it is smooth and the reduced
axis maps locally isomorphically in the $t$-direction. This proves the
needed tame-cover statement directly, rather than assuming a residue-map
ramification bound.

Apply (3) near $I_t$, for any $t\in U$. Step 2 supplies a neighborhood
disjoint from $\overline D^T$; its punctured neighborhood has precisely
the original étale $F$-cover. The boundary of $X$ there is exactly
$\pi^{-1}I$, so the source pair is $(\Delta^2,\{a=0\})$ with
$\bar H=t$. This proves the claimed uniform target-infinity assertion.

Now set $U_0=\mathbb A^1\setminus\Delta_D$. The curves $D_i\cap p^{-1}U_0$
are smooth, mutually disjoint finite étale multisections, disjoint from
$I$. At any of their points choose target coordinates $(z,t=g)$ with
$D_i=(z=0)$; equation (1) ensures these are coordinates. Again (3)
applies. For $e>1$, the axis is omitted from $X$, since $F$ is étale
on $X$. For $e=1$, the axis is either retained or omitted throughout
this neighborhood: step 3 forbids isolated omissions. Thus every local
pair is either a bidisc or a bidisc minus its smooth horizontal axis.

**5. Trivialize the full pair, including all point strata.** Over $U_0$,
$N$ is smooth, $\bar H$ is a proper submersion, and $N\setminus X$
is a disjoint union of smooth horizontal curves, each étale over the base.
There are no unresolved crossings or extra omitted point strata there.
The smooth proper pair is locally trivial: lift base vector fields
tangentially along these disjoint curves, extend by a partition of unity,
and integrate using properness over a small closed base disc. Restricting
this trivialization to the complement proves the theorem. No source
fibre genus, connectedness, or numerical end bound was used.

## Consequences, controls, and the first remaining gap

In this model, the reduced preimage of the target infinity section is a
finite étale cover of $U$. Its horizontal maps have no finite critical
values outside $\{0,\kappa\}$, regardless of their degrees. At its generic
points, (2) gives target poles $(-2,-3)$; (3) gives source poles
$(-2e,-3e)$ and volume order $e-1$, recovering the reviewed $r=e$,
$k=r-1$ comparison without asserting a degree ceiling. To see the volume
claim exactly, let $E$ be the left side minus the right side of (2).
Then $w_t=w^3/E_w$, so
$ds\wedge dV=-du\wedge dt/E_w$, with $E_w=1$ on $I$.
Pulling back by (3) gives order $e-1$, since $J(s,V)=1$.
The pointwise comparison was therefore only a weaker necessary condition
for this task. The scalar endpoint $t=\infty$ is not controlled here;
no global degree, genus, end-count, or polynomial-support bound follows.

The exact controls in `oracle.py` check the following discriminators:

- $F=\mathrm{id}$: $D=\varnothing$, giving exactly the known two nodal
  candidate values. The theorem yields no contradiction for this control.
- At $\lambda=\rho=1$, the polynomial degree-(2,3) curve
  $(s,V)=(z^2,z^3+2z)$ has $h=2z^4+3z^2$, with critical value $-9/8$.
  It is only a target-curve control, not an actual Keller nonproper curve;
  it prevents inferring a two-value bound from polynomial parametrization.
- Replacing polynomial parametrization by rationality is invalid:
  $(s,V)=(z^{-2},z^{-3}+z^{-1}+az^3)$, $a\ne0$, gives
  $g=2a+2az^2+a^2z^6\to2a$ as $z\to0$, while the target goes to infinity.
  This is a two-ended rational curve control, not a Keller source.
- Dropping exact nonzero $J$ is invalid: $F=(x,y^2+1)$ has empty
  nonproper set but $H$ has critical values $1,31/27$, since $J=2y$.

These are exact identity checks with named hypotheses, not finite evidence
for the universal covering argument. The latter is proved in steps 1–5.

**First remaining gap:** the same source has not been shown to satisfy

\[
g(\operatorname{Sing}A_F)\subseteq\{0,\kappa\},\qquad
h_i'\mid h_i(h_i-\kappa)\quad\text{for every nonconstant }h_i. \tag{4}
\]

Over $\mathbb C$, the divisibility is equivalent to all critical values
of that $h_i$ belonging to the two levels (at a critical root the fibre
multiplicity exceeds the derivative multiplicity). Condition (4) suffices
to put $\Delta_D$ in those levels. It is **not claimed necessary** for
the actual bifurcation set, because (1) is a containment, not equality.
All other actual active components and their singular intersection values
must be included. Their missing-sheet weights are not determined here.

**Surviving conditional suffix:** if (4) is proved from the same source,
two-level Euler integration is valid, even if one level is regular:
$1=-\chi$H^{-1}(c_{\rm gen})$+\chi$H^{-1}(0)$+\chi$H^{-1}(\kappa)$$.
The reviewed complete omitted-place and node-preimage ledgers remain
necessary; this formula still supplies no contradiction on its own.

**Strongest next discriminator / changed action:** derive the normalized
polynomials $h_i$ and singular-value set of the complete actual $A_F$,
then test (4), or its exact resultants
$\operatorname{Res}_{z_i}$h_i-t,h_i'$$. Do not spend another pass freely
classifying target-infinity coefficients: this theorem controls those
values uniformly. An extra critical value retains a candidate requiring
local examination; it is not automatically an actual atypical value.
Transfer the finite étale infinity-end conclusion to the end-degree/Euler
work. For another cubic profile, first exhibit its actual one-section
compactification and critical values; do not transfer d=0 hypotheses by name.

## Primary input and freeze

Polynomial parametrization is taken from the published
[Chau 2004 paper, pp. 203–205]$https://www.impan.pl/shop/en/publication/transaction/download/product/85283$,
read locally as `literature/chau-2004.pdf` (statement and coordinate adapter;
not a fresh audit of its full Newton–Puiseux proof). The local Jelonek 1993
terminology on p. 260 states rational uniruledness and is not silently
upgraded to the polynomial assertion. All other load-bearing input is
proved here or is the project's fixed finite-normalizer factorization.
`freeze.json` records the exact base, input/result hashes, and add-file
patch digest. No graph, queue, shared script, commit, or promotion changed.
