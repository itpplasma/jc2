# Non-Morse resonance and the remaining heavy boundary

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
Starting main: `f04d0a28aa1242279aa6f63f9b41ae20c5672eb5`.
Resynchronized before writing: `4616b2bd0ed5840670e9a8a2b3bb51aa6cc52166`.
Concurrent reviews165, the literal Y1 etale quotient and all other work
are preserved. No JC2 proof, counterexample, review or gate PASS is claimed.
Precommit synchronization to `df37ca05664dda55f967720dfb1c9b4db9bf2c9f`
brought the concurrent low-cost-quadratic and first-gap-cubic notes.
The former independently proves the same local resonance below, with
additional tangency coverage. It is credited, not claimed as a new result
relative to that commit. The distinct outputs here are the all-index
heavy-budget refinement in Section 4 and the opposite-end period accounting.
Final integration base: `f13f6e0611a49acfae553112c17c1e2abc654349`.
The concurrent nonmonic valuation algebra and heavy-prime Euler refinement
are preserved; this note does not claim their results as new.

## 1. Inputs and hostile applicability audit

Use ONE actual record X=A2 subset Y --pi--> A2, with degree N, disjoint
missing components E_j, generic transverse indices e_j, curve degrees f_j,
local finite degrees d_q and normalization-map indices k_q. Where used,
the source budget is precisely

    epsilon_q=d_q-e_j*k_q>=0,
    N-1=sum_j e_j*f_j+sum_q epsilon_q.                     (1)

The finite-flat, disjoint-boundary and actual-source hypotheses of the
reviewed interfaces remain attached to (1). The local theorem in Section 3
does not assume any global boundary classification.

The all-branch note07 passes the following applicability checks in this
discovery pass. For F_ij=P^i Q^j and H_ij=integral_0^y F_ij(x,s) ds,
the polynomial form P^(i+1)Q^j dQ/[kappa(i+1)]+H_ij dx is closed. On the
normalized ACTUAL curve P=0 its first term is identically zero, even when
Q has a pole at infinity. This is an identity of meromorphic functions,
not a limiting product of a zero and an infinite value.

For every nonzero face root, the polynomial xi^d P(xi^-a,xi^b W) has a
nonzero Weierstrass factor at that root; Puiseux factorization supplies a
branch even at repeated roots. Smaller signed weights cannot affect the
residue coefficient. The critical-value argument uses all roots, and the
integer ell follows from coprimality. Mixed powers must have NONNEGATIVE
indices; no Bezout extension of that step is valid.

For the blind family, integrating [u(u-a0)]^K gives the stated beta
factor and H_K(a0)=H_K(0)=0. The factorization b(b-a0)=t f^2(t-4/3)/9
gives polynomial Q_K and coherence; b'=f gives all mixed moments at
the selected end. No bad equation was found. This is an author input
audit, not its independent review or a rerun of its 60-check receipt.

The smooth-boundary note's Morse calculation requires an actual Morse
target coordinate. Its k_q=1 in the global argument uses f=1. Neither
condition follows merely from smoothness of Y or rank zero. The missing
quadratic condition is the subject below.

## 2. Three mechanisms tested

### A. Signed-face arithmetic versus the missing-sheet budget

Let c=b-a, with signed degrees d_P,d_Q. A polynomial target monomial has
degree i*d_P+j*d_Q until a leading cancellation, i,j>=0. The period
mechanism applies when this degree is c and its leading part has the
required common-face factor. This supplies no missing-sheet cost when
c is a semigroup gap.

For example, with weights (1,-2), H=x(x^2y-1), the actual polynomials

    P=H^2+x, Q=H^3+y

have degrees (2,3) and gap c=1. Their Jacobian is
1+2H H_x+3H^2 H_y, which is nonconstant. Thus the gap itself is compatible
with polynomial-source membership and cannot be removed arithmetically.

A second attempted coupling assigns every nonzero face root a positive
term of (1). Its first failure is precise: a branch of P=0 can have Q
polar, so it lies over target infinity and is not an affine missing-sheet
term. Section 2C gives an exact same-source example. Verdict: no closure;
one must derive both an actual target multiplier after cancellations and
the finite/infinite target status of its branches.

### B. A transverse degenerate quadratic and the full Jacobian equation

At a smooth rank-zero point q on E, suppose the quadratic target pencil
has rank one, and its nonzero square is NONZERO on T_qE. This remains a
non-Morse case. The local Hamiltonian equation forces a divisibility
resonance and an exact local degree. Section 3 proves the restriction;
Section 4 couples it to the same-source budget. Verdict: survives.

### C. All branch periods, including the other end at target infinity

Use note07's same polynomial P=x f(t), t=x^2y,
b=t(t-1)^2, f=b', and its Q_K. On the component t=c, normalization has
coordinate x in C*, and the polynomial y-primitive of P is

    H_P=x^5y^3-2x^3y^2+xy=b(t)/x,
    H_P dx=b(c) dx/x.                                    (2)

