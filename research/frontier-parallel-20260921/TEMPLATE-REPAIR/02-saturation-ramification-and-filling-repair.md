# Repairs to torsion/38--39: saturation, ramification, and the marked filling sign

Author: GPT-6 Astra Pro, 21 September 2026. **AUTHOR-REPAIR; independent review pending.** This is not a Luna review or a JC2 closure. Consumer: torsion/38--39, with C/200's member boundary retained.

Source pins: initial `9af5891ff9ef7c2df751ef615d2a967ecfed854a`; refreshed to `a1c2a40158a0b4adf3f5825d946ed4ca0516e280`. Torsion/38 blob `cdabc2e8941dddcae044ef22b34a1869b541b61c`; the refreshed torsion/39 blob is `feabd72233be2d603ea1b5bf6902fc34c381ca83`. Concurrent enumeration and parity-spectral work is preserved. The separate certificate theorem is `01-two-spare-degree-certificate.md` in this directory. No novelty claim is made.

## 1. Rigidity equality: fibre multiplicities are ramification-weighted

The core of torsion/38's Theorem R survives. Suppose `h C[t]_(<=s-1-D) subset L0` and `L0=C[p]_(<=s-1)`, where `deg p=r>=2` and `deg h=D`. If `D<=s-2`, then both `h` and `t h` lie in `C[p]`, implying `t in C(p)`, contrary to `[C(t):C(p)]=r`. Hence `D>=s-1`. If equality holds, `h=A(p)` for a polynomial `A`.

The subsequent interpretation as **equal multiplicities on a fibre is wrong at a ramified point**. The correct formula is

    ord_a(h) = e_a(p) ord_c(A),
    c=p(a),   e_a(p)=ord_a(p(t)-c).

Proof: write `A(u)=(u-c)^ell U(u)` with `U(c)!=0`, and `p(t)-c=(t-a)^e V(t)` with `V(a)!=0`; substitution gives order `e*ell`.

Thus the equality case consists of complete fibres with multiplicities proportional to their ramification indices. On an unramified fibre these raw multiplicities are equal; more generally, they are equal whenever the ramification indices on that fibre coincide. In terms of the jet presentation, `K_a+1=e_a(p) ell_c`. A missing point of a fibre or inconsistent ratios `(K_a+1)/e_a(p)` rules out equality and forces `D>=s` in the rigid setting.

Exact countercontrol, already implicit in torsion/38's D5 example:

    p=t^3-3t,       h=p+2=(t-1)^2(t+2).

The two points above `c=-2` have multiplicities two and one, not equal multiplicities. This corrects the equality statement, not the inequality `D>=s-1`.

Also preserve the hypothesis `C[p]_(<=s-1) subset L0` explicitly. Arbitrary homogeneous jet equations do not imply shear invariance (C/200). Finally, `D` is a weight of the chosen jet presentation; it is not automatically an intrinsic singularity invariant or twice a delta invariant.

## 2. Rank two: repair the generator without losing degree descent

Write `R=C[u]`, with `u=p(t)`, `K=C(u)`. The free `R`-basis of `C[t]` is

    1,t,...,t^(r-1).

Suppose `M_L` has rank two and contains `1`, and choose any direction `m in L0` not in `R`. Such an `m` exists when the generic pair-separation condition holds. The original triple-orbit argument may establish the rank bound; the repair below starts at that bound and does not enlarge its monodromy scope.

Expand uniquely

    m = a_0(p) + sum_(i=1)^(r-1) a_i(p)t^i,
    d(u)=monic gcd(a_1(u),...,a_(r-1)(u)),
    h1(t)=sum_(i=1)^(r-1) (a_i/d)(p)t^i.

Then

    (K M_L) intersect C[t] = R direct-sum R h1.

**Proof.** Rank two and independence of `1,m` give `K M_L=K+K h1`. If `f=A+B h1` in this space is a polynomial, comparison in the free basis shows `B(a_i/d) in R` for every `i>=1`. Since the nonzero coordinates `a_i/d` have gcd one, a Bezout combination gives `B in R`; comparison of the coefficient of `1` then gives `A in R`. The reverse inclusion is immediate. This proves the asserted saturation, with no assertion that its primitive generator belongs to the original direction space.

**Degree proof.** The leading degrees of the nonzero terms `(a_i/d)(p)t^i` are distinct modulo `r`. In particular `deg h1` is not divisible by `r`. In

    m=a_0(p)+d(p)h1

the two displayed summands cannot cancel their leading terms: their degrees have different residues modulo `r`. Therefore

    deg h1 <= deg m <= s-1.

Every `q in L` consequently has an actual polynomial expression

    q=A_q(p)+B_q(p)h1,      A_q,B_q in C[u].

This preserves the useful lower-degree R2 conclusion. What must be removed is the stronger, unsupported assertion **`h1 in L0`**. A primitive generator of a saturated module need not be an allowed original deformation.

### Exact countercontrol to generator-in-L0

Take

    p=t^3-t, s=10,
    L0=span_C(1,p,p^2,p^3,(p+1)t,(p^2+1)t),
    q_*=p^3 t,       L=q_*+L0.

