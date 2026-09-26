# Source-wide selector: at least one RAMIFIED missing prime

26 September 2026. AUTHOR PROOF; request independent scope review before graph promotion.
Consumer W16_SCOPE_ASSEMBLY, existing all-prime-adapter-coverage owner.
This is a standard purity argument with its exact W16 adapter, not a claim
of a new general theorem. It removes an unnecessary coverage obligation.

## 1. Full original-source statement

Let F=(P,Q):X=A2_C -> T=A2_C be a polynomial map with J(P,Q)=kappa in C*.
Put R=C[P,Q], S=C[x,y], K=Frac R, L=Frac S, mu=[L:K], and let A be the
integral closure of R in L. The reviewed Zariski-main construction gives

    X open in Y=Spec A,     pi:Y->T finite,
    pi|X=F.

If F is not an automorphism, then there is an actual missing height-one
prime M in Y minus X for which the normal ramification index e_M of
pi is at least two.

Proof. The map pi is generically separable in characteristic zero and is
etale on X. Suppose it is unramified at EVERY height-one point of Y.
Since Y is normal, T regular and pi finite, purity of branch locus makes
pi etale everywhere. A connected finite etale cover of complex A2 is
trivial, so mu=1. The already-reviewed degree-one Keller consumer makes
F an automorphism, a contradiction. Thus there is a ramified height-one
point, and it is outside X because F is etale. In characteristic zero,
ramification at a height-one point of this finite map is exactly e_M>1:
the residue extension is separable and both local rings at the generic
curves are DVRs. This proves the statement.

No assumption about the number of missing primes, smoothness of all Y,
a selected q, beta support, residue degree, or Euler delay has been used.
In particular this is a SOURCE-QUANTIFIED selector, not just another chart
identity. The complement need not be assumed irreducible.

Primary purity statement checked: Stacks Project Lemma 58.21.4, tag 0BMB,
https://stacks.math.columbia.edu/tag/0BMB . Its normal-source,
regular-target, quasi-finite and codimension-one hypotheses all hold here.
The finite-etale/degree-one suffix is the existing W16/UFC consumer;
no source-side properness is assumed (only the constructed pi is finite).

## 2. Exact chart adapter, retaining source versus cover ramification

For a chosen actual M, let an admitted chart lambda:Spec C[u,c]->Y have
u=0 dominating M and generic normal ramification index s for lambda.
Keep s separate from the Kummer field degree q and the quotient stabilizer.
On this chart the source outputs obey

    J_(u,c)(A,B)=-q*kappa*u^(e_chart-1).

At generic smooth points the determinant chain rule, with separable
residue extensions in characteristic zero, gives

    e_chart-1 = s*(e_M-1)+(s-1),
    e_chart = s*e_M.                                    (1)

Indeed a local normal uniformizer t of M pulls back to a unit times u^s;
the tangential map is generically separable. The determinant of lambda
has order s-1, and pi's determinant pulls back with order s*(e_M-1).
If the repository's normalized chart has s=1, e_chart=e_M; no such
identification is needed for the consequence below.

Thus the selected ramified actual M necessarily has e_chart>=2. Conversely
an e_chart=1 chart belongs to an UNRAMIFIED actual prime (s=e_M=1).
It is not legitimate to infer e_M>=2 from e_chart>=2 without controlling s.

## 3. Corrected existential proof architecture

The following SUFFICIENT W16 programme now has a proved source entrance:

    arbitrary hypothetical noninverse F
        -> an actual ramified missing M
        -> admitted same-source chart with e_chart>=2
        -> uniform exclusion of such RAMIFIED records
        -> contradiction -> original polynomial inverse.

The uniform exclusion remains OPEN. The selector proves neither q=1 nor
e_chart=2, no beta normalization beyond existing lawful ones, and no bound
on source Euler delay. All singular, higher-q, repeated-root and higher-delay
records in that ramified sector still need their valid exclusion or descent.

But an exhaustive exclusion of ALL unramified e_chart=1 records is NOT an
AND prerequisite of this existential route. In particular the pure-beta
q=2,e=1 Danielewski problem is not a required terminal child here. It may
still be useful if it supplies a proved transfer or a mechanism for the
ramified sector. Its absence of a solution does not block the displayed
source entrance.

For r=1 the sole prime MUST be ramified. For r>=2 at least one is ramified;
unramified companions must remain in the same-source data whenever a joint
argument uses them, but the selected record can be the ramified one.
Neither r>=2 nor exclusion of the singleton is assumed in the proof.

## 4. Application to the current work, without erasing evidence

* Retain and independently review the completed pure-beta two-ended descent
  as a uniform conditional algebra result. Do not report it as a universal
  source exclusion or spend more workers on e=1 merely to fill a supposed
  mandatory child of W16.
* Make the next source-wide task explicitly target actual e_M>=2 records.
  Any transfer of the pure-beta e=1 root/shear mechanism must name the
  ramified chart ring and prove its corresponding outer-face inequality;
  an I_n identification alone does not supply it.
* The actual-chart conductor/contact result can be tested directly on the
  selected ramified record, with its maximal-pole and primitive-parameter
  hypotheses. Its current inequality is not yet a global contradiction.
* For a singleton, the multiplicative-factor obstruction supplies an exact
  contradiction consumer, not an existence proof of a second factor.

This is a logical bypass, not a proof that the bypassed e=1 class is empty.
No B0/UFC/Kaliman-specific carrier is silently substituted for the selected M.
The universal ramified-sector obstruction and hence W16/JC2 remain open.
