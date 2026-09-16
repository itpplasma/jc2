# R12-09 continuation: the common infinity direction and failure of the avoiding-line route

Date: 2026-09-16
Branch: `worker/r12-09-euler-pencil-20260916`
Evidence: AUTHOR PROOF for the deductions below, conditional only on the quoted Chau nonproperness theorem at its exact scope. No JC2 status promotion.

## 1. Setup and quoted input

Let `F=(P,Q): A2 -> A2` be Keller, generically finite of degree `mu`, and suppose its nonproperness curve `S_F` is nonempty. After a linear change in the target, arrange

    deg P = K*d < deg Q = K*e,   gcd(d,e)=1.

(If the original degrees are equal, the top homogeneous forms are algebraically dependent; in equal degree they are proportional, so one target linear combination lowers degree. The Keller determinant changes only by the nonzero determinant of the target linear change.)

We use Nguyen Van Chau's theorem in the following quoted form: every irreducible component `Gamma_i` of `S_F` admits a polynomial parametrization whose coordinate degrees have ratio `d:e`, and the whole nonproperness curve has one point at infinity. Passing to the normalization gives a polynomial normalization

    nu_i(t)=(p_i(t),q_i(t)),
    deg p_i = m_i*d,
    deg q_i = m_i*e,

for an integer `m_i>=1`. Indeed any polynomial parametrization factors through the normalization by a polynomial self-map of `A1`; taking degrees and using `gcd(d,e)=1` gives the displayed form.

Let `w_i>=1` be the generic sheet loss on `Gamma_i` and put

    A := sum_i w_i*m_i.

Then `deg Gamma_i=m_i*e`.

## 2. The unique infinity tangent is the line at infinity

In the projective chart `Q!=0` around the common point at infinity, write `u=1/t`. Then

    P/Q = (lead(p_i)/lead(q_i))*u^(m_i*(e-d)) + higher,
    Z/Q = (1/lead(q_i))*u^(m_i*e) + higher.

Because `0<e-d<e`, the first nonzero local coordinate has order `m_i(e-d)`, strictly smaller than `m_i e`. Hence the projective tangent of every normalized branch at the common point is

    Z=0 = L_infinity.

This has an immediate consequence which reverses the earlier Fable LINE hope.

**Theorem 2.1.** If `S_F` is nonempty, every affine target line meets `S_F` in the affine plane. In particular no affine line can satisfy the avoiding-line hypothesis of R11-21.

Proof. It is enough to use one irreducible component `Gamma_i`. Let `Lbar` be the projective closure of an affine line `L`.

- If `Lbar` does not pass through the unique point `p_infinity` of `Gamma_i`, Bezout forces all `deg Gamma_i` intersections to be affine.
- If `Lbar` passes through `p_infinity`, its tangent there is `Lbar`, whereas the branch tangent of `Gamma_i` is `L_infinity`. Since `Lbar != L_infinity`, the local intersection multiplicity at infinity equals the branch multiplicity `m_i(e-d)`, which is strictly smaller than `deg Gamma_i=m_i e`. Bezout therefore leaves positive affine intersection multiplicity.

Thus every affine line meets `Gamma_i`, hence `S_F`. QED.

So the earlier one-missing-line criterion remains a correct conditional consumer, but its hypothesis is incompatible with the actual one-point-at-infinity geometry of a nonempty Keller nonproperness curve.

## 3. Exact concentration of the radial infinity correction

Fix a generic target point `a=(a_1,a_2)` outside `S_F` and consider radial projection from `a`. On `Gamma_i` it is

    rho_i(t)=[p_i(t)-a_1 : q_i(t)-a_2].

Its degree is `m_i e`. All components have the same limiting direction

    c_infinity=[0:1].

In the local coordinate `(P-a_1)/(Q-a_2)` at that direction,

    rho_i(u)-c_infinity = const*u^(m_i(e-d)) + higher,

so the local degree at infinity is exactly

    e_{i,infinity}=m_i(e-d).                                      (1)

Hence the infinity term in R12-09 note 01, formula (13), is concentrated in one radial direction and has total

    I_infinity = sum_i w_i e_{i,infinity}
               = (e-d) A.                                        (2)

For generic `a_1`, the special line in this direction is `P=a_1`; it avoids all finite projection critical values and singular points of `S_F`. Therefore there are no extra finite contact or singular terms in that direction, and

    delta_{c_infinity}=(e-d)A.                                    (3)

This is the exact correction, not merely a lower bound.

## 4. Generic P- and Q-fibre Euler characteristics

Take generic values `u,v`. A generic line `P=u` meets `Gamma_i` transversely in `m_i d` affine points, while `Q=v` meets it in `m_i e` affine points. Constructible Euler integration for the degree-`mu` etale covering off `S_F` gives

    chi(P^{-1}(u)) = mu - d A,                                    (4)
    chi(Q^{-1}(v)) = mu - e A.                                    (5)

Thus

    chi(P_gen)-chi(Q_gen)=(e-d)A=delta_{c_infinity}.               (6)

The generic ordinary radial member has Euler characteristic `mu-eA`, so in the notation of note 01

    Sigma_rad=eA,
    C_rad=2eA-mu+1.                                                (7)

Removing the unique infinity-direction correction leaves

    C_rad-delta_{c_infinity}=(e+d)A-mu+1.                          (8)

Equations (3)-(8) are all compatible with `mu>1`; there is no hidden sign contradiction.

## 5. Consequences for a hypothetical counterexample

R12-09 note 01, Theorem 7.2, says that for a Keller nonautomorphism every nonzero linear combination has strictly negative generic-fibre Euler characteristic. Applying it to `P` gives

    d A >= mu+1.                                                   (9)

Consequently

    e A >= (e/d)(mu+1),
    chi(Q_gen)=mu-eA <= mu-(e/d)(mu+1) < 0.                        (10)

This is a genuine quantitative sharpening when `e/d` is large, but it is only a lower bound on the nonproperness weight. No available upper bound contradicts it.

The Suzuki total atypical corrections of the two coordinate polynomials are correspondingly

    Lambda_P=dA-mu+1,
    Lambda_Q=eA-mu+1.                                              (11)

Their difference is exactly the concentrated radial infinity term:

    Lambda_Q-Lambda_P=(e-d)A.                                     (12)

So the degree-ratio theorem converts the radial correction into a coordinate-fibration identity. It does not eliminate the correction.

## 6. Route decision

This closes one branch of the R12-09 search decisively:

- do **not** continue trying to prove the Fable avoiding-line hypothesis;
- do **not** treat the common point at infinity as if it made some affine line disjoint from `S_F`;
- the correct geometry is the opposite: the common tangent is `L_infinity`, and every affine line meets `S_F`.

The next live route must use data stronger than incidence of target lines with `S_F`: global monodromy/canonical marks, a classification of the full pencil of Jacobian-mate submersions, or a degree descent using the concentrated correction (3).

## References used as quoted inputs

- Nguyen Van Chau, *Note on the Jacobian condition and the non-proper value set*, Ann. Polon. Math. 84 (2004), 203-210.
- The R12-09 exact Euler correction formulas in `01-exact-euler-corrections.md`.

## Checker

`check_common_infinity.py` verifies the integer identities (3)-(12) over a broad coprime parameter grid and checks the projective order inequalities `m(e-d)<me`. It is a regression checker for the deductions, not a proof of Chau's theorem or of JC2.
