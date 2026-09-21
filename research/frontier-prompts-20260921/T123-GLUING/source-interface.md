# Force the six-cap local class from actual marked cap data

21 September 2026. Astra AUTHOR-PROOF; independent review PENDING.
This supplements S37 in proof.md. It is conditional on the ACTUAL minimal
source/collar/canonical producers of T123/actual-gluing/02,04,05,07.
It does not turn their author status into independent review.

## C37: source-applicable consumer, not a selected filling

Suppose an actual hypothetical Keller source has complete irreducible
nonproper divisor with birational polynomial normalization degrees (3,7).
Suppose its actual connected exterior cover has fibre degree one, genus
zero, no existing exceptional fibres, and six missing boundary tori with
normal indices 9,9,9,9,9,10h-1, h>=1; its total degree is 21h+84 and its
retained degree is 11h+40. Suppose the actual minimal finite-arm and
relative-collar description, missing normalization degree one, and the
marked canonical cap identity in the preceding packets apply.

Then this source is impossible, without assuming beforehand that the
finite caps are five empty arms and one [-h] arm, or that the finite
normalization has a specified analytic quotient-pair presentation.

These are hypotheses about the actual finite normalization and actual
source boundary. An exterior covering and an unrelated sphere filling
are insufficient. The conclusion excludes every h, not a bounded list.

## 1. The actual simultaneous sphere equation forces regular caps

Use the exact marking of actual-gluing/07. Write a_j>=1 for the
intersection number of the actual missing meridian with a regular fibre,
and alpha_j for the determinant of its actual finite arm. Thus

    e_j a_j = 10 alpha_j - 1.

Let u be the number of a_j>1 and v=6-u. The completed boundary of the
actual plane source is S^3. The actual simultaneous Seifert calculation
therefore gives u<=2 and the degree-free equations from that packet.
For u=1 one would have 10=(2v-1)a+1=9a+1, impossible for a>=2.
For u=2 one would have 10=2vab+a+b=8ab+a+b>=36, impossible.
Consequently u=0: all six actual caps are regular, a_j=1.

The canonical equation now gives alpha_1=...=alpha_5=1 and alpha_6=h.
For a nonempty minimal negative chain, write alpha/beta=[b_1,...,b_s]^-,
where b_i>=2, 0<beta<alpha. The actual adjunction calculation gives
beta congruent to a modulo alpha. With a=1 this means beta=1. The
continuant of b_2,...,b_s is at least s; hence s<=1. Thus determinant
one means an empty chain, and determinant h>1 means exactly one curve
of self-intersection -h. At h=1 all six chains are empty.

No cap was reembedded or given a new slope. The inference used the
actual canonical identity and the actual simultaneous source filling.
Its sign convention is precisely lambda=a*m_j-alpha*h_fibre and the
positive target relation [h_fibre]=21[m]; reversing either alone is not
permitted. This section is a new consumer of those author interfaces,
not an independent review of them.

## 2. What a one-curve actual resolution supplies numerically

We need the following local lemma, which avoids assuming analytic
classification of all lens-space singularities.

Let pi:(Y,y)->(C^2,0) be finite and normal, etale off one missing curve
M. Assume the normalization map M->Dtilde has degree one, with normal
index e>=2, and D is an intrinsically singular branch having one Puiseux
pair (a,b). Suppose a resolution of the ACTUAL pair over y has exactly
one exceptional curve E=P^1, E^2=-h, h>=2, and the smooth strict
transform of M meets E transversely once. There are no other exceptional
curves over y. Then

    n(pi)=e*h*a*b/(h*(a+b)-1),   r_y=n(pi)-e.             (RQ)

Proof. A tubular neighborhood of the exceptional curve is the oriented
disc bundle of Euler number -h over S^2. Its boundary is the circle
bundle L_h, with fundamental group Z/h. This is the actual local link,
because the resolution is an isomorphism off its complete exceptional
fibre. The link of M is a normal circle fibre: in a transverse crossing
chart, the strict transform of M is the normal disc at its point on E.
Thus its class generates pi_1(L_h).

The universal cover of L_h is S^3, concretely the map from the unit
circle bundle of O(-1) to that of O(-h), raising each circle coordinate
to its hth power. The inverse image of the indicated fibre is one Hopf
circle, mapping with degree h. Extending radially gives the same
statement for punctured germs and their distinguished curves.

