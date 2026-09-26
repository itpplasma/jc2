# Missing-place conductor and contact directly from an actual chart

26 September 2026. AUTHOR PROOF; fresh independent review required.
Read base 728676fc729d583ae4e88cf0de81158ab55df9c6.
Consumer W16_SCOPE_ASSEMBLY, existing all-prime-adapter-coverage owner.
This computes a source-specific conductor input. It does not claim that the
resulting inequality already contradicts every surviving source.

## 1. Exact local carrier and exceptional boundaries

Keep one actual source chart

    x=u^(-q), y=u^(q+e)(c-beta(1/u)), q,e>=1,
    A=P(x,y), B=Q(x,y) in C[u,c],
    J_(u,c)(A,B)=-q*kappa*u^(e-1), kappa!=0.

Choose a generic target line alpha*P+beta0*Q=gamma and avoid the finite
critical/special values of the nonconstant boundary map c |-> (A(0,c),B(0,c)).
The implicit function theorem gives c=c0+c1*u+... at each selected point,
with c0!=0 and a unit derivative of alpha*A+beta0*B with respect to c.

Use a source frame in which x has maximal pole order at this place. In the
projective chart [x:y:1]=[1:w:v], after subtracting the limiting slope from w,
assume the explicit chart record has

    v=u^q,   w=chi(u)+u^r c(u),
    r=2q+e, chi(u)=-sum_(j in supp beta) beta_j*u^(r-j),
    0<r-j<r.                                            (1)

A term j=r is removed by that linear slope change; a term j>r means this
is NOT the maximal-pole frame and must be re-adapted before this theorem
is applied. No formula below silently uses such a chart. Put E={r-j:beta_j!=0}.
Require gcd(q,E,r)=1. Then the displayed finite initial data already make u
a primitive normalization parameter. If this gcd is larger than one,
additional tail characteristic exponents must be retained instead; do not
pretend the formula is exact in that unprocessed stratum.

These hypotheses are automatic for the displayed pure-beta e=1 charts
q>=2, beta=w^q, and for the q=3,e=1,t=0 profiles below. Broader application
requires matching the actual chart record, not an asserted universal selector.

## 2. Exact self-conductor from a finite gcd tower

Order E as m1<...<ms. Starting d0=q, set di=gcd(d_(i-1),mi) and

    K=sum_i (d_(i-1)-di)*mi,        g=ds
    (K=0,g=q when E is empty).

The plane branch in (1) has self-conductor

    c_self = K+(g-1)r-q+1.                              (2)

All higher terms of c(u) are irrelevant to (2): after the coefficient of
u^r the gcd is already one, and c0 is nonzero. This is a finite
characteristic-exponent calculation, NOT a truncation of unknown P,Q.

Proof. Let zeta run through the q-th roots of unity. For zeta!=1 the
order of w(u)-w(zeta*u) is the least m in E with zeta^m!=1; if none exists
it is r, since gcd(g,r)=1. Exactly d_(i-1)-di roots first separate at mi,
and g-1 separate at r. Hence

    ord_u F_w(u^q,w(u)) = K+(g-1)r,

where F(v,W)=product_(zeta^q=1)(W-w(zeta*u)) is the monic Weierstrass
polynomial of the primitive branch. The conductor exponent is this order
minus q-1.

For completeness, that last identity follows from trace duality. Put
T=C[[v]], O=T[w], Obar=C[[u]]. The trace-dual lattices for the separable
monogenic extensions are O^*=F_w^(-1)O and
Obar^*=(q*u^(q-1))^(-1)Obar. An element a in Obar is in the conductor iff
a*Obar subset O, equivalently a*O^* subset Obar^*. Since Obar^* is an
Obar-module this is equivalent to a/F_w in Obar^*. Therefore the
conductor is (F_w/(q*u^(q-1)))Obar, proving (2).
The trace-dual identity is the usual monogenic different formula; it
also follows by taking the coefficient of the top power in Lagrange
interpolation at the roots of the monic defining polynomial.

## 3. Contact between different generic branches of the SAME chart

Let two distinct branches share chi and have coefficients c0,c0' at u^r.
Their intersection multiplicity is at least

    I_chart=K+g*r=c_self+q-1+r=c_self+3q+e-1.            (3)

