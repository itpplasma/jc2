# Full beta-two source-linear digit closure

12 September 2026. AUTHOR PROOF with exact bounded replay; independent review
pending. Original unrestricted plane JC2 remains OPEN.

This closes the entire depressed source-compatible beta=2 digit chart, not only
the t-independent subchart or a finite rank sample.

## Statement

Let p >= 2, q > p, and retain every effective Magnus mode

    I_(p,q) = {r : 1-p <= r <= q, p does not divide r}.

In the source chart x=z^2, w=zt, write

    D=t^2+d(x),
    C_h=b_h(x)+w*a_h(x),       0 <= h <= p-2,

with arbitrary polynomial d,a_h,b_h and arbitrary fixed Magnus constants.
Then the full canonical equations cannot have

    R_1=...=R_(p-1)=0,
    R_p=eta*z*t+rho,       eta != 0.                    (1)

No endpoint assumption or post-scalar tail truncation is used.

## Proof

Expand at z=0. Since x=z^2,

    D=t^2+d(0)+O(z^2),
    C_h=b_h(0)+z*t*a_h(0)+O(z^2).                        (2)

At order z^0, every raw D-adic block F_k is independent of t. Division by
the monic quadratic D therefore has zero quotient, so R_k^(0)=F_k^(0).
The first p-1 equations in (1) give F_h^(0)=0 for 1 <= h < p.

At order z^1, every raw block variation has t-degree at most one. Division by
the order-zero quadratic again has zero quotient, so

    dot(R_h)=dot(F_h).                                  (3)

Because the full equations R_h=0 hold as polynomials, (3) gives
dot(F_h)=0 for 1 <= h < p. The exact full boundary syzygy, differentiated at
order z^1, is

    dot(F_p) + (1/p) sum_(h=1)^(p-2) h*
        (dot(C_h)*F_h^(0) + C_h^(0)*dot(F_h)) = 0.       (4)

Both terms in every summand vanish. Hence dot(F_p)=0, and (3) at k=p gives
dot(R_p)=0. This contradicts the required coefficient eta of z*t in (1).

Source parity independently says the t-carrier coefficient sigma(z) in R_p is
odd in z. Once its constant and linear terms are absent, sigma belongs to
z^3*C[z^2], whereas (1) requires sigma=eta*z.

The argument is uniform in p,q, all fixed Magnus zero strata, all digit-zero
strata, and all polynomial choices of d,a_h,b_h. It retains every later tail.

## Frontier effect and non-claims

This removes beta=2 from the source-compatible producer problem entirely. The
remaining producer begins at beta >= 3, or outside the depressed
source-linear chart. The result is a coefficient-field/source-chart theorem;
it does not construct an actual Keller pair, prove endpoint compatibility for
beta >= 3, or establish original-plane polynomial descent. It is not a proof
of JC2.

Replay: `check_beta2_source_linear_digit_closure.py`.
