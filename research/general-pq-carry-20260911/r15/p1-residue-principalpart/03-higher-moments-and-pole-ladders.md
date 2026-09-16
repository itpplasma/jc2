# Full individual higher moments: exact transgression, no stable finite jet cap

2026-09-16. AUTHOR-PROOF / NEGATIVE CONTROL; independent review pending.
Dependencies and original rings are those of notes 01-02. The same single
closed original puncture v and its residue field E are retained throughout.

## 1. Every integral-character principal part, not only the residue

After the specified geometric scalar extension choose q=q_v+s^e. For a
Laurent expansion f=sum_j a_j s^j with finite principal part define

    M_l(f)=Res_v((q-q_v)^l f dq)=e a_{-e(l+1)}, l>=0.       (1)

The E-valued version descends from the separate conjugate places. The
coefficient q_v in (1) belongs to the residue field; it is NOT silently
inserted as an element of the original polynomial source ring R.

With D=d/dp on E, the complete local operators are

    D_Q=(e s^(e-1))^-1 partial_s,
    D_P=D-(D q_v)D_Q,
    Q=q_v+s^e.                                             (2)

**Theorem HM.** For every f in R (and every finite Laurent principal part),

    M_l(D_Q f)=-l M_{l-1}(f),
    M_l(D_P f)=D M_l(f)+l(D q_v)M_{l-1}(f),
    M_l(Q f)=q_v M_l(f)+M_{l+1}(f),                         (3)

where the first lower term is zero for l=0.

**Proof.** Substitute the FULL expansion in (2). A derivative contribution
to the coefficient s^{-e(l+1)} comes from a_{-el}; its multiplier is -l.
Coefficientwise D supplies the first term in the second identity. Ordinary
multiplication supplies the two terms in the third identity. All lower
coefficients are retained. Thus (3) is valid at every jet depth, without
choosing a top face or generic coefficient stratum. QED.

For example, combining the last two equations shows that the apparent
(D q_v)M_0 term in D(M_0(Q f)) is canceled by the M_1 transgression.
It does not create a contradiction with [D_P,Q]=0. Similarly [D_P,D_Q]=0
holds on the whole sequence. Treating M_0(R) as a q_v-module without the
M_1 term is an INVALID inference.

## 2. A concrete unbounded sequence of actual polynomial source jets

The simple-pole representative f of note 02 satisfies

    M_0(f)=g(p)!=0,       M_l(f)=0 for l>=1.

The local expansions may also have nonintegral characters; they never
feed into the integral-character equations (3). Iteration gives

    M_r(D_Q^r f)=(-1)^r r! g(p),
    M_l(D_Q^r f)=0 for l>r.                                (4)

The functions D_Q^r f are ACTUAL polynomials in R, because the Keller
Hamiltonian derivation is polynomial. Therefore there is no finite jet
cap for the whole original-source polynomial ring that is stable under
D_Q at a missing place. This includes an unramified original puncture
(e=1) and does not use several places to cancel each other.

Likewise

    M_r(D_P^r f)=r! (D q_v)^r g(p),
    M_l(D_P^r f)=0 for l>r.                                (5)

When D q_v!=0 the transverse derivative also generates arbitrarily deep
jets. When q_v is constant, (5)'s leading term vanishes, but (4) still
holds. This zero stratum is retained, not excluded by genericity.

Equations (4)-(5) are genuine production of the higher coefficients, not
merely the statement that unbounded poles might be possible. They do not
assert that these derivative iterates obey an additional prepared-mate
opposite-endpoint condition. Such a condition would define a different,
restricted space and is not supplied by a finite jet selector.

## 3. Relation to the finite-p calculation

The ordinary moment M_0(R)=I_v was determined exactly in note 02:

    I_v=Gamma^p,       N_p=C[z_v],       p=p_v(z_v).

The source equation

    f=D_P(P_x integral_x f)+D_Q(Q_x integral_x f)

forces the transverse derivative to be surjective on I_v. It consequently
removes all finite-p integral-character poles but leaves precisely the
fractional-character ladders. If deg p_v=d_v>1 then

    dim_C(Gamma^p_r/N_p)=r(d_v-1).

The polynomial boundary condition q_v in C[z_v] does not remove these
ladders. Finite algebra generation of R, a finite number of punctures,
and finite principal parts for each individual polynomial do not imply a
uniform bound for the entire module. Nor is D-module finite generation
being replaced by C[p]-module finite generation.

The scoped Brieskorn fallback therefore fails at a specific inference:
'finite many places plus complete derivative stability bounds their
allowed poles.' The exact source calculation yields the opposite whenever
a boundary P-projection is ramified. This does NOT construct a polynomial
Keller nonautomorphism; it describes a necessary local/global image if
such a missing point occurs.

## 4. Tests

The moment identities, their commutator, and the leading transverse growth
are checked by independent symbolic Laurent differentiation in
`check_transverse.py`; that entire suite has 6558 exact assertions. The
unbounded proof is (3) followed by induction, not the tested range.
`check_local.py` additionally retains two different unramified punctures
over one q-value, a ramified puncture, all four composed-shear inverse
identities, and a rational-mate control on the original generic fibre.

The exact local higher-principal-part route is falsified as an
unrestricted native-column obstruction. No complete prepared
opposite-endpoint contradiction has been derived from these identities.