Equality holds if c0!=zeta^r*c0' for every zeta fixing all chi exponents.
If one of those equalities holds, the corresponding difference starts
later, so contact increases; the LOWER BOUND remains valid. Count distinct
actual branches only, never different cover representatives of one branch.

Proof. Substitute the first parametrization into the other branch's
Weierstrass equation. The q factors have the same first-separation orders
as in section 2, except that all g roots fixing chi now separate at order
at least r, including zeta=1. Sum their orders. No independently selected
coefficients or source equations have been combined.

## 4. Full generic-pencil conductor and the actual source inequality

Let D be the total degree of the generic polynomial pencil member
C={alpha*P+beta0*Q=gamma}. Write N for the number of DISTINCT actual places
on this curve at the fixed missing prime M. At a generic transverse target
line N=f*deg(Gamma), with f the residue degree, not the quotient stabilizer.
Every such place has the same chi; they may have different c0 values.

For one place p the conductor of the WHOLE reduced projective pencil curve
satisfies

    c_p = c_self + sum_(other branches at the same point) I(p,other)
        >= c_self+(N-1)I_chart.                         (4)

The other branches, including W-places and other missing primes, are not
omitted: their nonnegative contributions are discarded only for this bound.

The exact chart Jacobian gives ord_p(dtau)=e-1, where tau is a linear target
coordinate independent of the pencil equation. Indeed dc/du along the pencil
and J_(u,c)(A,B) show dtau/du is u^(e-1) times a unit.
On the source curve the Keller equation gives dtau=constant*dx/g_y,
g=alpha*P+beta0*Q-gamma. In the projective (v,w) chart,

    dx/g_y = -v^(D-3) dv/F_w,

where F(v,w)=v^D*g(1/v,w/v). Taking orders, including all local branch
factors, gives the exact identity

    c_p=(D-3)q-(e-1).                                  (5)

Combining (3)-(5) yields the source-coefficient contact bound

    D*q >= N*I_chart.                                  (6)

Unlike the earlier free integer ledger, (2)-(6) use the actual Puiseux
coefficients beta and the complete same-source pencil. They do NOT prove
sum e_i f_i deg(Gamma_i)<mu, or any other final contradiction, by themselves.

One can retain rather than drop the cross terms. If T_p is the sum of
contacts with all other-chart or W-branches, and E_p is the sum of excesses
over I_chart within the same chart, the exact remaining budget is

    D*q-N*I_chart = E_p+T_p >=0.                         (7)

This is the correct interface for coupling the SAME generic pencil's
missing and target-infinity branches. E_p,T_p are actual intersection
multiplicities, not new adjustable integers in a proposed source.

## 5. Explicit uniform specializations and tests

For every pure-beta e=1 chart with q=n>=2, beta=w^n,

    chi=-u^(n+1), r=2n+1,
    c_self=n(n-1), I_chart=n(n+2), D>=(n+2)N.           (8)

For q=3,e=1,t=0, beta=a*w^2+b*w^3, r=7:

* b!=0 (including arbitrary a): c_self=6, I_chart=15, 3D>=15N.
* b=0,a!=0: c_self=8, I_chart=17, 3D>=17N.

For q=2 pure beta this gives c_self=2, I_chart=8, D>=4N.
This computes the conductor for the entire generic chart stratum, not
just one chosen numerical source degree. It neither selects such a chart
nor excludes its remaining full Jacobian system.

The companion exact script checks the gcd tower against all root-of-unity
separation counts in named finite samples and, independently, against
resultant/derivative elimination for the (2,3), (3,4), (3,5), and
(4;6,7) branch types with variable coefficient at r. It does not claim a
finite sample proves the all-q formulas. No graph promotion is authorized.

## 6. Next actual theorem, not another count

On a maximal-pole common source frame, match each primitive record to
(1)-(7). Then derive restrictions on the actual E_p and T_p from the
single defining pencil and its full-J origin, or verify a stronger
source-implied characteristic-pair constraint. A mere nonnegative choice
of E_p,T_p is not a proof of realizability; merely differentiating (5)
adds no obstruction. The missing global contradiction remains explicit.
