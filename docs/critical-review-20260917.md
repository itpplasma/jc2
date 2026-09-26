# Critical review, 17 September 2026

A review of the whole programme: what was stopped that may deserve reopening,
what is live but inefficient or futile, what has never been tried, and a
concrete ansatz for the object the project keeps reaching. Written by the
controller; every claim below is either elementary and derived here, or
labelled as a check someone must perform.

## 0. One derivation first, because it changes the ranking

U5 note 02 fixes the identification: for a non-affine Keller pair with ordinary
degrees `d=deg P`, `e=deg Q` and `g=gcd(d,e)`, the ordinary leading forms are
`alpha H^r`, `beta H^s` with `r=d/g`, `s=e/g` and **`deg H = g`**. The RNS
survivor normalizes `H=x^u y^v`, so

    g = gcd(deg P, deg Q) = u + v.

Heitmann 1990 proves `gcd(deg P, deg Q) >= 16` for any counterexample. Hence
every RNS survivor satisfies

    u + v >= 16,   u != v,   gcd(r,s)=1,   1 < r < s.

The finite CAS corpus runs at `(u,v)=(1,2)`, `(2,3)`, `(3,2)` and `x^4y^6`,
that is `u+v` in `{3,5,5,10}`. **Every one of the 1005 certified families lies
in a region where a 1990 theorem already excludes a counterexample.** The
computations are a valid test of the machinery and a valid fixed-system
certificate; they are not evidence about JC2, and no amount of further
enumeration at those parameters can become evidence.

If Moh's classical degree exclusion is also applicable in the form "no
counterexample with both degrees at most 100", the smallest surviving parameter
sets are already large - `(g,r,s)=(17,6,7)` gives `deg P=102`, `deg Q=119` -
which is worth knowing before anyone designs another exact search.

**Action: verify Heitmann's exact hypotheses and Moh's exact statement against
this identification before anything else.** If they hold as quoted, the
survivor's parameter region is bounded below for the first time, and the
project has a quantitative picture of what it is hunting.

## 1. Stopped work worth reopening

**The non-proper value set, as the primary object.** This is the strongest
candidate. For a Keller map, `S_f` empty implies proper implies finite implies,
with etale, an automorphism; Jelonek proves `S_f` is either empty or a
hypersurface. So JC2 is *equivalent* to `S_f = empty`, and `S_f` is a **finite
global object of bounded degree**, unlike every weight-homogeneous quantity the
current route manipulates. The repository already owns the machinery that
touches it - the escaping-branch construction of the R17 first-face argument
builds arcs going to infinity in the source with finite target limit, i.e.
points of `S_f`, and Chau's line-component theorem is the consumer that fires.
It has never been staffed as the primary object, only as a lemma supplier.

**Everything else that was stopped should stay stopped.** The gradient/support
route is Oka 1983 with its producer refuted by Briancon 1985. The two-ended
squeeze died by an explicit quadratic-versus-linear gap and 323,718 unexcluded
sectors. Counterexample property mining was refuted by a second higher-dimensional
example. The global boundary route needs a universal lower self-intersection
bound that P2's forced-minimal family shows cannot come from minimality, tree,
frame or Camacho-Sad data. D1's local implication is false. Generic H9/H10
saturation still has no producer. None of these should be reopened without the
control in `docs/route-ledger.md` being rerun first.

## 2. Live work that is inefficient or futile

**Futile as currently framed.**

- *Further CAS enumeration.* Section 0 removes its evidentiary value entirely,
  and mechanism extraction over all 1005 duals already showed there is no
  support-independent certificate to lift. Stop the six-parameter escalation
  now; keep the corpus only as a falsifier for proposed all-support identities.
- *More edge and row identities inside RNS.* Every such identity is
  weight-homogeneous, and `kappa` enters the system in exactly one place. A
  weight-homogeneous apparatus cannot terminate on an object that reproduces
  itself at the next face, which is precisely what the shared signed face
  proves the survivor does. The two standing falsifiers already refute
  edge-only and row-only closure. The last three checkpoints produced structure
  and no exclusion; two of them were neutralized by their own controls.

**Circular, and nobody has said so.** U4's own conclusion is that universal JD
on `B_2` is *equivalent* to the absence of bracket-one pairs - which is exactly
what the Poisson lane is trying to decide. Two lanes are each waiting for the
other's output. One of them must be re-scoped or closed.

**Inefficient but worth keeping.** The arbitrary-rank last row keeps producing
genuine unbounded family theorems (the MC family) and genuine falsifiers, but
its terminal gap - polynomiality forces the index to be a unit - is generic
degree one again. It is a good sector-theorem factory and a poor closer; fund
it as the former. The conductor lane is a restatement of degree one and should
stay an interface. P1/P2 are already demoted to interpretation.

## 3. Never tried, and cheap

1. **Apply the classical numerical constraints to the survivor** (section 0).
   Nobody has ever multiplied `g >= 16` into the RNS parameters.
2. **GGV's classification of possible counterexample shapes** (J. Algebra 471)
   against the RNS parameters, with the degree-gcd versus degree-sum minimality
   bridge stated explicitly rather than assumed.
3. **One place at infinity.** If some fibre of `P` is irreducible with one
   place at infinity, Abhyankar-Moh embedding theory makes `P` a variable and
   the pair an automorphism. Whether the RNS survivor can be forced into or out
   of that case has never been asked here.
4. **The approximate-root frame** (section 4), which is the technical content
   of the ansatz below.

## 4. Ansatz for the classical hard core