For c=1/3 the two residues are +4/27 at x=0 and -4/27 at x=infinity.
The latter is a finite-target missing end; at the former Q_K=y h_K(c)
has a pole because h_K(1/3)=-3/4. For c=1 both residues vanish. On the
component x=0 the restricted form is zero. Thus the full residue sum of
this ACTUAL fibre is zero, while its branchwise obstruction is nonzero.

More generally the sum over all ends of each normalized fibre component
is automatically zero for any polynomial form, by the residue theorem.
An aggregate sum therefore loses the obstruction; a selected endpoint
also loses it in this control. A source-labelled branch period remains
useful, but transferring its value to a nonbounding class after filling
is an additional implication. Verdict: the unsigned aggregate and
one-endpoint variants are falsified, with target-infinity compensation
explicit. No actual based meridians or filling quotient are fabricated.

## 3. Local resonance, also obtained by the concurrent quadratic note

Let pi:(Y,q)->(C2,0) be a finite holomorphic map of smooth surface germs,
rank(d pi_q)=0, with critical divisor (e-1)E for a smooth curve E. Assume
some linear target coordinate U has rank-one quadratic part whose
restriction to T_qE is nonzero. No Morse coordinate is assumed.

**Theorem.** There are integers h>=3 and r>=2 such that

    e=h*r, d_q=h*(2r-1), k_q=1,
    image-branch Puiseux pair (2,2r-1),
    delta_q=r-1, epsilon_q=h*(r-1).                       (3)

Here k_q concerns the chosen image normalization, not an assumed global
degree. All analytic higher terms and a nonconstant Jacobian unit are
allowed.

**Adapted coordinates.** Set E=(a=0). Because U restricted to E has a
nondegenerate quadratic term in its parameter b, completing the square
analytically with parameter a gives U=b^2+A(a). Rank one of U_2 implies
ord A>=3. A cannot vanish identically: then J(U,V) is divisible by b,
contrary to its only critical curve being a=0. Taking a unit root in a,
which preserves E, gives

    U=a^h+b^2, h>=3,
    D V=a^k C(a,b), D=h a^(h-1) partial_b-2b partial_a,
    k=e-1, C(0,0)!=0.                                   (4)

These are analytic coordinates on Y, not polynomial changes on X.

**Resonance.** Give a,b weights 2,h. D raises weight by h-2, and the
lowest right-side weight in (4) is 2k. Every lower-weight piece of V
lies in ker D=C[U] and can be removed by a finite target shear. One
elementary proof of this kernel statement is to restrict a positive
homogeneous first integral to every parametrized component of U=0:
it must be constant there, hence zero by homogeneity. Thus U divides it;
division and induction leave a power of U.

The required piece has weight 2k-h+2. Its odd-in-b part is

    sum_j A_j a^(k-h+1-hj) b^(2j+1).                     (5)

Only nonnegative a exponents are allowed. The first coefficient is
A_0=C(0,0)/h. Consecutive cancellations require

    h(2j+1) A_j=2(k-h+1-h(j-1)) A_(j-1).                 (6)

If the final a exponent is positive, its derivative leaves an uncancelled
nonzero term. Thus that exponent must be zero: k+1=h*r. The even-in-b
part contributes only a kernel term. Rank zero excludes r=1, whose
forced term is C(0,0)b/h. This proves e=h*r, r>=2.

After factoring C(0,0)/h, the coefficients c_j in (5) satisfy

    c_0=1, c_j=2(r-j)c_(j-1)/(2j+1), 0<=j<=r-1.         (7)

In particular c_(r-1)!=0. On E the two target orders are 2 and 2r-1,
which are coprime. Hence k_q=1 and the single Puiseux pair is as in (3),
with delta=r-1.

**Exact length.** Modulo U, the leading part of V is

    [C(0,0)/h] b^(2r-1) sum_j (-1)^(r-1-j)c_j
     = [(-1)^(r-1) C(0,0)/(h(2r-1))] b^(2r-1).          (8)

The nonzero last coefficient follows from (6), or by differentiating V
on U=0 using dV/da=-a^k C/(2b). If h is odd, its one branch has a=t^2,
b=i t^h; if h is even, its two branches have b=+/-i a^(h/2).
Their orders sum to h(2r-1). Higher weighted terms are strictly later
on these parametrizations, so d_q=I(U,V)=h(2r-1). Formula (3) follows.

## 4. Actual-source consequence and a sharp finite-germ control

Suppose this point belongs to the same actual source as (1). Its
contribution gives N>=2e-h+1. If E is heavy, e>N/2, the reviewed budgets
force f=1 and an injective normalization map onto its target image D.
The finite target cycle then requires another missing component: E alone
would leave only the injectively parametrized D, with no identification
cycle. Therefore

    N>=2e-h+2.                                          (9)

