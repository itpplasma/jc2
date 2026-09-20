# D0-18: divisible-depth outer maps force a unit power on the Keller fibre

2026-09-20. **AUTHOR-PROOF; fresh independent Luna review required.**
This strengthens D0/17 at the exact arithmetic stratum that its valuation
argument deliberately left open. No unrestricted JC2 conclusion is claimed.

## 1. Setup

Let P,Q in C[x,y] satisfy J(P,Q)=kappa in C*, and assume P is irreducible.
Let d>=2, a>=1 and

    H(p,t)=t^d + sum_(i=0)^(d-1) p^(b_i)c_i(p)t^i,

with b_i>=0 and c_i in C[p]. Suppose a rational T in C(x,y) satisfies

    Q=P^a H(P,T).                                        (1)

D0/17 proves that necessarily d divides a. Write a=dk.

## 2. Exact reduction on the literal fibre P=0

Let v_P be the prime-divisor valuation. D0/17 gives

    v_P(T)=-k.

Hence

    Z=P^k T

has valuation zero. Multiply (1) out without localization:

    Q = Z^d
        + sum_(i<d) P^(k(d-i)+b_i)c_i(P) Z^i.           (2)

Every exponent k(d-i)+b_i is strictly positive. Although Z is only rational
a priori, v_P(Z)=0 means it is regular at the generic point of P=0 and has a
well-defined residue z in the function field C(P=0). Reducing (2) at that
generic point gives

    q = z^d,                                             (3)

where q is the residue of Q.

The Keller identity makes dq nowhere zero on the smooth curve P=0: locally
dP,dQ are a basis of cotangent space, and dQ restricts to a nonzero cotangent
on the tangent line ker(dP). Therefore q is nonconstant and has no ramification
point on the affine fibre.

Differentiate (3):

    dq=d z^(d-1) dz.

If z vanished at an affine point at which it were regular, dq would vanish
there. Thus every regular realization of z on the affine fibre is zero-free.
The only remaining issue is whether Z can have isolated poles on P=0 away from
its generic point.

It cannot. Equation (2) controls them. At a closed point of the smooth fibre,
let w be its curve valuation. Q is regular. If w(Z)<0, then Z^d is the unique
lowest-w term on the right because every other term contains a positive power
of P and vanishes identically after restriction to the fibre; equivalently,
work in the two-dimensional regular local ring and reduce after multiplying by
the minimal denominator. This contradicts regularity of Q. Therefore z is a
global regular function on the whole affine fibre.

Consequently

    z in O(P=0)^*,    q=z^d.                             (4)

This is a necessary condition for every rational solution (1) in the divisible
depth stratum.

## 3. Unit-rigid fibre corollary

If

    O(P=0)^* = C*,

then (1) is impossible for EVERY a>=1.

For d not dividing a this is D0/17. If a=dk, (4) makes z constant, hence q
constant, contradicting the nowhere-zero differential of Q along P=0.

Thus the one-variable monic outer construction is completely excluded whenever
one literal Keller fibre has no nonconstant units.

This corollary is source-level and does not assume T descends through R_n.

## 4. What survives

The exact surviving possibility has all of the following properties:

1. a=dk;
2. the smooth irreducible fibre P=0 has a nonconstant unit z;
3. Q restricted to that fibre is the d-th power z^d;
4. Q|_(P=0) is unramified, forcing z itself to be unramified and zero-free.

This is much narrower than mere valuation compatibility. It says that a
surviving constructor must encode a nontrivial C* direction on the actual
Keller fibre.

It does NOT prove such a fibre impossible. Smooth affine curves can have
nonconstant units, and no theorem is imported here claiming otherwise for every
irreducible fibre of a hypothetical Keller coordinate.

## 5. Relation to the cusp-admissible family

For

    Q=P^a(T^3-3PT),

D0/17 excludes a not divisible by 3. If a=3k, any rational T would force

    Q|_(P=0)=z^3

for a nonconstant unit z on P=0. Hence the branch-admissible cusp mechanism can
survive the source divisor only on a fibre carrying this explicit cubic unit
structure.

This identifies the next exact target: either rule out such unit-power
restrictions for an irreducible Keller fibre, or construct one and continue the
full bracket equation.

## 6. Fresh-Luna obligations

1. Check that v_P(T)=-k follows without cancellation from D0/17.
2. Rebuild (2), including every exponent k(d-i)+b_i>0.
3. Justify global regularity of z at every closed point of P=0; do not infer it
   merely from generic valuation zero.
4. Verify that J(P,Q)!=0 makes d(Q|_(P=0)) nowhere zero.
5. Check the zero-free conclusion and the constant-unit corollary.
6. Keep the nonconstant-unit fibre case explicitly open.

Executed: exact written local algebra and live GitHub synchronization.
Not executed: CAS, Lean, repository gate, or independent review.