The object the project keeps reaching is: `P,Q` polynomial, top forms
`alpha H^r`, `beta H^s` with `gcd(r,s)=1`, `r,s>1`, `deg H = gcd(deg P,deg Q)`.
This is the classical hard core of the plane conjecture, not an artefact of the
route. What follows is a proposal with a named monotone quantity, stated so it
can be attacked or refuted quickly.

### 4.1 `P` is never an exact power

If `P=G^k` with `k>=2` and `G` nonconstant, then

    J(P,Q) = k G^(k-1) J(G,Q),

which vanishes on `G=0`; a nonzero constant does not. So **no component of a
polynomial Keller pair is an exact power**, although its leading form is one.
This one line uses polynomiality of `Q` and is exactly what the standing
rational falsifier `P=C^r`, `Q=C^s+Z/(rC^(r-1))` violates - there `P` *is* an
exact power and `Q` has poles. The gap between "leading form is an `r`-th
power" and "`P` is not an `r`-th power" is where the whole problem lives, and
Abhyankar-Moh built the tool that measures it.

### 4.2 Work in the approximate-root frame, not the formal-root frame

Let `D = delta_r(P)` be the **polynomial** `r`-th approximate root of `P`
(monic in `y`, `r | deg_y P = rv`, `deg D = g`, top form `H`). Put

    R = P - D^r,     S = Q - beta D^s.

By 4.1, `R != 0`. Abhyankar-Moh's Tschirnhausen bound gives
`deg_y R < deg_y P - v`. Substituting into the Jacobian and using
`J(D^r,D^s)=0`:

    D^(r-1) [ r J(D,S) + s beta D^(s-r) J(R,D) ] + J(R,S) = kappa.     (AR)

This is the RNS equation again - with three differences that matter. `D` is an
actual polynomial rather than a monomial; `R,S` are actual polynomials with
proved degree bounds rather than remainders constrained only by a rectangle;
and every coefficient of the expansion is a literal polynomial, so the support
wedge that the log-chart lane could not bridge is automatic. The formal root
`p^(1/r)` and its infinite corrected tails, which produced the pole controls
that refuted the last two mechanisms, do not appear.

### 4.3 A monotone quantity, in the original ring

Reduce (AR) modulo `D^(r-1)`:

    J(R,S) = kappa   (mod D^(r-1)).                                    (AR')

R17 normal-cofactor rigidity says `J(R,S)` and `J(P,Q)` cannot both be nonzero
constants, so `J(R,S) != kappa` identically. Therefore `D^(r-1)` divides the
nonzero polynomial `J(R,S) - kappa`, giving a hard lower bound

    deg R + deg S - 2 >= (r-1) g,

against the Abhyankar-Moh upper bounds on `deg R` (and, once the compatibility
of `delta_r(P)` with `delta_s(Q)` is settled, on `deg S`). The candidate
monotone quantity is `deg R + deg S`: it is a nonnegative integer in the
original polynomial ring, it is bounded above by the Tschirnhausen theory and
below by (AR'), and it is not weight-homogeneous, so the fixed-point objection
that defeats the current row algebra does not apply to it.

### 4.4 What must be proved, and what would kill it

Three obligations, in order:

1. ~~`deg S <= e - g`~~ **SUPERSEDED 17 September, after reading Abhyankar-Moh
   1973 II.** Proposition 6.2 makes the bound on `R` the approximate root's
   defining property, and Lemma 5.7's G-adic expansion gives a unique
   `Q = sum_{i<=s} E_i D^i` with `deg_y E_i < v`, forcing `E_s = beta`. The
   obligation is now the single finite question: **does the Jacobian condition
   force `E_{s-1} = 0`?** See `docs/literature-statements.yaml`, AM73-GADIC.
2. A dichotomy at each level: either the next face of `(R,S)` carries a simple
   nonzero root - in which case the existing escaping-branch argument and
   Chau's line-component theorem fire unchanged - or the remainder degree drops
   strictly. Finiteness of the Newton polygon then terminates the induction.
3. Closing the two-sided inequality of 4.3, or exhibiting the survivor that
   satisfies it.

Falsification tests, to be run before investing: the rational control of 4.1
must die at step 4.1 (it does: `P` is an exact power), and the polynomial-`Q`
control `H=y^2(xy-alpha)`, `P=H^2+1/y` must die at step 4.2 (it does: `P` is
not a polynomial, so it has no approximate root). Both standing falsifiers fail
this ansatz for structural reasons, which is the first time that has been true
of a proposed mechanism here.

Honest risk: approximate roots are Abhyankar-Moh's tool, the classical
literature has used them on this problem for fifty years, and this
repository's own retired Magnus and polynomial-part-crossing routes stalled in
exactly the remainder-degree bookkeeping of 4.3. The reason to try anyway is
that none of those attempts had the R17 inputs - the shared signed face, the
rigidity theorem that forbids `J(R,S)=kappa`, and the escaping-branch consumer -
which are what turn the bookkeeping into a two-sided squeeze. Time-box it to
two checkpoints and hold it to the stop test in `PLAN.md`.

## 5. Ranked consequence for the plan

1. ~~Verify the classical bounds~~ **DONE 17 September**: read in the primary
   text, and strengthened - the gcd is also composite (Abhyankar et al 1994).
2. Open the approximate-root packet (section 4), obligation 1 first.
3. Staff the non-proper value set as a primary object (section 1), since it is
   where the only mechanism that ever used global polynomiality already lives.
4. Stop CAS enumeration; keep the corpus as an oracle.
5. Re-scope or close one of the U4/Poisson pair; they are circular.
6. Keep the last-row lane as a sector-theorem factory, aimed at a paper.
