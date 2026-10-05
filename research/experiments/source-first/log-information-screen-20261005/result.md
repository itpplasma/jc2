# Multiplicative calculus and information geometry: an exact Keller-source screen

2026-10-05. AUTHOR ARGUMENT; independent mathematical review NOT RUN.
Read base: `1f9ef167db4141de44fbee05932937304f3b8e12`, itpplasma/jc2.
Question supplied by the user: can multiplicative calculus, logarithmic
coordinates, generalized entropy or information geometry reveal a JC2 rigidity?
No unrestricted inverse, new exclusion of an actual Keller source, historical
priority claim, mathematical promotion or new mandatory route is asserted.

## 1. Current evidence and first tested arrows

Keep S=C[x,y], P,Q in S, F=(P,Q), J(F)=kappa in C*, R=C[P,Q],
K=Frac(R), L=C(x,y), mu=[L:K], and A the full normalization of R in L.
All source integrations use the ORIGINAL plane. On a nonempty algebraic target
open B all mu inverse sheets are retained and etale. Algebraic exceptional
sets have real measure zero. The real source Jacobian is |kappa|^2. Thus

    integral_X b(F) dV_X = mu/|kappa|^2 integral_C2 b(w) dV_w       (1)

for every nonnegative measurable b, including infinite values. This is the
existing Gaussian-moment packet's change-of-variables theorem, reconstructed
by the area formula on injective inverse charts; it does not assume properness.

The latest main adds the actual-Keller bound e_E <= M_E(deg G-2), where e_E
is a missing normal index, M_E the largest pole order of the source coordinates,
and G an output with nonconstant boundary residue. It also supplies a full
finite map on an older two-chart host, with retained critical curves. Neither
result removes the missing boundary. Relevant evidence is
`../marked-hamiltonian-degree-bound-20261005/result.md`.

The nearest analytic evidence is `../gaussian-moment-integrality-20261004/`,
`../dirichlet-escape-20261004/`, and the compactness and density controls.
This packet tests different explicit arrows rather than automatically
continuing their failed energy estimates:

* logarithmic moment finiteness forces normalization membership;
* preservation of information geometry for target-pulled likelihoods forces
  degree one;
* a pole at infinite logarithmic coordinate has infinite Fisher distance.

The first is automatic on source polynomials, and the other proposed
shortcuts fail at the precise scopes calculated below. Source-dependent Gaussian probes do detect multiple sheets, but their zero-loss
condition is not proved from the Keller identity. This is the remaining gap,
not an asserted new producer. No global labels for the sheets are assumed.

## 2. A logarithmic coordinate change does not preserve the original problem

On an open where x*y*P*Q != 0, choose local complex logarithms. Chain rule gives

    det d(log P,log Q)/d(log x,log y) = kappa*x*y/(P*Q).          (2)

This is generally not constant. Zeros and global complex-log monodromy have
not disappeared; the coordinate chart omits them. Real log|h| is single-valued
away from zeros/poles but discards phase. A scalar product integral is
exp(integral log f), not additional input to a proof. Ordered matrix product
integrals may retain holonomy, but then the actual matrix connection and a new
monodromy restriction must be supplied, not inferred from the terminology.

## 3. Universal theorem: every rational source observable has all log moments

For every h in L*, every s>0, lambda>0, and target center c in C2,

    integral_X |log |h(z)||^s exp(-lambda||F(z)-c||^2) dV_X
          < infinity.                                               (3)

Values on the algebraic zeros/poles of h do not affect this Lebesgue integral.
This is a statement about real log modulus, not a globally chosen complex log.
In particular it holds for every nonzero source polynomial, whether or not it
belongs to A. All moments of log(1+|h|^2) are finite as well.

### Polynomial logarithm lemma

For every nonzero b in C[w1,w2] and s,lambda>0,

    integral (log^- |b(w)|)^s exp(-lambda||w-c||^2) dV_w < infinity,
    log^- u = max(0,-log u).                                       (4)

