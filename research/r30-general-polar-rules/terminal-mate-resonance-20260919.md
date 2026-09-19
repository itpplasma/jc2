# Terminal mate regularity and an all-degree resonance obstruction

19 September 2026. AUTHOR-PROOF; independent Luna review pending.
Base inspected: e9f4a4190114162f606e54679630764f43ae5538.
This is a source-linked necessary condition, not unrestricted JC2. No existing
review or graph status is promoted. Checker: check_terminal_mate_resonance.py.

## 1. Regularity of a polynomial mate in a finite terminal chart

Let B in C[[t,v]], with B_v(0,v) not identically zero, and let
q in C[[t,v]][1/t]. Suppose

    B_t q_v - B_v q_t in C[[t,v]].

Then q belongs to C[[t,v]]. Indeed if q=t^-d(q0(v)+O(t)), d>0,
q0!=0, the coefficient of t^(-d-1) in the bracket is

    d B_v(0,v) q0(v) != 0.

The other differentiated term has order at least -d. This contradiction
removes all negative t-powers. It does not say q is a polynomial in the
original source or that an arbitrary rational mate belongs to this ring.
It applies to a polynomial source mate after a chart whose only possible
poles are finite powers of t has actually been constructed.

## 2. Formal local resonance theorem

Give t weight r and v weight b. Let r>=2, b>=1, lambda!=0 and

    B = v^r + lambda t^b + terms of weight strictly greater than rb.

Assume q in C[[t,v]][1/t] and

    J_(t,v)(B,q) = t^h u(t,v),     h>=0, u(0,0)!=0.          (R)

Then

    b divides h+1.                                          (T)

This conclusion is uniform in all higher terms and the degree of a
polynomial mate. It is necessary, NOT sufficient for a deformed source.
For b=1 it is intentionally vacuous.

### 2.1 Removing low-weight first integrals is legitimate

The regularity lemma puts q in C[[t,v]]. Write B0=v^r+lambda t^b.
The kernel of the homogeneous derivation J(B0,-) on polynomials is C[B0].
For completeness, let q_d be weighted homogeneous of positive degree d with
J(B0,q_d)=0. Weighted Euler identities give

    rb B0 d(q_d) = d q_d d(B0)

as differential one-forms. Therefore the rational function q_d^(rb)/B0^d
has both partial derivatives zero and is constant. B0 is squarefree: any
common factor with both derivatives would divide t and v, which is
impossible. Unique factorization implies rb divides d and q_d=c B0^(d/(rb)).
The degree-zero kernel consists of constants.

Put W=r(h-b+1)+b. If a lowest weighted part of q has degree d<W, the
lowest bracket equation forces it into the preceding kernel. Subtract
c B^(d/(rb)), not merely c B0^(d/(rb)). This preserves (R) exactly and
strictly raises the lowest weight. Only finitely many such subtractions are
needed below W. The degree-W part must consequently satisfy

    J(B0,q_W)=u(0,0) t^h.                                  (H)

If no monomial of weight W exists, (H) is already impossible. This argument
retains the nonlinear higher terms of B rather than discarding their effect
on low-weight invariant parts of q.

### 2.2 Exact homogeneous recurrence

Project q_W onto the character v -> zeta v with zeta^r=1 corresponding to
v-exponents congruent to 1 modulo r. The bracket sends this character to the
invariant character containing t^h; other characters cannot supply its RHS.
Set n=h-b+1. The relevant monomials are exactly

    t^(n-bj) v^(rj+1),     0<=j<=floor(n/b),

and none exists when n<0. Writing their coefficients c_j, (H) gives

    lambda b c_0 = u(0,0),
    lambda b(rj+1)c_j = r(n-b(j-1))c_(j-1),   j>=1.

At the last index m=floor(n/b), cancellation also requires

    r(n-bm)c_m=0.

All c_j before this last equation are nonzero. Thus n=bm, equivalently
b divides h+1. This proves (T). No coprimality of r and b was used.

Conversely, for the undeformed model B0 and h=b(m+1)-1, the same recurrence
constructs an exact polynomial q with J(B0,q)=t^h. The checker verifies these
positive controls, including nontrivial coordinate deformations. Hence (T)
cannot itself exclude the resonant sector.

## 3. Application to the reviewed canonical native family

Use the precise canonical family of
primitive-primary-mechanism-author-proof-20260919.md, now independently
reviewed in notes 82/84. For one cluster zeta^a=1 set

    x=t^b U(t,v),  y=t^-a,
    U=zeta (1+t^(ak)v)^(1/a),  H=v.

The exact local source Jacobian is

    J_(t,v)(x,y)=t^(ak+b-a-1) U^(1-a).

The complete canonical-kernel condition supplies

    B=P(x(t,v),y(t,v))
      =v^r+lambda zeta t^b+t^(b+1)R(t,v).

If an ORIGINAL polynomial Q satisfies J_(x,y)(P,Q)=kappa!=0, its pullback
is in C[[t,v]][1/t]. Since h=ak+b-a-1>=0, the regularity lemma makes it
regular, and (T) forces

    b divides a(k-1).                                      (C)

For gcd(a,b)=1 this becomes

    k == 1 (mod b).

Therefore EVERY member of the reviewed primitive canonical family with
b not dividing k-1 has no polynomial Keller mate, with NO mate-degree bound.
This statement is about that literal canonical family, not arbitrary RNS
passports or all translated prefixes. The same local test applies to another
source once its actual semiquasihomogeneous form and Jacobian exponent are
proved; none of these hypotheses may be read off from support alone.

Examples: the canonical families at (a,b,k,r)=(3,2,2,2) and (2,3,2,2) fail
(C), so the obstruction is not confined to one fixed degree. The large
(2,9,10,2) control and the q3 (2,1,2,2) family satisfy (C); they are NOT
excluded. The integer inequality u+v>=16 is not a substitute for a complete
RNS passport in either direction.

## 4. Relation to previous work and next missing implication

R24 packet 03 (03-terminal-self-interaction-and-resonance.md) already treats
homological row obstructions, first integrals and resonance in the finite
terminal P/Q system. The present result does not replace it or claim that
resonance is new. Its contribution here is a single explicit semiquasihomogeneous
criterion together with the no-pole lemma and its faithful application to the
complete canonical source kernel, independent of Q's degree. R28 packet 05
uses residues of the canonical time differential; the present proof instead
uses a weighted polynomial homological equation. A publication novelty audit
and exact comparison with all older terminal reductions remain necessary.

The red gaps after this result are not hidden: deriving the required terminal
normal form for arbitrary RNS input; treating k=1 mod b and b=1; proving a
uniform global capacity or polynomial-mate obstruction there; and assembling
all original-source sectors. The undeformed resonant controls explicitly
prevent marking these gaps solved by the local theorem.

## Verification and review request

Executed in the assistant container with Python 3.13.5 / SymPy 1.14.0:

    python3 check_terminal_mate_resonance.py

PASS: 570 independently assembled weighted linear systems; 120 exact
resonant primitives; 4 higher-term coordinate-deformed controls; 3 pole-order
controls. The script's initial pole-test structural-equality assertion was
replaced by exact expanded difference equality; the final full run passes.
These are finite regressions, not the universal proof.

No complete repository checkout/network was available in the container, so
scripts/gate.py was NOT run. No Luna or cross-model review was launched by
this session. Request fresh Luna checks of kernel removal, character projection,
no-pole regularity, and the ORIGINAL source Jacobian exponent before promotion.
