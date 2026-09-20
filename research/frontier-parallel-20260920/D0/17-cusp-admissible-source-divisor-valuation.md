# D0-17: cusp-admissible outer maps fail by an exact source-divisor valuation

2026-09-20. **AUTHOR-PROOF; fresh independent Luna review required.**
No Keller counterexample or unrestricted JC2 proof is claimed.

Live pre-write `main`: `895fad001d8dd649483ffa3c772e5965680eeb92`.
This packet stays inside the D0 write scope and does not edit shared records.

## 1. Why this family is materially different

D0/15 excluded several finite intermediate-field constructors because their
affine target branch curves had positive genus or a nonconstant unit. Those
tests are only necessary conditions. A genuine Keller nonproper component may
instead be a singular polynomial curve with one place at infinity.

The simplest outer map that deliberately passes those branch-curve screens is

    g(p,t)=p(t^3-3pt).

Its nontrivial critical branch is t^2=p and has target image

    (p,v)=(t^2,-2t^5),   v^2=4p^5.

This is a singular polynomially parametrized rational curve with one place at
infinity. Thus positive genus, nonconstant-unit, smooth-A1, and
non-polynomial-parametrization objections do not reject it.

Nevertheless it cannot occur over a polynomial Keller pair. The obstruction is
not branch geometry but the integral valuation at the literal divisor P=0.

## 2. General valuation theorem

Let P,Q in C[x,y] satisfy

    J(P,Q)=kappa in C*.

Assume P is irreducible. (For the intended JC2 application one may first use
the repository's separately established target change giving irreducible
closed P-fibres; that upstream adapter is not reproved here.)

Fix integers d>=2 and a>=1 with d not dividing a. Let

    H(p,t)=t^d + sum_(i=0)^(d-1) p^(b_i) c_i(p) t^i,

where b_i>=0 and c_i(p) are arbitrary polynomials. Then there is no rational

    T in C(x,y)

satisfying

    Q = P^a H(P,T).                                      (1)

All degrees and coefficients c_i are unrestricted.

### Proof

Let v be the discrete valuation of the prime divisor P=0 in C(x,y), normalized
by v(P)=1.

First,

    v(Q)=0.                                               (2)

Indeed v(Q)>0 would mean P divides Q in C[x,y]. Writing Q=P R would give

    J(P,Q)=P J(P,R),

contradicting the nonzero constant kappa. Since Q is polynomial, v(Q)>=0,
so (2) follows.

Divide (1) by P^a:

    Q/P^a = T^d + sum_(i<d) P^(b_i)c_i(P)T^i.            (3)

The left side has valuation -a.

Put m=v(T), an integer because v is a genuine divisorial valuation of the
rational function field.

If m>=0, every term on the right of (3) has nonnegative valuation, impossible
because the left side has valuation -a<0.

Hence m<0. The leading term T^d has valuation dm. For every i<d,

    v(P^(b_i)c_i(P)T^i) >= b_i+i m > d m.                (4)

The strict inequality uses b_i>=0, m<0 and d-i>0; if c_i(P)=0 the valuation
is infinity and (4) remains true. Therefore T^d is the unique lowest-valuation
term on the right of (3), so no cancellation is possible and

    -a = d m.                                             (5)

But m is an integer. Thus d divides a, contradicting the hypothesis. QED.

The proof retains P=0 itself and uses no completion, finite jet, numerical
root, generic parameter specialization, or assumption that T is polynomial.

## 3. The cusp constructor is excluded exactly

Take d=3, a=1 and

    H(p,t)=t^3-3pt.

Then d does not divide a, so the theorem proves:

**Corollary.** There are no polynomial Keller coordinates P,Q with irreducible
P and rational T satisfying

    Q=P(T^3-3PT).                                         (6)

The outer map has derivative

    g_t=3p(t^2-p).

Its nontrivial critical branch t^2=p maps birationally to the cusp

    v^2=4p^5,

via p=t^2, v=-2t^5. The other critical component p=0 is retained rather than
discarded; it is exactly where the source-divisor valuation obstruction lives.

Thus (6) is an explicit control showing that satisfying the known affine
branch-curve admissibility conditions is still far from producing a Keller
counterexample.

## 4. Sharpness and surviving divisible-depth stratum

The arithmetic condition is sharp for this valuation mechanism. If d divides
a, equation (5) allows the integer pole order m=-a/d. The theorem makes no
claim in that stratum.

For example, with a=d and H=t^d, the rational equation

    Q=P^d T^d

has the formal valuation-compatible solution T=(Q)^(1/d)/P only after an
algebraic root extension; this is not asserted to lie in C(x,y). The point is
only that the integral valuation no longer contradicts it.

A useful next constructor must therefore either:

1. use divisible pole depth d|a at every source divisor contributing a leading
   t^d pole; or
2. arrange at least two terms of equal minimal valuation so cancellation can
   occur; or
3. abandon a one-variable outer equation Q=P^a H(P,T).

Option 2 is the structurally new direction: it requires Newton-polygon balance
at the actual P-divisor rather than another generic branch-curve adjustment.

## 5. Transfer and scope

The theorem is an original-plane statement. It does not require the R_n
decoder and applies to an arbitrary rational T in the full source field.

If a proposed R_n bracket-one pair decodes to native P,Q and introduces a
rational auxiliary T satisfying (1), the theorem applies after verifying the
literal irreducible P-divisor hypothesis. No trace regularity or descended-mate
assumption is needed.

The result does not show that every counterexample admits such an auxiliary T,
does not close POISSON_BRACKET_ONE, and removes no A0/B0/C0/E parent.

## 6. Fresh-Luna obligations

1. Rebuild v(Q)=0 directly from the Keller identity and irreducibility of P.
2. Check (4) for c_i divisible by p, c_i=0, i=0, and b_i=0.
3. Verify that no equal-minimum cancellation is hidden when m<0.
4. Recompute the cusp branch of g=p(t^3-3pt), including the p=0 critical
   component and the birational parametrization.
5. Check the exact upstream scope under which the chosen target coordinate P
   may be assumed irreducible; do not promote that adapter silently.
6. Treat d|a as open for this theorem. Do not infer impossibility there from
   the present valuation alone.

Executed: exact written valuation algebra and live GitHub synchronization.
Not executed: CAS, Lean, repository gate, or independent review.