To prove this globally, choose a unitary linear coordinate change so that the
highest homogeneous part of b is nonzero in the w1 direction. Then b has degree
d in w1 with NONZERO CONSTANT leading coefficient beta. For every fixed w2,

    b(w1,w2)=beta product_(j=1)^d (w1-alpha_j(w2)).

No boundedness, simplicity or global labeling of these roots is needed. Use
log^-|b| <= log^-|beta| + sum_j log^-|w1-alpha_j| and the elementary finite-sum
power inequality for exponent s. Uniformly in every complex alpha,

    integral_C (log^-|w1-alpha|)^s exp(-lambda|w1-c1|^2) d^2w1
       <= 2*pi integral_0^1 r*(-log r)^s dr
        = 2*pi*Gamma(s+1)/2^(s+1).                               (5)

The estimate drops the Gaussian only on the unit disk supporting log^-.
Integration in w2 with its Gaussian proves (4). Constant b is immediate.
Positive logarithms of polynomials have at most logarithmic growth at infinity.
This proof includes all finite singular points and the target tail, not only
smooth generic points of a divisor.

### Algebraic root bounds supply the source adapter

A nonzero h in L is algebraic over K. Clear its minimal equation to

    b_m(w) h^m + ... + b_0(w)=0,    b_m*b_0 != 0.

Use the elementary monic root bound after dividing by b_m, and use the
reversed equation for 1/h after dividing by b_0. Off these two target divisors,
EVERY sheet value h_i obeys

    |log|h_i(w)|| <= C + D log(2+||w||)
                         + log^-|b_m(w)| + log^-|b_0(w)|.          (6)

The constants depend on h,F, not the inverse sheet. Coefficient growth proves
(6); no integrality of h is assumed. Applying the sheet area formula and
(4)-(6) proves (3). Repeated conjugate values merely repeat terms. No pole or
singular target point is discarded in the integrability argument.

On rational observables it cannot test A: already F=id and h=1/x give a
nonintegral h with all logarithmic moments finite. Restricted to h in S for
actual Keller pairs, this is an AUTOMATIC condition; saying it forces A=S is
the still-unproved conclusion, not a refuted Keller assertion. The theorem is
a consequence of algebraicity and the area formula, not an extra constraint
separating hypothetical degree>1 Keller maps. It also works
for generically finite polynomial maps with the Jacobian-weighted measure
|J(F)|^2 exp(-lambda||F-c||^2)dV. This broader scope is not silently substituted
for the Lebesgue measure of a non-Keller map.

### Product integrals compress to the old field norm

Put p(w)=(lambda/pi)^2 exp(-lambda||w-c||^2) and let

    dnu(z) = |kappa|^2/mu * p(F(z)) dV_X.

This is a probability measure by (1). Absolute log integrability just proved
legitimizes the identity

    E_nu log|h| = (1/mu) integral p(w) log|N_(L/K) h(w)| dV_w.     (7)

Indeed the field norm is the product of the mu sheet values. Exponentiating
(7) gives the scalar product-integral formula. It retains the signed norm
and permits inter-sheet zero/pole cancellation; it is not a new positivity
law for each sheet. For example h(z)=(z-1)/(z+1) on the quadratic cover z^2=u
has h(z)h(-z)=1, despite nontrivial zeros and poles. That example is not an
actual polynomial Keller source.

At an actual generic missing prime use u=t^e and h~t^-a, a>0. The transverse
source volume is comparable to |t|^(2e-2)d^2t. Thus every log moment has local
integral of type integral_0^epsilon r^(2e-1)|log r|^s dr, always finite.
In the normalized exact radial model 2e*r^(2e-1)dr on (0,1), the log amplitude
Y=-2a log r has the exponential law of rate e/a. It has all ordinary moments,
but E exp(qY) is finite exactly for q<e/a. Re-exponentiating restores the old
power-moment threshold; escort or Renyi terminology does not remove it.
The latest degree bound does not change this finiteness for each positive e/a.

