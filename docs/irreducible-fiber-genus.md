# Genus after the irreducible-fiber reduction

Author algebraic rederivation, 9 September 2026; independent review pending.
The genus exclusion is historical: Friedland's Theorem 2.11 and Corollary
5.2 already establish it. This replaces the elliptic rank cap in the reduced
setup by an exclusion. Unrestricted JC2 remains open in genus at least two.

## A curve principle

Let `C` be a smooth geometrically integral affine curve over a field `k` of
characteristic zero. Suppose its only invertible regular functions are
`k*`, and a nonconstant regular function `q` has nowhere-zero differential
on `C`. Then the smooth projective completion `Cbar` cannot have genus one.

Proof. In genus one there is a nonzero `k`-rational holomorphic differential
`omega`. Its effective zero divisor has degree `2g-2=0`, so it vanishes
nowhere. No rational point or choice of elliptic origin is required.
The quotient `dq/omega` has neither zeros nor poles on `C`, hence is a unit
and belongs to `k*`. Thus `dq` extends holomorphically to `Cbar`. But `q`
has a pole on the proper curve. After algebraic field extension, a pole
`q=a z^(-n)+...`, with `n>0`, gives
`dq=-na z^(-n-1) dz+...`, a contradiction. QED.

## Application to the actual Keller fiber

Take the actual Keller pair `(P,Q)` with nonzero constant Jacobian and
assume every closed fiber of `P` is irreducible. Put

    k=C(P),    B=(C[P] minus {0})^(-1) C[x,y],    C=Spec B.

The generic fiber is geometrically integral by Lemma 1.1 of
`generic-fiber-mordell-weil.md`. Its units are exactly `k*`: if
`f/p(P)` has inverse `g/q(P)`, then `fg=p(P)q(P)`. Unique factorization
in the original polynomial plane, and irreducibility of every `P-c`,
force `f` to be a constant times a product of those factors.

The Jacobian identity makes `(dP,dQ)` a basis of the source differential
module. Localizing and quotienting by `dP` gives

    Omega^1_(B/k) = B dQ.

Thus `Q` has nowhere-zero differential on this actual affine curve. It is
nonconstant over `k` because `P,Q` are algebraically independent. The curve
principle excludes genus one.

Without the irreducible-fiber hypothesis, the same proof in genus one
produces the nonconstant unit `dQ/omega`. Hence it forces `nu_P>=1`.
This uses a relation of actual boundary divisors, rather than only the
degree of the canonical divisor or a Mordell-Weil rank estimate.

## Kaliman's coordinate choice

Kaliman's published proof gives a polynomial target automorphism followed
by a linear choice `P'=P_1+b Q_1` outside finitely many exceptional
directions, with every `P'` fiber irreducible. We can also require `P'` to
be nonconstant on each boundary image: for any fixed nonconstant curve
in the target, at most one `b` makes `u+bv` constant on it. Otherwise two
such relations would make both `u` and `v` constant. There are finitely
many boundary images, so these additional exclusions remain finite.

Since the change is a target automorphism, it preserves `C[P,Q]`, its
normalization in `C(x,y)`, the original open plane, `N`, and `mu`.
All generic-fiber quantities below refer to the newly chosen `P'`:

    rank Pic^0(Cbar') = N+n_inf'-1.

Genus zero closes the existing argument: the left side is zero and
`n_inf'>=1`, so `N=0`. Genus one is excluded above. Therefore any
noninvertible Keller pair in these reduced coordinates has genus at least
two. The old genus and infinity data must not be carried through unchanged.

## Higher genus

For genus at least two a holomorphic differential has zeros of total
degree `2g-2`. Zeros inside `C` give poles of `dQ/omega`; the quotient need
not be a unit. No argument here removes those zeros.

More generally, every nonzero global pluricanonical section has a zero
inside `C`. Otherwise its quotient by a power of `dQ` would be a unit,
and therefore constant, although that power has poles at infinity.
In higher genus this is consistent with the positive canonical degree.
Generation of the Picard group by boundary classes does not imply that
every effective class has an effective representative on the boundary.

## Primary-source provenance

- S. Kaliman, *On the Jacobian conjecture*, Proc. AMS 117 (1993), 45–51.
  [Published-paper scan](https://scispace.com/pdf/on-the-jacobian-conjecture-2ke8cndajk.pdf),
  [publisher DOI](https://doi.org/10.1090/S0002-9939-1993-1106179-7).
  Checked p.45 for the target reduction, p.49 Lemma 8 for the shear,
  and pp.48,50 for the finite exceptional directions and final choice.
  The mirror supplied the paper after the publisher fetch failed.
  The additional nonvertical requirement above is derived directly.
- S. Friedland, *Monodromy, differential equations and the Jacobian
  conjecture*, Ann. Polon. Math. 72 (1999), 219–249.
  [Primary PDF](https://matwbn.icm.edu.pl/ksiazki/apm/apm72/apm7233.pdf).
  Checked Theorem 2.11, p.231, and Corollary 5.2, p.242, in the locally
  downloaded paper. These contain the exclusion and attribute earlier
  genus results to Razar, Heitmann, and Le and Weber. Those earlier papers
  are not separately checked here. The proof above uses the generic-fiber
  unit group; no external proof prose is imported and no novelty is claimed.