Give this connected degree-h cover of Y\{y} its induced complex
structure and extend it normally and finitely over y by SGA 1 XII 5.4,
with closed exceptional set {y}. The completed cover W has one point
above y; this follows either from the radial model or the connected-
component completion argument in topological-transfer.md. Its topology
is the cone on S^3, and its distinguished curve has the unknot link.
Compose its finite map with pi. Off the target discriminant this is a
finite analytic etale cover of degree h*n(pi). Its sole critical branch
has normal index e and normalized tangential degree h.

Transport this composite cover to the monomial branch v^a=u^b using
exactly the marked one-pair construction in topological-transfer.md.
The normal completion retains the cone-on-S^3 topology and the unknot
critical branch. Algebraize the transported cover of the global
monomial complement by SGA 1 XII 5.1 and take its finite normalization
over C^2. Uniqueness of normal extension (XII 5.3) identifies its local
germ with the transported completion. Mumford's normal ALGEBRAIC
4-cell criterion therefore makes it smooth; Milnor's irreducible-branch
commutator criterion makes its critical branch smooth. No analytic
version of Mumford beyond the algebraic theorem is being silently used.

Apply Theorem L to this algebraic local model, with f=h and surface
degree h*n(pi). It gives (RQ). The covering degree, normal index and
normalization degree were preserved by the marked transport, so (RQ)
is the required formula for the ORIGINAL pi. This proves the lemma.

For a smooth target branch, the normal local extension is the cyclic
model (s,t)->(s^e,t), so its source is smooth and r_y=0. In particular
no h>=2 exceptional point of the stipulated kind lies above a smooth
branch. Additional target branches at the same value do not alter the
lemma if they are unramified in this local orbit: fill them first,
retaining the one actual discriminant branch, as in higher-singularities/01.

## 3. Compose with the actual source and close this infinite class

The minimal-arm description puts all exceptional curves over finite
missing points in the stated arms. An empty arm gives a smooth pair:
the proper birational resolution has no positive-dimensional fibre
there, hence is an isomorphism over the normal germ, and the strict
missing curve is smooth in the SNC source. A nonempty one-curve arm
contracts to one point, with its root meeting that curve once transversely.
It supplies exactly the hypotheses of RQ; it does not require us to
identify the original analytic pair with a quotient pair.

The actual missing normalization degree one follows from the supplied
coprime whole-exterior producer (actual-gluing/05), not from its cycle
length alone. Branch separation and the complete reduced divisor give
the original-source Euler ledger used in proof.md.

Every finite intrinsic branch of a (3,7) polynomial normalization has
multiplicity at most three and a single Puiseux pair, with total finite
delta budget six, as proved in S37. Therefore RQ applies wherever the
long arm can contract. The five empty arms use L with f=1.

Now repeat S37's arithmetic without any change: the five smooth index-9
primes allow only (2,5), (3,4), (3,7). For h=1 the total defect is a
multiple of six, not the required 50. For h>1, integrality rules out
(2,5) and (3,4); the resonant (3,7) branch exhausts the delta budget and
gives total defect 11h+61 rather than 11h+39. The discrepancy is 22.
This proves C37 under its actual-source interface hypotheses.

## First remaining implication and review obligations

This repairs the extra *chosen-cap-class* premise for this six-cap
exterior family, provided the actual source producers are valid. The
universal obstruction is still absent: no argument here forces an
arbitrary surviving source into this family or handles all other
finite-arm/exterior data. Special multi-piece infinity and arbitrary
reducible complete divisors are not covered.

Independent review must check the original minimal-arm/collar/canonical
interfaces, the one-curve link/curvette identification in section 2,
the finite normal completion and algebraization, and the composition
with the original sheet Euler ledger. The existing fixed-cusp, degree-13
exterior, degree-210 abstract quotient and (3,7) exterior constructions
remain valid controls at their stated scopes. No abstract source
reconstruction, Fox reembedding, guessed longitude or smooth disk-cap
shortcut occurs in this consumer.

Primary imports and exact locations are those recorded in
`topological-transfer.md`: SGA 1 XII 5.1, 5.3, 5.4; Mumford (1961),
printed p.20; Milnor (1968), Corollary 10.2. The disc-bundle/Hopf-cover
calculation is given here. Novelty is unresolved; no universal node or
independent-review status is promoted.