## 4. Information geometry of target-pulled likelihoods is independent of mu

Let p_theta(w)>0 be any regular family of target probability densities and set

    q_theta(z)=|kappa|^2/mu * p_theta(F(z)).                      (8)

For any two parameters, their source likelihood ratio is just the target
likelihood ratio composed with F. Equation (1) therefore proves

    D_phi(q_theta || q_eta) = D_phi(p_theta || p_eta),            (9)

for every well-defined f-divergence D_phi(q||p)=integral p*phi(q/p).
In particular KL divergences are equal. Likewise every Renyi overlap
integral q_theta^alpha q_eta^(1-alpha) equals its target counterpart,
so Renyi divergences are equal whenever defined.

For finite Fisher scores and real parameter indices a,b,

    I_ab(q_theta)=integral q_theta partial_a log q_theta
                                      partial_b log q_theta
                 = I_ab(p_theta).                              (10)

No derivative-boundary integration by parts is involved. Conditional on a
regular target value w, each sheet has probability 1/mu, independent of theta.
F is a sufficient statistic for THIS family even if it is not one-to-one.
The discarded sheet label is parameter-independent, not a lost theta signal.
This is a direct application of statistical sufficiency, not a new general
information-geometric theorem or evidence that a noninverse Keller map exists.

Absolute entropies are NOT all independent of mu. With Lebesgue reference
measures and finite entropies, both Shannon differential entropy and Renyi
entropy satisfy

    H_alpha(q_theta)=H_alpha(p_theta)+log(mu/|kappa|^2).         (11)

For Renyi entropy this follows from
integral q_theta^alpha=(|kappa|^2/mu)^(alpha-1) integral p_theta^alpha;
Shannon follows by differentiating at one when justified, or directly.
The offset detects the sheet multiplicity, but no theorem sets it to zero.
It is not coordinate-invariant differential entropy. Thermodynamic derivatives
of this parameter-independent offset vanish. Escort distributions stay in the
same lifted class: normalizing q_theta^alpha lifts the normalized p_theta^alpha.
Thus changing entropy order does not escape (9)-(10).

## 5. Infinite log coordinate need not mean infinite Fisher distance

For a pole h=t^-a over u=t^e, write r=|u| and beta=a/e>0. The two-outcome
probabilities p=|h|^2/(1+|h|^2)=1/(1+r^(2beta)), 1-p have log odds
-2beta log r, tending to positive infinity as r tends to zero. Yet

    ds^2 = dp^2/[p(1-p)]
         = 4 beta^2 r^(2beta-2)/(1+r^(2beta))^2 dr^2,
    distance(0,epsilon)=2 arctan(epsilon^beta)<infinity.        (12)

The radial energy integral with target area r dr is finite too. This is an
exact test on a pole model; units give the same leading exponents. It refutes
only the claim that logarithmic displacement or Bernoulli Fisher geometry
necessarily makes a pole infinitely distant. Other metrics or likelihood
families need their own calculation. Geometrically, p_i -> sqrt(p_i) embeds
the Fisher simplex in a sphere, so its zero-probability boundary can be at
finite distance. Entropy derivatives diverging there do not contradict (12).

## 6. What genuinely source-sensitive information sees

Instead choose the ORIGINAL real-four-dimensional Gaussian mean family

    g_c(z)=(2*pi*sigma^2)^(-2) exp(-||z-c||^2/(2*sigma^2)),
    c in R4, sigma>0 fixed,

and push it FORWARD by F, writing its density as r_c. On regular target values,

    r_c(w)=sum_i g_c(z_i(w))/|kappa|^2,
    omega_i(w)=g_c(z_i(w))/sum_j g_c(z_j(w)).

Here the probabilities distinguish inverse sheets and depend on c. The score
of r_c is E[(Z-c)/sigma^2 | F(Z)]. The law of total covariance gives the exact
positive information-loss identity

    (1/sigma^2) I_4 - I(r_c)
       = (1/sigma^4) E_c Cov_R4(Z | F(Z)).                      (13)

The left-hand I_4 is the identity matrix; I(r_c) is the Fisher matrix in c.
All quantities are finite: conditional Jensen bounds the output scores by the
Gaussian source second moments. No inverse-sheet growth estimate is needed.
For mu>1 the right side has strictly positive TRACE for every c: on the generic
open there are distinct points with strictly positive posterior weights. For
mu=1 it vanishes almost everywhere. Positive DEFINITENESS is not asserted.

This is a genuine detector of sheet ambiguity, unlike (10). But forcing its
right-hand side to vanish is already an inverse-strength criterion. We have
NOT proved that the Keller condition forces equality in data processing for
this family. Constant volume distortion alone does not do so.

A sharp control is F(z,w)=(z^2,w/(2z)) on C* x C, with determinant one. Fibers
are the two points (z,w),(-z,-w). The usual centered source Gaussian is still
normalized because the deleted line has measure zero. At c=0 posterior weights
are 1/2, the conditional mean is zero, and I(r_0)=0, whereas the input Fisher
matrix is sigma^-2 I_4. This is maximal loss with an exact unit Jacobian. Its
second output is NOT polynomial on the whole plane and its source has nonconstant
units, so it does not refute an actual polynomial-plane equality theorem.
Genuine polynomial automorphisms of arbitrary degree have zero loss, as required.

## 7. Disposition, source receipts and verification

The multiplicative/log reparameterization, logarithmic-integrability criterion,
and target-pulled Fisher/KL argument supply no JC2 exclusion. The concrete
source-dependent family (13) is a useful distinction, not a proved rigidity
mechanism. Reopen only with an independently justified source-specific equality
or other restriction on this posterior covariance, not another renamed entropy.
No thermodynamic entropy-production law follows from polynomiality: a dynamics,
transition kernel and domain would have to be constructed and justified first.

Repository search at the read base covered entropy, Fisher, relative entropy
and logarithmic moments, plus the old logarithmic normalizer material. Fisher
hits concerned unrelated differential equations, not this statistical family.
No exhaustive novelty claim follows from a search. The latest head and its
marked-degree proof, AGENTS, PLAN, prior mass proof and safety rules were read;
intervening nodal/conductor changes were inspected through commit summaries.
The universal log theorem and the adapters (9)-(13) are author arguments here.

Primary literature actually consulted:
* M. Czachor, Unifying Aspects of Generalized Calculus, Entropy 22 (2020), 1180,
  DOI 10.3390/e22101180, PMC7597351: abstract/introduction via indexed primary
  article; direct PMC was a browser challenge and MDPI returned 429. No unaccessed
  theorem is imported. https://pmc.ncbi.nlm.nih.gov/articles/PMC7597351/
* S. Ito, Stochastic thermodynamic interpretation of information geometry,
  arXiv:1712.04311v6, main text equations (1)-(22), especially (11)-(13).
  https://arxiv.org/html/1712.04311v6 . Its master equation and rates, not log
  notation alone, supply the thermodynamic inequalities. No dynamics is imported
  to a Keller source without a construction.
* N. Ay, J. Jost, H. V. Le, L. Schwachhofer, Information geometry and sufficient
  statistics, arXiv:1207.6736v4: abstract, Theorems 3.10-3.11 and their
  conditional-distribution proofs in the HTML. The special identities needed here are proved directly above.
  https://arxiv.org/html/1207.6736v4
* J. Baez, Information Geometry, Part 18: entire supplied exposition, especially
  the restriction to strictly positive probabilities; not a JC2 input.
  https://math.ucr.edu/home/baez/information/information_geometry_18.html

verify.py checks exact supporting algebra, probability replication, Gaussian
scores, pole moments, Fisher distance and positive/negative controls. Its finite
checks do not certify the analytic theorem or arbitrary quantifiers. No fresh
independent reviewer, formal kernel or repository CI has run. The full proof
text, executable and actual output are frozen separately. Shared strategy,
acceptance and instruction files are untouched.