All directions have degree at most nine, and `L0` contains every `C[p]` polynomial in that degree range. The generated module has rank two, generic pairs are separated, and every triple evaluation has rank at most two. Its saturation is `R+Rt`, since

    t = ((p^2+1)t - (p-1)(p+1)t)/2.

No direction can serve as a primitive generator: the nonconstant-coordinate coefficient of a direction is `alpha(u+1)+beta(u^2+1)`. This cannot be a nonzero constant. To generate a module containing both `(p+1)t` and `(p^2+1)t`, that coefficient would have to divide both coprime polynomials, hence be a unit, a contradiction.

This is a control on the asserted linear-algebra inference, not a Keller-source example or a claim about an exact singularity stratum. It can be encoded as a homogeneous finite-jet kernel by taking its degree-at-most-ten part to be `L0+C q_*` and adjoining `t^11 C[t]`. No source applicability is inferred.

## 3. Marked vertical filling: the pullback slope has negative fibre exponent

Let `C1` be the polynomial curve parametrized by `(p(t),h1(t))`, and `C` the curve parametrized by `(p(t),A(p(t))+B(p(t))h1(t))`, where `B` is not identically zero. Put

    phi(u,v)=(u,A(u)+B(u)v),
    V=union_(B(c)=0) {u=c},
    G0=pi_1(A^2 minus (C1 union V)).

The map `phi` is an isomorphism between the two complements with `V` removed. A filling relation must be computed by **pulling back a target meridian**, not by pushing forward a source meridian and mistaking that loop for the target meridian.

Here are explicit conventions. Around one zero `c`, take a small disc containing no other zero of `B`. All points of `C1` above that disc have bounded `v` coordinate: `p` is finite and `h1` is polynomial. On the resulting outer product torus let

- `mu_c` be a counterclockwise base loop with `v` fixed outside all these points;
- `delta_c` be the counterclockwise outer fibre loop, the positive product of the actual fibre meridians.

Use common paths to the global base point; changing those paths conjugates the relations. The two torus classes commute. Put `k_c=ord_c B`.

A positive target meridian to `V` can be represented by a small counterclockwise `u` circle with `w=w0` fixed, where `w0!=A(c)`. Its pullback has

    v(u)=(w0-A(u))/B(u).

For a sufficiently small circle it stays in the outer fibre region. The numerator and the nonvanishing unit factor of `B/(u-c)^k_c` have winding zero. Thus its fibre winding is `-k_c`; its base winding is one. Its class on the outer torus is

    mu_c delta_c^(-k_c).

Adding a divisor back kills the normal closure of its meridian. Consequently, with precisely these positive conventions,

    pi_1(A^2 minus C1) = G0 / << mu_c : B(c)=0 >>,
    pi_1(A^2 minus C)  = G0 / << mu_c delta_c^(-k_c) : B(c)=0 >>.

This replaces torsion/39's positive-exponent formula under the stated positive fibre-meridian convention. Using an oppositely oriented `delta_c` changes the printed sign, but it must change the convention as well. An unspecified base loop at a generic point is not a substitute for this outer-torus framing.

### Exact H1 falsifier for the old positive sign

Take `p=t^3-t`, `h1=t`, `A=0`, `B=u`. Then

    C1: f1(u,v)=u-v^3+v=0,
    C:  f(u,w)=u^4+u^2 w-w^3=0,
    f(u,uv)=u^3 f1(u,v).

In coordinates `(linking with C1, linking with V)`, the induced forward map on `H1` is

    (a,b) |-> (a+3b,b).

A target `V` meridian has coordinates `(0,1)`, so its preimage must have coordinates `(-3,1)`. The outer fibre loop links `C1` three times, so `mu delta^(-1)` has exactly these coordinates. The old `mu delta^(+1)` instead maps to `(6,1)` and cannot be that target meridian. This exact polynomial identity detects the sign error without claiming that a homology computation proves the entire fundamental-group statement.

## 4. What the repairs do not prove

- The pair-orbit and triple-orbit arguments do not themselves classify all non-3-transitive polynomial monodromy. No reduction of all exceptional cases to a Chebyshev list is imported here.
- Saturation gives polynomial lower-degree coordinates, not a same-class Keller-source induction. Although `C(p,q)=C(p,h1)` when `B!=0`, the degrees, exact singularity stratum, admissible infinity data and required marked source action still need transport. A smaller curve with cyclic group can acquire a noncyclic group under a twisted filling; cyclicity is not an induction invariant supplied by this formula.
- Varying `p` and singular positions does not simply enlarge one fixed linear space with unchanged evaluation maps. A joint-stratum argument requires its own family and topology.
- The universal-to-particular-member C/200 adapter remains open. Neither these repairs nor the new degree bound identifies every nonordinary member with a generic member.

## 5. Handoff

Use the primitive `h1` formulation, ramification-weighted equality and explicitly based negative slope in any downstream proof. Independently review the algebra and the outer-torus argument in separate scopes. The nearby `check_template_repairs.py` supplies exact polynomial, finite certificate and H1-coordinate controls; it does not constitute independent review or universal source forcing. The canonical proof graph and JC2 terminal status must not be promoted on the strength of this author repair alone.
