# General N: exact dual-derivation obstruction on the actual key carrier

2 October 2026. B0 global descent support delta; no independent self-review.
No source exclusion, N decrease, properness or terminal JC2 claim.
Fresh independent Sol review required for decisive promotion.

## Quantified source and exact gain

ONE actual polynomial Keller source S=C[x,y], R=C[P,Q], K=Frac R,
L=Frac S, J(P,Q)=kappa!=0, with ALL coprime 1<r<s, g>=3,
d=rg,e=sg, coprime p>q>=2, M=x^p*y^q, D=p+q. Retain every actual
polynomial coefficient and the reviewed common-source all-Phi equations

    P=rho^d, rho=M*(1+XY*f1)^(1/d),
    Q=Phi(rho)-delta, Phi(T)=sum_(j=1-d)^e c_j*T^j,
    delta=C*xy*M^-d*(1+XY*h1), C=-kappa/[d*(p-q)],
    H=F(rho)+bxy+c_*+tau, tau in (X,Y)*C[[X,Y]],
    F(T)=sum_(j<e) d*(j-e)*c_j*T^(d+j)/(d+j).

After the reviewed bounded canonical target normalization, take arbitrary
N=deg F with 1<N<=d+e-1, d not dividing N, N!=e. No primitive-H premise
is added. The root rho is not inserted into the original field L.

NEW EXACT MECHANISM BLOCK: the two actual Keller derivations commute on the
cyclic key field, but only one preserves its regular polynomial carrier.
The other has unavoidable poles at the sourced P=0 ramification divisor.
Nondivisible F characters survive dual commutation and acquire unbounded
pole order under repeated differentiation. This blocks a regular differential
key-carrier reduction, not the original Keller source or other general-N
mechanisms. Arbitrary N>1 remains OPEN; q=1 and g complements are outside
the stated entrance and must be supplied separately for global coverage.

## 1. Actual dual derivations and sourced ramified carrier

Define, on the ORIGINAL ring S,

    D_P=(Q_y*partial_x-Q_x*partial_y)/kappa,
    D_Q=(P_x*partial_y-P_y*partial_x)/kappa.

They preserve S, satisfy D_P(P)=D_Q(Q)=1, D_P(Q)=D_Q(P)=0, and commute.
Indeed their commutator kills P,Q, which are a transcendence basis; a
characteristic-zero derivation killing K kills its finite separable extension L.