Moreover a heavy E contains AT MOST ONE point of the type in Theorem 3:
each contributes epsilon=e-h>=e/2, so two points would give N>=2e+1.
A prime transverse index e cannot support this singularity type at all.
The resonance and composite-index restriction coincide with the concurrent
low-cost-quadratic theorem. Its opposite-tangency result is stronger than
the coverage attempted here; neither note is an independent review of the
other.

**All-index refinement.** If this particular point has h=3, heaviness and
(9) give N=2e-1=6r-1. Its own cost is e+epsilon=2e-3, leaving exactly
one in (1). The finite cycle requires that unit to pay for another missing
component. Hence exactly one other component has e'=f'=1, and every
other exceptional excess is zero. This holds for every r>=2; the
concurrent note's index-six distribution is the r=2 instance. For h>3,
the remaining total cost outside this point and its own generic weight
is at most h-2. These conclusions do not prove that every remaining
singular point has the transverse quadratic required in Section 3.

The local costs cannot be increased to the Morse bound without an extra
hypothesis. For ANY h>=3,r>=2 set

    U=a^h+b^2,
    V=(1/h) sum_(j=0)^(r-1) c_j a^(h(r-1-j)) b^(2j+1),

with (7). Direct differentiation gives J(U,V)=a^(hr-1). This is a finite
POLYNOMIAL map of degree h(2r-1): substituting a^h=U-b^2 gives a monic,
up to a nonzero constant, equation of degree 2r-1 in b; then a has
degree h. Its only critical curve is a=0, with the injective cusp image
and rank-zero non-Morse germ in (3). For r=2,

    V=a^h b/h+2b^3/(3h), e=2h, d_q=3h<2e-2.             (10)

This is an exact falsifier of an unrestricted extension of the Morse
local lower bound.

Deleting a=0 gives a localized etale source. Set x=a^-1 and
y=c a^2-a^(e+1)b, c!=0. Then dx wedge dy=a^(e-1)da wedge db,
J_(x,y)(U,V)=1, and the boundary chart has m=1, phi=c z^2, g=1.
The ordinary two primitive identities are exact: their closed forms are
polynomial in a,b. However the source ring is C[x,x^-1,y], not C[x,y],
and U includes x^-h. Its Euler characteristic is zero, so its actual
identity is N=sum e_j f_j+sum epsilon_q, not (1). Its single cusp image
also has no finite identification cycle. It is not a JC2 counterexample.

## 5. Controls, exceptions, and the first unsupported bridge

| Control | Exact boundary of mechanisms A--C |
| --- | --- |
| Note07 blind all-K family | Selected moments vanish; companion and opposite-end residues are (2). Whole-source J=1 fails. |
| x^3y-x, y^4P-y; nonmonic g=n=1 control06 | Their global Jacobians are nonconstant. Source-curve/conormal agreement cannot invoke (4). |
| Localized node and B_* controls | Local J=1 is compatible; the source polynomial ring, Euler value and actual filling premises differ. |
| Coherent x^r y^s-y shadows | Every finite normal order is possible; it supplies neither the exact equation (4) nor a semigroup-gap closure. |
| Monic survivors; F_m/G_N | No monic adapter is assumed. F_m is non-Keller; G_N also contracts curves. |
| Cyclic/separate-cyclic nodes; cusps/unibranch | The theorem needs a smooth Y, rank zero and a transverse degenerate quadratic. A quotient, a Morse point or a tangential quadratic is outside that scope. |
| Boundary-unit surfaces | Units/classes do not supply the original A2 source or (1). |
| Triangular automorphisms | No missing E; N=1 satisfies the empty budget. |
| New finite germ (10) | Satisfies every local premise and attains (3); deleting E changes the source Euler value and loses the finite cycle. |

FIRST UNSUPPORTED IMPLICATION: every remaining actual heavy g=1 component
either has two transverse-quadratic singular preimages, or has additional
same-source boundary costs large enough to force N>=2e.

No proof is supplied. One such cusp can still fit (9); points with both
target orders >=3 remain. Tangential quadratic pencils are outside our
local derivation; the concurrent low-cost note supplies their separate bound.
Semigroup gaps, cancellations of higher target multipliers, repeated face
roots, branch switching, target infinity and filling relations also remain.
No formal local label is treated as an actual retained meridian.

Finite Luna tasks: check the adapted-square step and recurrence (6), the
kernel removal and the coefficient (8); differentiate the finite family;
verify the local branch lengths for odd/even h; replay (2) at BOTH ends;
audit (9) against one frozen actual record. No degree-box enlargement or
literature search is requested. No CAS/review receipt is claimed here.

NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE
