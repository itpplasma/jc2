# Independent Luna audit: W16 source admission

Reviewer: Luna, independent proof audit
Date: 2026-09-22
Frozen author packet: research/frontier-prompts-20260922/W16-SOURCE-ADMISSION
Review base: 8f0c8a6e4f276f2564ff36f2fa6d4bebd9fa7621
Specified patch SHA256: 8017c2b645c426d644c785e6750cd761ad43016b31596bf1a05f9a0f5dbb4bfc

## Frozen proof inputs

The worktree packet files have the requested Git blob identities:

| file | blob |
|---|---|
| 01-frontier.md | 822382fb4bbfbcbcfd1bd026d53ab172083f239f |
| 02-proof.md | 95816a633ef8438ff52539462a2a0e8a1920bacd |
| check_controls.py | b3acdb95651d96087be8f8ed5ee5ef03a4b40eff |

The review does not modify these files or any authoritative status file. Existing
unrelated worktree changes were preserved.

## Verdict

**PASS-WITH-SCOPE for the source-admission theorem, conditional on the stated
BGV hypotheses and the explicit partial-open hypotheses.**

The packet successfully constructs, on the same normalized partial open, the
cyclic normalized base change, the selected boundary component, the affine-line
bundle chart, the original source-coordinate substitution, global polynomial
pullbacks of P and Q, the normal-order relation n=q+e, the positive
Jacobian sign in the (c,u) order, and the literal ring inclusion consumed by
RL. The argument does not use the refuted claim that the cyclic base change
is globally etale or free.

The claimed removal of residue-degree one also passes at this scope: the
different calculation needs only a tame DVR extension with separable residue
field, automatic over C. Residue degree one is used only for the conclusion
that the boundary map is a normalization parametrization.

One local repair is required in the prose, but it does not invalidate the
theorem. Section 6 says that the complement of disjoint effective Cartier
curves in an affine variety is affine because this can be checked on
trivializing opens. That implication is false in general. Here affineness
is nevertheless supplied directly by BGV Theorem 11.2(3a) and its p. 53
construction of the relevant open, so the nontriviality argument should cite
BGV there and delete the generic complement assertion.

The theorem remains conditional on source hypotheses: V=X union M must be
connected affine normal, M must be a reduced A1 boundary, V must be smooth
along M, and the BGV sphere-like fibration must be applied to this same
open embedding. No class-wide W16 coverage or degree exclusion is promoted.

## Primary BGV reconstruction

I read the supplied Borisov--Gabber--Vasiu PDF, arXiv:2609.05746v1,
printed pp. 51--55, especially Lemma 11.1, Theorem 11.2 and its proof,
and Corollary 11.4. The quoted statements in the dossier match the primary
text at the needed scope.

For a connected affine normal surface V containing the open embedding
X=A2 over C and with irreducible boundary M, Theorem 11.2(1) gives an
A1-fibration sigma:V to P1 with X=sigma^(-1)(A1) and M the reduced
infinity fibre. On X the induced map is a line bundle over A1. Theorem
11.2(3c), in characteristic zero, permits the cyclic map P1_w to P1_x
given by x=w^q. The proof on p. 53 defines the affine opens by deleting
all but one irreducible component of the reduced fibre over infinity and
proves that each such open is an A1-line bundle over P1. This is exactly
the carrier needed for the packet's Z0; it is not an appeal to an abstract
isomorphic replacement.

The BGV terminology allows affine-line torsors without a zero section.
The packet does not incorrectly import a global zero section for the
general bundle. Over A1, the torsor is trivial because Pic(A1)=0 and
H1(A1,O)=0.

## Same-source coordinates and pole order

Trivializing the induced A1-bundle on X gives polynomial coordinates x,y
of the original ring S=C[x,y], not a replacement source. Equivalently,
the BGV proof extends one of the original source projections to P1 and
chooses the one which is infinity on M. Re-expressing the same P,Q in
these coordinates preserves the nonzero constant Keller Jacobian kappa.

If the scheme-theoretic infinity fibre is qM, then the rational source
coordinate x has pole order q along M. This is a direct reading of the
fibre divisor sigma^*(infinity)=qM, not an assumption that q=1.

## Cyclic normalized base change

Form W=V times_(P1_x) P1_w with x=w^q and let Z be its normalization.
The finite map P1_w to P1_x is finite flat, and its generic base change
has field

    L(w)=C(w,y),   w^q=x,

of degree q over L=C(x,y). Thus W is integral and Z is connected,
integral, normal and affine. The mu_q action w to zeta*w extends by
normalization.

Over the retained source X, normalization does nothing and the map is

    Spec C[w,y] -> Spec C[x,y],   (w,y) -> (w^q,y).

Its Jacobian q*w^(q-1), so for q>1 it is ramified along the retained
line w=0 and the action fixes that line. This agrees with the existing
source guard and is explicitly not treated as a global etale/free cover.

At a point of M, choose a local equation r and put t=1/x. Since
div(t)=qM,

    t=r^q*v

with v a unit. With u=1/w, the normalized local base change is

    O_V[z]/(z^q-v),  u=r*z.

The element z and its derivative q*z^(q-1) are units, so this is finite
etale near every point of M. Hence the inverse image of M is a finite
etale degree-q cover of M=A1_C. It splits into q copies of A1_C, each
mapping isomorphically to M. The mu_q action permutes these components
simply transitively, and the restriction has ramification index one.
This establishes the same-carrier boundary splitting without a global
etale assertion.

## The selected BGV bundle open and transition

Let M0 be one component above M and let Z0 be Z with all other infinity
components removed. BGV 11.2(3a),(3c), not a generic affineness claim,
gives that Z0 is an affine-line bundle over P1_w and that it is the
specific open obtained by deleting those other components. Since all
finite fibres lie in the retained C[w,y] chart and the infinity fibre is
the disjoint union of the Mi, the carrier identification in the packet
is valid.

On the A1_u chart around M0, the affine-line torsor is trivial, giving

    Z0 over A1_u = Spec C[c0,u].

On the overlap w*u=1, an automorphism of the polynomial line over
C[w,w^(-1)] is affine linear. Therefore

    c0=a*w^n*y+b(w),

with a nonzero constant, n an integer and b a Laurent polynomial. Dividing
by a and subtracting the nonpositive w-powers with a polynomial in u gives

    c=w^n*y+beta(w),  beta in w*C[w].

This is a global Laurent transition, not a formal expansion. Solving for y
gives the source expression

    x=u^(-q),  y=u^n*(c-beta(1/u)).

The chart plane is the actual A1_u trivialization of Z0; its u=0 fibre
maps isomorphically to M0 and then to M.

## Polynomiality and the normal-order calculation

P and Q are regular on the actual normalization Y and hence on V. Pullback
along the actual morphism from the entire chart plane therefore lies in
C[c,u]. On u nonzero it is the Laurent substitution, so equality on the
dense open gives the global polynomial chart pair A_ch,B_ch in C[c,u].

The valuative statement is also correct under normality:

    O(V) = {g in C[x,y] : v_M(g) >= 0}.

The inclusion from right to left follows because M is the only missing
codimension-one divisor and V is normal; the reverse inclusion follows by
restriction to the open X. Since the boundary base change is unramified
at M0, the u-order on the chart equals v_M. This proves the literal
same-partial-normalizer ring, not just formal regularity.

With dx wedge dy and variable order (c,u),

    dx wedge dy = q*u^(n-q-1) dc wedge du.

The sign is positive in Jac_(c,u), and negative only in Jac_(u,c). At the
generic point of the target divisor D, a tame DVR extension of index e
has different exponent e-1, so

    ord_M(pi^*(dU wedge dV))=e-1.

The residue extension is separable in characteristic zero; no residue
degree-one assumption is used. The Keller form identity on the same V is

    pi^*(dU wedge dV)=dP wedge dQ=kappa*dx wedge dy.

Comparing orders gives n-q-1=e-1, hence n=q+e. The chain rule then gives

    Jac_(c,u)(A_ch,B_ch)=q*kappa*u^(e-1).

The boundary restriction is pi restricted to M, so its degree is the residue
degree f; for f=1 it is the normalization parametrization. This is the
claimed source-admission result at arbitrary f.

## Separatedness and beta

Transporting the chart by w to zeta^i*w gives

    beta_i(w)=zeta^(i*n)*beta(zeta^(-i)*w).

If beta_i=beta, the two divisors define the same divisorial valuation on
C(w,y), hence the same center on the separated normal Z; this contradicts
their distinct simple-transitive permutation. Therefore the stabilizer of
the coefficient vector is trivial and

    gcd(q, {k-n : beta_k is nonzero})=1

for q>1. If beta_i differs from beta, the chart coordinate
w^n*y+beta(w) is regular of value zero at M0 and has negative value at
the ith component, so the valuations are explicitly distinguished. This
uses the source variable y and does not assume the beta is low degree.

If beta has no terms of degrees 1 through n-1, then beta=w^n h(w).
Replacing y by y+h(w) on the cover makes the transition linear. The
resulting Z0 is a genuine line-bundle total space and has a closed zero
section P1. Since BGV supplies that Z0 is affine, this is impossible.
Thus an interior beta coefficient is nonzero. This is a valid consequence
of the BGV affine carrier; it should not use the generic effective-Cartier
complement sentence noted above.

The packet correctly does not remove arbitrary beta terms by a source
change. A source translation y to y+p(x) changes beta only by terms in
w^n C[w^q]. No forbidden degree bound is used.

## Literal RL ring direction

The substitution gives an injective map

    iota:S=C[x,y] -> C[c,u,u^(-1)].

For a nonzero polynomial of y-degree a, the c^a coefficient after
substitution is u^(na) times a nonzero Laurent polynomial in u^(-q);
hence the map is injective. Since A_ch and B_ch are the images of P,Q,

    C[A_ch,B_ch] = iota(R) subset iota(S)
    subset C[c,u,u^(-1)].

If a reviewed consumer makes u integral over C[A_ch,B_ch], it is integral
over iota(S). Then u^q=1/x is integral over the normal ring iota(S) and
also lies in its fraction field. Normality would put 1/x in S, contradicting
that x is a polynomial coordinate. This is the correct map direction and
uses the original source ring, not a new Keller source or a chosen inverse
branch.

The positivity of chart c-degrees also follows: a nonconstant P in C[x]
would have a pole after x=u^(-q), contradicting polynomiality, while P
cannot be constant for a Keller pair. Thus deg_c(A_ch)=deg_y(P)>0, and
similarly for B_ch. The packet correctly makes no coprimality inference.

## Exact controls

The supplied control script ran successfully with Python 3 and SymPy:

    retained branch and boundary unit-root identities: PASS
    actual quadric carrier; regular target is not Keller: PASS
    normal-order control retains its interior critical factor: PASS
    high-degree beta and distinct boundary valuations: PASS
    polynomiality and coefficient-ring mutations: PASS
    birational boundary does not force coprime degrees: PASS

I also ran an independent exact SymPy control for the theta Jacobian,
the unit-root local equation, source substitution injectivity through its
top c coefficient, and the q=2,n=3 beta separation gcd; all passed.
These controls test the algebraic identities only and do not replace the
BGV proof or source coverage.

## Scope and nonclaims

The result is not a universal source theorem. It applies only to a selected
actual partial open satisfying the explicit affine, smooth, A1-boundary
hypotheses. It does not supply a selected admissible prime in multi-prime
or reducible cases, does not handle a singular selected partial open, and
does not prove that the positive chart degrees fall into a reviewed
coprime/descent consumer. It does not prove JC2 or any inverse identity.

No claim is made that every missing prime has residue degree one. The
residue-degree-one removal is only the local admission theorem for an M
already satisfying the A1/smooth assumptions. BGV’s global etale/free
cover is not used, and no cap or target-degree inference is made.

## Final record

VERDICT: PASS-WITH-SCOPE, with one local prose repair.

Passed implication:
actual smooth affine V=X union M with M=A1
  -> same-carrier cyclic normalized base change
  -> selected BGV affine-line chart
  -> polynomial source pullbacks and exact Jacobian
  -> literal RL ring inclusion.

First bad bridge in packet prose:
the generic claim that deleting an effective Cartier divisor from an affine
variety is affine because of local principal-open trivializations. Delete
that justification and cite BGV Theorem 11.2(3a), whose p. 53 proof
directly establishes affineness of Z0.

First remaining mathematical application gap:
selecting such a smooth A1 prime and feeding its positive chart degrees
into a reviewed exclusion theorem.