P has a nonempty reduced smooth zero fiber because dP never vanishes:
J(P,Q) is nonzero. At any prime component f of P, its valuation on P is1.
Thus T^d-P is Eisenstein at f, irreducible over L, and produces the ACTUAL
smooth finite source surface

    S'=S[T]/(T^d-P), L'=L(T), [L':L]=d.

Smoothness follows from the hypersurface gradient and nonvanishing dP.
At each component above f the ramification index is d and T is a local
uniformizer. The quotient S'/(T)=S/(P) is reduced. This names the divisor
used below; no anonymous boundary place is introduced.

Both derivations extend uniquely to L' and commute, but differentiation of
the defining relation gives EXACTLY

    D_Q(T)=0,
    D_P(T)=1/(d*T^(d-1)).                              (1)

Therefore D_Q preserves S', whereas D_P does not: its value on T has pole
order d-1 at EVERY component T=0. This failure occurs on the finite source
cover, rather than at a selected formal infinity branch.

## 2. The nonprimitive tail is compatible with full dual commutation

Let w0=H-bxy-c_* in S and define actual integral tail

    tau_alg=w0-F(T) in S'.

The reviewed root carrier embeds this element as the given formal tau; it
is not asserted to vanish from its negative-quadrant expansion. Write
F(T)=sum_k f_k*T^k. Its canonical top exponent N is not divisible by d,
so at least one nonzero exponent k is not divisible by d. For every m>=0,

    D_Q(tau_alg)=D_Q(w0) in S,
    D_P^m(tau_alg)=D_P^m(w0)
       -sum_k f_k*product_(ell=0)^(m-1)(k/d-ell)*T^(k-md). (2)

This follows by exact differentiation using (1), not by a series approximation.
For nondivisible k the displayed scalar never vanishes. Divisible characters
are polynomials in P and eventually disappear; nondivisible characters
persist. Distinct k give distinct powers and cannot cancel. For arbitrarily
large m, the smallest surviving k supplies a genuine negative T exponent
of unbounded magnitude. D_P^m(w0) lies in S and is regular at T=0, so it
cannot cancel that pole on any ramification component.

Nevertheless [D_P,D_Q](tau_alg)=0 identically: D_Q annihilates EVERY
function of T, and the remaining equality is the original commutation on
w0 in S. The complete dual compatibility therefore gives no equation
forcing these F characters to vanish. It is a stronger test than reasoning
from one Euler field, but supplies no regularity contradiction by itself.

Even the smaller normal tail carrier cannot repair this. If
h=gcd(d,{k:f_k!=0}), then h<d by the canonical nondivisible exponent.
For Z=T^h its defining equation is Z^(d/h)=P and

    D_P(Z)=(h/d)*Z^(1-d/h), D_Q(Z)=0.

Thus every nontrivial cyclic tail carrier has the same forced pole. Its
ramification degree d/h is not mu, and extracting it gives no field descent.

## 3. Exact first unsupported bridge and residual producer

The first unsupported implication is

    original S stable under BOTH D_P,D_Q
       => integral cyclic key/tail carrier stable under BOTH.

Equation (1) refutes it at a genuine source divisor. The regularity premise
needed by a finite differential-module recurrence, invariant lattice, or
support-termination argument does not transfer across this ramified cover.
No pole removal by branch averaging can preserve the individual algebraic
character: averaging projects to invariant polynomial-in-P characters and
loses the nontrivial tail. Resultant/norm coefficients may be polynomial in
S while the selected key character still has the poles in (2).

Localizing P gives S'[1/P] stable under both derivations, since T is then a
unit. It deletes all P=0 components and cannot be used as the complete
original polynomial source or as its terminal decoder. A repaired proof
must produce, from FULL P,Q, an original-ring source reduction or a genuinely
unramified carrier plus polynomial descent data. Neither commutation nor
constant slices provides that producer. No initial-field equality from N=1
is transported here, and no finite-delay bound is offered as global evidence.

## Controls and read scope

The six exact controls in the frozen scratch script compare direct symbolic
D_P differentiation at d=6 against (2) for F=T^5+T^7, test termination of
invariant F=T^6+T^12, and verify (1). They test the character mechanism,
not realization by an actual polynomial Keller pair; the proof is uniform.

The reviewed single-field control E=x(r+5xy^4)partial_x+
 y(s-2xy^4)partial_y has one positive zero, constant divergence and genuine
index3 finite-parameter flow escape. It defeats completeness/unramified-flow
repairs from those intrinsic hypotheses alone. It is not used as a general-N
polynomial Keller realization or claimed to contradict an N classification.
The present argument retains BOTH original polynomial outputs and their
actual dual derivations, and stops at their exact regular-carrier gap.

## Freeze

```json
{
  "observed_head": "1c31b4fefc97e258b4545d3ac71fca91ccdaab61",
  "captured_utc": "2026-10-02T16:24:11.534536+00:00",
  "patch_path": "/tmp/jc2-general-n-dual-1oeluxzp/tracked-worktree.patch",
  "patch_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "input_sha256": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/general-hamiltonian.md": "3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-corner-obstruction-20261002/root-source-carrier.md": "595956da261161ea42474646a6a35ffadc63b3fc765e9b2abbd5e44f2f5fb950",
    "research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control.md": "ffc2d0adb390e5913416e6ac105f44138497c1c7095fb7f2a34f92eb1ab32efc",
    "/tmp/jc2-general-n-dual-1oeluxzp/controls.py": "bbc5472e8ce68cb0388a42d2d26d6bdc6f3680f675f44ac78302a66e9f3a3376",
    "/tmp/jc2-general-n-dual-1oeluxzp/controls.out": "d542e16d6a7b78c8cab7daaa9b86bc00608e58afceed6692d9da5b6b7a49c8ac"
  },
  "untracked_read_inputs": [
    "research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control.md"
  ],
  "external_uncommitted_inputs": [
    "/tmp/jc2-general-n-dual-1oeluxzp/controls.py",
    "/tmp/jc2-general-n-dual-1oeluxzp/controls.out"
  ]
}
```
