# The terminal H9 eigenmode is an Eulerian-descent problem

2026-09-16. Status: **AUTHOR PROOF / SYNTHESIS**, independent review pending. No descent theorem, H9, H10, or JC2 promotion is claimed.

Decision: **INVENT NEW PATH**, calibrated against Bass/van den Essen's classical Eulerian-operator programme.

## 1. Classical calibration

For a Keller pair, the target-coordinate derivations extend polynomially:

    D_P(P)=1, D_P(Q)=0,
    D_Q(P)=0, D_Q(Q)=1.

Bass observed that these make the source ring a module over the target Weyl algebra. Van den Essen's 1993 paper `Eulerian operators and the Jacobian conjecture` studies exactly the Euler operators `P D_P`, `Q D_Q` and the torsion of `A/C[P,Q]`. In one convenient formulation, a differential operator T is Eulerian when a formal power-series solution of

    T f = polynomial

is necessarily polynomial, modulo the finite polynomial kernel allowed by T.

The terminal H9 operator

    V+c = m P D_P+n Q D_Q+c,   c=H/D>0                 (1)

is therefore not merely analogous to an Euler operator: it IS a shifted weighted target Euler operator.

The classical universal statement strong enough to kill all target-Weyl torsion is JC-equivalent, so it cannot be imported as closure. What matters below is a much smaller, elementary diagonal statement on the correct target completion.

## 2. Elementary weighted Eulerian lemma

Let k be any characteristic-zero field, m,n positive integers and c>0 rational.

On k[[U,V]] define

    E_- = c-m U d/dU-n V d/dV.                           (2)

On the monomial U^i V^j it has eigenvalue

    c-mi-nj.                                             (3)

The resonance equation

    mi+nj=c,  i,j in N                                  (4)

has only finitely many solutions (usually none). Therefore:

**Lemma 2.1.** If `E_- f` is a polynomial in U,V for `f in k[[U,V]]`, then f is a polynomial plus an element of the finite-dimensional resonant kernel spanned by the monomials satisfying (4). In particular f is polynomial.

**Proof.** Outside the finite support of `E_- f`, every nonresonant coefficient of f is forced to zero by (3). The only unconstrained coefficients are the finitely many resonant monomials. QED.

Similarly

    E_+ = c+m P d/dP+n Q d/dQ                           (5)

has no resonance at all on k[[P,Q]], so it is coefficientwise invertible there and its inverse maps polynomials to polynomials.

This is the diagonal special case of van den Essen's Eulerian criterion; no Diophantine extrapolation or global JC theorem is used.

## 3. The correct one-radial-variable target completion

For a terminal H9 state use the R12-04 notation. Choose integers a,b with

    a m+b n=1,

and put

    r=P^a Q^b,
    zeta=Q^m/P^n.                                        (6)

Then

    V(r)=r,
    V(zeta)=0.                                            (7)

Moreover the matrix

    ( log r    ) = ( a   b)(log P)
    ( log zeta )   (-n   m)(log Q)

has determinant `am+bn=1`, hence

    P=r^m zeta^(-b),
    Q=r^n zeta^a,                                        (8)

so

    C(P,Q)=C(r,zeta).                                    (9)

At the terminal pole place r has leading order `t^D`; with the R12-04 convention `tau=t^-1`, r is asymptotic to `R0*tau^-D`. Set

    s=r^-1.                                               (10)

Then s tends to zero and

    V(s)=-s.                                              (11)

The natural TARGET radial completion is therefore

    T=C(zeta)[[s]],                                      (12)

on which

    V+c = -s d/ds+c.                                     (13)

This is a one-variable Eulerian operator. Its only possible nonzero formal kernel is

    ker_T(V+c) =
       0                              if c notin N,
       C(zeta)*s^c                    if c in N.          (14)

No infinite tail can occur in T.

## 4. Exact descent theorem for the H9 formal eigenfunction

R10-07 constructs the unique normalized terminal formal eigenfunction

    Yhat=tau^H*(1+higher tau rows),
    (V+c)Yhat=0.                                         (15)

R12-04 proves that it lies in the larger source-boundary completion

    Lhat=C(z)((tau)),                                    (16)

and is algebraic over the original source field L, but need not be rational.

**Theorem 4.1 (target-completion descent consumer).** If the normalized terminal eigenfunction satisfies

    Yhat in C(zeta)[[s]],                                (17)

