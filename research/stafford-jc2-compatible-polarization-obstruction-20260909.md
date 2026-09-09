# Obstruction to a Koszul-preserving linear Stafford polarization

Author proof, independently reviewed, 9 September 2026. Review passed on SHA-256 `7069f6bc90c97393a53e5b27fe43bb2c431a12aa3ade033c7cf368e26400eaec`, with the Section 5 wording corrected to “not preserving”. JC2 input `a925fce3b50b0c844db1d0260cce09b618883036`; no repository edits. It uses the actual adapter frozen in `stafford-jc2-defect-module-20260909.md`, SHA-256 `1a9fd36e0423d68ba8cc0830ef822bcf30e78dd3ec6e48be70cf8dd59834470e`, and the banked intersection theorem S intersect K=R. No general vanishing theorem or JC2 conclusion is claimed.

## 1. The broader statement

Let k=C, R=k[z_1,...,z_n], K=Frac R, and let L/K be a finite algebraic extension in characteristic zero. Extend the commuting derivations partial_i uniquely to L. Let S be a D(R)-stable R-submodule of L containing R, suppose S intersect K=R, and suppose N=S/R is a nonzero finitely generated D(R)-module.

Then its Bernstein characteristic support contains the entire zero section:

    Z={(z,xi): xi_1=...=xi_n=0} subset Char_B(N).

Here Bernstein degree assigns degree one to both z_i and partial_i. This is an assertion about the Bernstein filtration, not the target order filtration. In the application n=2, S is the actual polynomial source algebra and finite D-generation is proved in the companion packet.

Consequently, if full Fourier transformation is defined by the new operators

    u_i=partial_i,       p_i=-z_i,

the transformed module M has

    L_0={(u,p): u_1=...=u_n=0} subset Char_B(M).

Every homogeneous linear symplectic change of Weyl generators whose new coordinate operators span the SAME operator space span(u_1,...,u_n) preserves L_0. Thus in any such polarization, every scalar annihilator of any nonzero cyclic submodule of M has Bernstein top symbol zero on the whole momentum fibre L_0. In particular, no such annihilator can be monic in a selected momentum with its monic degree equal to its Bernstein degree, as required by the Stafford symplectic-monic preparation.

The last assertion applies to every nonzero cyclic submodule, not just to one chosen generator: in the original module any nonzero class satisfies the same conjugate-difference argument below.

## 2. Valuations of derivatives of algebraic functions

We prove the elementary analytic-algebraic input explicitly. Put

    t=1/z_1,      w_j=z_j/z_1 (2<=j<=n).

When n=1, omit the w variables. The generic infinity valuation on K is the t-adic valuation of C(w_2,...,w_n)((t)); it satisfies v(a)=-deg(a) for every nonzero polynomial a in the original z variables. A nonzero leading homogeneous coefficient cannot disappear here: a_deg(a)(1,w_2,...,w_n) is a nonzero polynomial in algebraically independent variables.

Let E be an algebraic closure of C(w_2,...,w_n). Over E, every finite algebraic extension of E((t)) embeds into E((t^(1/e))) for some e, by the characteristic-zero Newton-Puiseux theorem. Thus any chosen extension of the generic infinity valuation to a finite algebraic extension can be calculated, after residue-field enlargement, from a Laurent-Puiseux expansion. Normalize the valuation by v(t)=1, including when its values are fractional. The residue enlargement does not change this valuation.

The target derivations in these variables are

    partial_(z_j)=t partial_(w_j)                  (j>=2),
    partial_(z_1)=-t^2 partial_t-t sum_(j>=2) w_j partial_(w_j).

Extend each coefficient derivation partial_(w_j) to the algebraic field E; the extension is unique in characteristic zero. On a Laurent-Puiseux series it differentiates coefficients and hence never decreases the t-valuation. The derivation partial_t decreases it by at most one. The displayed formulas therefore give

    v(partial_i a) >= v(a)+1,
    v(partial^alpha a) >= v(a)+|alpha|

for every algebraic element a and every multi-index alpha, with v(0)=+infinity. These calculations commute with the algebraic embedding: the extensions of a derivation to an algebraic field are unique. They therefore apply to every ramification index e and every extension of the chosen generic infinity valuation; no unramified or integer-valuation hypothesis is imposed.

Only this familiar Laurent-Puiseux structure fact is used from valuation theory. One can equivalently prove it using the tame complete discrete valuation extension with algebraically closed residue field. The estimate is not an estimate at an arbitrary boundary divisor of the Keller normalization: it is specifically at a generic target infinity valuation.

## 3. Scalar annihilators and Bernstein symbols

Let 0!=a be algebraic over K and suppose T(a)=0 for

    T=sum_alpha c_alpha(z) partial^alpha,
    m=deg_B T=max_alpha(deg c_alpha+|alpha|).

If the Bernstein top symbol of T were nonzero on Z, the order-zero coefficient c_0 would have degree exactly m. Its contribution has valuation

    v(c_0 a)=v(a)-m.

