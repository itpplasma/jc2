# The Newton-Puiseux branch at a repeated first-face root

17 September 2026. Status: AUTHOR-PROOF for the construction below, GIVEN the
named genericity hypothesis (H-gen); (H-gen) itself is NOT proved and is shown
to fail on a concrete toy instance in `check_dicritical.py`. Independent
review required. Terminal verdict for this note: OPEN, first unsupported step
named in section 5.

## 0. What is imported, unchanged

- The R17/12 setup: `P(x,y)=sum p_j(x)y^{d-j}`, `d=rv`, `p_0=x^{ru}`,
  `F_p(x,t)=t^d(P(x,1/t)-p)`, first compact lower edge `E` from `(ru,0)` with
  coprime weight `(A,B)`, `x=tau^A X`, `t=tau^B`, face polynomial `G(X)` (note
  12, sections 1 and 3). `lambda=n/B<=d-1` (note 12 eq. 4), an established
  face-level fact used unchanged below.
- The shared-face theorem (`research/r17/repeated-face-global-closer/
  03-signed-face-adapter-and-prior-art.md`): under J(P,Q)=kappa, P,Q sharing
  the note-11 monomial short edge, `G(X)=G_P(X)=C(X)^r` where `C(X)=H_E(X,1)`
  is an honest polynomial of degree `u`, `H_E` the common bivariate factor of
  the two leading forms.

## 1. Every nonzero root of G is forced repeated when r>=2

Since `G(X)=C(X)^r`, a nonzero root `alpha` of `C` of multiplicity `mu>=1`
gives a root of `G` of multiplicity

    k = r*mu.                                              (1)

Because `r>=2` by hypothesis, `k>=r>=2` for EVERY nonzero root: **note 12's
"simple nonzero root" case is vacuous once r>=2.** The shared-face theorem
already forces (17) of note 12 to hold with no work; the entire surviving
frontier is exactly `k>=2` roots, matching the task's framing. This is a
consequence of the shared-face theorem alone, not a new argument, and is
checked independently in `check_dicritical.py` (`mult_law_*`,
`r_divides_k_*`): fixed `r,mu`, sympy differentiates `C(X)^r` at the chosen
root to confirm order `r*mu`, by an oracle that never sees formula (1).

## 2. The local equation and the swap trick

Write `Phi(X,tau) := tau^{-n}F_p(tau^A X,tau^B)`. By construction (note 12
section 1),

    Phi(X,tau) = G(X) + tau*G1(X,tau)                       (2)

for a polynomial `G1` (finitely many terms of P, off the face E, each
contributing at strictly positive tau-order after dividing by tau; the note-12
parameter term `-p*t^d` is one of them, entering at its own order `Bd-n>=1`).
`G1` is jointly polynomial in `(X,tau)` and, where the parameter term
contributes at order exactly 1, affine in `p`.

At a repeated root `alpha` (`k>=2`), `G'(alpha)=0`, so the direct
implicit-function argument of note 12 (solve for `X` as a function of `tau`)
fails: this is exactly the stated gap. Swap the roles of the two variables
instead. If

    (H-gen)      G1(alpha,0;p) != 0,

the implicit function theorem applied to `Phi` in the OTHER direction gives a
single analytic function `tau(X)` near `X=alpha`, `tau(alpha)=0`, with

    tau(X) = -G1(alpha,0;p)^{-1} G(X) + O((X-alpha)^{k+1})
           ~ c*(X-alpha)^k,   c != 0,                        (3)

since `G(X)` itself has an exact order-`k` zero at `alpha` (section 1). A
degree-`k` map with `c != 0` inverts, by the classical Newton-Puiseux/Lagrange
inversion for a totally ramified point, to a SINGLE Puiseux series

    X(sigma) = alpha + c_1*sigma + O(sigma^2),   c_1 != 0,   tau = sigma^k. (4)

This is "no longer single-valued" exactly as the task specifies: `X` is a
genuine `k`-valued algebraic function of `tau`, resolved into one single-valued
function of the uniformizer `sigma`. Existence of SOME solution is
unconditional (Puiseux's theorem, applied to the nonzero polynomial `Phi` at
`(alpha,0)`, guarantees branches of total ramification `k`); what (H-gen)
buys is that they form ONE branch rather than several.

## 3. The branch in the original coordinates

Along (4),

    x(sigma) = tau^A*X(sigma) = alpha*sigma^{Ak} + O(sigma^{Ak+1}) -> 0,
    y(sigma) = tau^{-B} = sigma^{-Bk}                          (exactly)  -> infinity,
    P(x(sigma),y(sigma)) = p                                    (exactly, all sigma),

the last equality because `Phi(X(sigma),sigma^k)=0` for all `sigma` is
literally the statement that `X(sigma)` solves `F_p=0`, i.e. `P=p` identically
along the branch, not merely in the limit `sigma->0`. This upgrades
note 12's eq. (8) to the repeated-root case verbatim, with `k`-fold
ramification replacing the trivial `k=1` case.

## 4. Controls (see `check_dicritical.py`)

- **mu=1 (mildest repeated case, k=r).** Formula (1) gives `k=r`, and the
  companion computation of `01-degrees-and-comparison.md` reduces smoothly:
  when the boundary values `r=1,mu=1` (i.e. `k=1`) are substituted into the
  general order formula it reproduces note 12's own `H(X0)!=0` (order-zero)
  conclusion exactly (`H_order_boundary_r1_mu1_matches_note12_simple_root`).
  `r=1,mu=1` itself never arises here (`r>=2` is a standing hypothesis) but
  the boundary agreement is evidence the general formula specializes
  correctly rather than being an ad hoc construction for `k>=2` only.
- **Identity map P=x,Q=y.** `r=s=1`, so the `r,s>1` hypothesis gate that
  triggers this whole construction is not met; the construction is vacuously
  inapplicable, consistent with the known `A_f=empty` (`identity_map_*`
  checks).
- **r=1 wrongness check.** At `r=1`, `G=C` directly, and `C` CAN have a
  genuine simple nonzero root (`mu=1` gives `k=1`); nothing here forces
  repetition when `r=1` (`r1_control_*`). The forcing in section 1 is
  specifically an `r>=2` fact, as required.

## 5. First unsupported step

(H-gen) — that the coefficient of `tau^1` in `Phi` at `X=alpha` is nonzero
for generic `p` — is NOT derivable from any imported fact or established repo
result; it is a genuine unknown about the hypothetical counterexample's
coefficients beyond the first face. `check_dicritical.py` exhibits a concrete
toy face (`r=2`, `mu=1`, `alpha=3`, built from an actual bivariate polynomial
`P=x^2y^4-6xy^3+(9+x^3)y^2`) where (H-gen) FAILS identically: the tau^1
coefficient of `Phi` vanishes, and the `k=2` cluster splits into two
ramification-1 branches `X=3 +- sqrt(p)*tau+...` instead of one
ramification-2 branch. So (H-gen) is a real, non-vacuous hypothesis, not a
formality. Whether the exclusion argument of `01-degrees-and-comparison.md`
survives per-sub-branch when (H-gen) fails is NOT analyzed here.

STATUS: AUTHOR-PROOF (conditional on H-gen). Terminal verdict: OPEN.