then necessarily

    c is a positive integer,
    Yhat=A(zeta)*s^c=A(zeta)*r^-c                        (18)

for some nonzero `A(zeta) in C(zeta)`. Consequently

    Yhat in C(P,Q) subset L.                             (19)

**Proof.** Yhat is nonzero and is killed by (13), so (14) forces c in N and gives (18). Equation (9) gives (19). QED.

Thus, once target-completion descent is known, the infinite H9 correction terminates MUCH more strongly than merely becoming a source polynomial: it is a rational target eigenfunction. The independently reviewed R12-05 Sol theorem rules out a global rational terminal eigenfunction with the required leading data. Hence

    complete terminal state
      + target-completion descent (17)
      + reviewed Sol no-global theorem
        => contradiction.                               (20)

The only open implication in this chain is (17).

## 5. R12-04 pinpoints the failure of target descent

Let

    g=gcd(H,D), H0=H/g, D0=D/g,

as in R12-04. Its exact finite algebraization theorem gives

    Yhat^D0 = Phi*r^-H0,                                 (21)

where Phi is V-constant and, under the closed-invariant-field input, its degree over L is the degree e of the residue element `R0^H0` over `C(psi)`.

This displays TWO independent obstructions to (17).

### A. radial Kummer obstruction

If `D0>1`, then

    c=H/D=H0/D0 notin Z.                                (22)

The s-valuation of a nonzero element of `C(zeta)[[s]]` is integral, while Yhat has s-order c. Therefore target descent is impossible already at the radial value-group level.

### B. angular constant-cover obstruction

If `D0=1`, then c=H0 is integral and (21) becomes

    Yhat=Phi*r^-H0.                                      (23)

Target descent would require

    Phi in C(zeta).                                      (24)

But R12-04 identifies the residue extension

    Lhat^V/C(zeta)  <->  C(z)/C(psi),                   (25)

and its companion power-cover theorem proves, at its stated terminal scope,

    [L(Phi):L]=e >= mE >1.                              (26)

Thus Phi is precisely the nontrivial ANGULAR descent obstruction.

The formal-to-rational problem has therefore split cleanly into:

    radial denominator D0
        + angular constant-cover degree e.               (27)

This is sharper than saying only that an infinite series fails to terminate.

## 6. Why multiple charts are essential

A single radial chart sees (21), but cannot decide whether Phi descends. The angular cover (25) has genuine monodromy and, by R12-04, introduces a finite affine ramification divisor in the auxiliary extension. Note 01 of this packet identifies the local logarithmic residue of such a branch; note 04 explains why isolating a missing sheet requires a selector and global gluing data.

Thus the multiple-chart picture is:

    source boundary completion C(z)((tau))
              |
              | finite algebraic constants / Kummer
              v
    target radial completion C(zeta)[[s]]
              |
              | weighted Eulerian lemma
              v
    rational target field C(P,Q)
              |
              | reviewed Sol no-global theorem
              v
           contradiction.                               (28)

The downward arrow from source completion to target completion is NOT automatic. It is the exact Gordian-knot bridge.

## 7. Candidate H9--H10 unification

After H9 collapse H10 has only the final marked equality-order source after the I2 one-root reduction. The most economical possible role for that remaining source is now:

> H10 is the obstruction to descending the terminal source-sheet eigenmode through (27), i.e. to killing the radial Kummer character and the angular constant-cover/selector class.

This is a conjectural identification, not proved here. It is strictly more precise than the earlier attempted identity `I1 = trace different`: the different detects ramification e-1, while target descent must also detect the full sheet character, including unramified sheet loss and the Kummer value-group denominator.

An exact terminal theorem would be one of:

    complete H10 compatibility => D0=1 and Phi in C(zeta),

or equivalently

    D0>1 or [C(z):C(psi)]>1 => b_source notin image(T).  (29)

Then (20) would close H9 and H10 together.

## 8. Literature calibration

Van den Essen, Proc. AMS 118 (1993), 373--378, explains Bass's Weyl-algebra strategy and proves Eulerian/torsion-freeness results for diagonal target Euler operators after a generic translation to a `nice` Keller map. Adjamagbo--van den Essen, JPAA 81 (1992), records a JC-equivalent shifted-Eulerian formulation.

Those theorems show that a universal source-module statement strong enough to identify every source completion with a target completion would simply repackage JC. The new value of (27)--(29) is that the current terminal H9 state has isolated the exact finite radial/angular descent data that H10 would need to eliminate.