For every alpha!=0, the estimate in Section 2 and deg c_alpha<=m-|alpha| give

    v(c_alpha partial^alpha a)
       >= -deg c_alpha+v(a)+|alpha|
       >= v(a)-m+2|alpha|
       > v(a)-m.

Thus c_0 a has uniquely smallest valuation in T(a) and cannot cancel. This contradicts T(a)=0. Hence every scalar differential annihilator of a has Bernstein top symbol vanishing on Z.

Now take any nonzero class n=f+R in N. Since S intersect K=R, f is not in K. In a finite normal closure of L/K, choose two K-embeddings sigma,tau with

    a=sigma(f)-tau(f) != 0.

The unique derivative extensions commute with these embeddings. If T lies in I=Ann_D(n), then T(f) is in R and hence fixed by both embeddings, so T(a)=0. Therefore every Bernstein initial symbol of every element of I vanishes on Z.

The cyclic module Dn is D/I with the quotient Bernstein filtration. Its associated graded ideal is generated by these initial symbols, so Z is contained in Char_B(Dn). The standard invariance of characteristic support under choice of a good filtration, and its behavior in a short exact sequence, give

    Char_B(Dn) subset Char_B(N).

This proves the theorem without conflating the scalar LEFT annihilator I with a two-sided annihilator of the whole D-module. The argument can be repeated for every nonzero n.

## 4. Fourier covariance and the stabilizer of the proved Koszul complex

For the actual Keller module in two variables, the companion packet proves exactness of the full Koszul complex K(delta_r,delta_s;N). After full Fourier, this is exactly the coordinate-operator Koszul complex K(u_1,u_2;M). It is exact at all three terms.

Linear symplectic automorphisms preserve the Bernstein filtration, so their characteristic-support covariance is an actual filtered-algebra statement. Under u_i=partial_i and p_i=-z_i, Z maps to L_0. This uses no false covariance assertion for the order filtration.

A linear symplectic change whose new coordinate operators span span(u_1,u_2) has the form

    u'=A u,
    p'=A^(-T) p+B u,

with A invertible and the usual symmetry condition on A^T B. The coordinate change supplies an isomorphism of the two Koszul complexes, so the known acyclicity is preserved. The equations u=0 and u'=0 define the same momentum fibre, and the map on that fibre is invertible. Hence L_0 remains in the Bernstein characteristic support of every nonzero cyclic submodule in the changed presentation.

If a scalar annihilator T had Bernstein degree m and were monic of degree m in p'_1, its top symbol would have nonzero value at the axis u'=0, p'_1=1, p'_2=0 (and analogously for the other momentum). This contradicts containment of L_0. Thus this entire class of compatible linear polarizations is unavailable for the Stafford monic preparation when N is nonzero.

## 5. Exact endpoint and non-claims

The positive input here is the actual algebraicity of all source elements over K, together with the independently banked intersection S intersect K=R. It produces a support inclusion, but that inclusion blocks this attempted transfer of Stafford's two hypotheses.

A symplectic change not preserving the coordinate operator plane can avoid this obstruction to monic preparation. It replaces the known Koszul operators by combinations involving both coordinates and derivatives. No exactness of that new Koszul complex follows from the source polynomial de Rham contraction. In the target/source description such changes require new twisted de Rham information, not a basis change in the proved complex. Proving that exactness is the first missing mathematical input for this repair.

The conclusion is deliberately bounded. It does not exclude nonlinear transformations, a higher-Koszul coisotropic theorem with a different symbol hypothesis, or a genuinely new source argument proving twisted acyclicity. It does not claim that a monic order operator whose Bernstein degree is larger than its selected momentum degree has been ruled out by this argument. The match of monic degree and Bernstein degree is precisely the preparation used in the Stafford guide.

This obstruction works in arbitrary n. It supplies no positive plane-specific gate and does not contradict the actual three-variable Keller control. The bounded compatible-linear-polarization repair has no surviving vanishing mechanism.

## 6. Sources and requested review

The argument is independently derived; no historical novelty claim is made. The differential-module conventions and Bernstein support facts use the primary references already pinned in the companion packet. The Laurent-Puiseux field fact is a standard algebraic input; its exact use, coefficient field, and ramification normalization are stated in Section 2. Stafford comparison is the local proof guide at commit `213ae2073030c8a897087152a616b8f8c1292df2`, especially its symplectic monic reduction and canonical quotient sections.

Independent review requested: the infinity valuation estimate under every finite ramification; unique extension and commutation of derivations with embeddings; the use of scalar cyclic annihilators; Bernstein characteristic-support inclusion; Fourier signs and filtration covariance; the symplectic coordinate-plane stabilizer; and the restriction of the endpoint to polarizations preserving the known Koszul operators.

Primary-source follow-up, 9 September 2026: Stacks Project Lemma 15.116.7, https://stacks.math.columbia.edu/tag/0EXT , supplies the tame uniformizer-root reduction used in Section 2. Over the complete DVR E[[t]] with algebraically closed residue field E and characteristic zero, the unramified part is trivial. The complete-DVR framework is https://stacks.math.columbia.edu/tag/0EXQ . The discovery worker checked these sources after freezing the proof; this is provenance confirmation, not an additional JC2 premise.
