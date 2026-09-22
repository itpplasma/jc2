# Independent ST proof audit

22 September 2026. Fresh Astra Low reviewer, independent of the author.

VERDICT: PASS

REVIEWED SCOPE: Theorem ST in Sections 2.1–2.5, including every geometric generic component, all normalized places, equality in the root bound, and finite algebraic mates. The algebraic implication ST => CF is checked conditional on the stated W16 input. Actual W16 admission and common-face provenance are assigned to a separate reviewer and are not promoted here.

FIRST BAD BRIDGE: none.

## Frozen packet

Exact source commit: `be68686ffc03d2acb42e447422ebb05849866d98`.
Inspected checkout: `3cde172f4439a4173be68883776205a3f7114d8c`.
The entire packet has an empty path-scoped diff against the source commit.
All hashes below are SHA-256 of the reviewed bytes.

| File | SHA-256 |
| --- | --- |
| proof.md | cc1d75e39623ec3b0dfc6f354282bf2379cd9e92d525c784f1ac7df2c17e5362 |
| proof-1.md | 10d911c5878716496fe7c67a2069c7eea09d7c40cddfabc3b2a36a1966d21bb1 |
| proof-2.md | 9f26ac98796a43f5b5019e980d38cedfe06d180e2262a67dc94285de6e727ae3 |
| proof-3.md | 1f5b603ae7b9bb0c8650c80735b0819c29f657b69e9723eeb3b89c062bbaeb5a |
| check_exact.py | f3fcd7f5ef34b3b711242d9fd55fd79fc255a1e526c56dd0f96d512414da3e73 |

Read AGENTS, PLAN, the common-face dependency slice, the triggered carrier contract, the full proof packet, the prior Danielewski onset proof and its scoped review, and the dimension-three control. The initial context request using the informal node name A1 failed; the exact node A_20260922_W16_SAME_SOURCE_COMMON_FACE then supplied the slice. The proof below is reconstructed independently; the prior review and author checker are not used as substitutes for it. A separate reviewer handles exact control replay.

## Independent reconstruction

Put k=overline(C(T)). The generic affine curve P=T is geometrically smooth: each critical curve has constant P in characteristic zero, and there are finitely many critical components and isolated critical points, all with values in C. None lies over T. On each component x is nonconstant, since a constant-x component would make a monic polynomial in y vanish identically. Characteristic zero then makes dx nonzero. Equivalently, the finite projection to x is generically separable; P_y does not vanish identically on a component. Thus omega=dx/P_y=-dy/P_x is a nonzero rational form, regular at all affine source points. At a point use whichever partial derivative is nonzero.

The rational function field of the original generic fibre embeds into every geometric component field after base extension: a nonzero element is a unit after localization to that field before scalar extension. Consequently a putative rational Q restricts, even without geometric connectedness. Along P=T the Jacobian identity gives dQ=-kappa*omega with the stated sign.

Clear the denominator of eta by ell and set r=ell*q, v=ell*eta, m=vd. The weight condition is precisely what removes every negative t exponent from

    K=t^m P(t^(-r),t^(-v)Z-L(t^ell)).

Its leading Z coefficient is one. The cover is the actual generic source field with t adjoined and x=t^(-r); no unrelated surface is substituted. Differentiation gives P_y=t^(-m+v)K_Z and hence

    omega=-r*t^(m-v-r-1)dt/K_Z.

At any normalized point over t=0, integrality from the monic equation makes Z finite. Its residue is a root z0 of f in C. With t=tau^b, its series has a first coefficient c outside C: otherwise K(t,Z) would have only C coefficients and could not equal T*t^m. The discrete exponents and positive valuation of Z-z0 ensure a finite prefix gamma and a positive onset exponent lambda. The coefficient c is transcendental over C.

Expand the finite polynomial K(t,gamma+t^lambda W) over C in fractional powers of t. Its least exponent must be m: a lower exponent would give a nonzero polynomial over C vanishing at c; a higher one cannot yield T*t^m. The coefficient C_m satisfies C_m(c)=T, so it is nonconstant, and its derivative is nonzero at c. Differentiation therefore gives exactly ord_t(K_Z)=m-lambda. Terms following c have positive order and cannot cancel this leading derivative.

If z0 has exact multiplicity s, the W^s coefficient is t^(s*lambda) times a unit, since the s-th Z derivative of K at (0,z0) is nonzero. Thus m<=s*lambda. This argument includes all deeper clusters and all branches above every repeated or zero root; no fixed expansion length is imposed. Consequently

    ord_tau(omega)=b*(lambda-v-r)-1
                  >=b*(m/s-v-r)-1 >= -1.

The last inequality is exactly ST. Equality only ensures at-most-simple poles. If the numerical bound is strict, integral differential order is nonnegative, including after arbitrary ramification.

Every remaining place is accounted for. At finite nonzero t, x is finite. At t=infinity, x=0 is finite as well. At both types of place y is integral over the local valuation ring because P(x,y)-T is monic in y, so y is finite. The point therefore maps into the actual smooth affine source fibre. Its regular time form stays regular on the normalized finite cover: under a ramified local parameter, a regular differential has order at least b-1. This proves the retained-line claim without assuming the Laurent chart itself extends regularly there.

These exhaust the complete curve. A nonconstant rational primitive has a pole somewhere, whose derivative in characteristic zero has order at most -2. The nonzero form just established has no such pole. A hypothetical Q is therefore globally regular and constant, contradicting dQ=-kappa*omega. This proves ST on each component.

Finally the unique extension of D=Jac(P,-) to a finite characteristic-zero field extension commutes with all embeddings into a normal closure. Hence it commutes with trace. An algebraic mate G would produce the rational mate Tr(G)/[E:C(x,y)]. Neither trace regularity nor polynomiality is needed.

## Scope and suffix

For the stated common face, f=h^a and d=ag, so s_i=a*m_i. Substitution into ST cancels a and gives exactly (q+eta)*m_i<=eta*g. This logical suffix is valid; actual W16 hypotheses remain the separate adapter audit's responsibility. At eta=q an oversized root is strictly greater than g/2 and necessarily unique. The criterion provides no producer forcing all roots into the excluded class.

The genuinely two-dimensional step is the complete-curve rational-primitive obstruction on a one-dimensional fibre of a two-variable source. Fibres of the cited three-variable Keller control are surfaces, so this argument asserts no inversion for that map. Original-source monicity is essential to the present exhaustion of finite-x places; it cannot be discarded merely because a cleared chart equation is monic in Z.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: CF follows from ST whenever the exact source monicity, Laurent substitution and common-face initial form are supplied. Rational and finite algebraic mates are then excluded.

UNNECESSARY DEPENDENCIES: ST requires no second polynomial output, normalizer smoothness, missing-prime choice, target integrality, common-face theorem, finite jet cutoff, or source submersion at every special fibre. Generic smoothness and actual monicity suffice for the finite-source argument.

NON-CLAIMS: No universal A1 exclusion, oversized-root exclusion, unrestricted JC2 result, historical novelty determination, or independent full W16 source-admission review. No finite computation proves the universal assertion.

REOPENING CONDITION: A change to the exact equation, onset argument, source-monicity guard, time-form exponent, or new source adapter requires renewed review. Extending the excluded class requires additional mathematical information.
