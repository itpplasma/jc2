# Joint H9/H10: positive-defect continuation terminates at a source contact

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, not independently reviewed. **OPEN** for emptiness of all resulting same-pair terminal systems; this is NOT a JC2 proof.

## Working packet

TERMINAL CLAIM: an empty global terminal-system theorem replacing H9+H10.
ESTABLISHED HERE: existence of a positive-defect next choice, an integral strict descent invariant, and termination at a source contact for the actual pair, including nonprimitive vertices and every negative mode.
FIRST GAP: source contacts are locally possible; their complete global coefficient systems still require emptiness. The companion note excludes the whole H5 family n=3m-1, not the two other H5 families or all corners.
FALSIFIER: a soluble source equation with no positive-defect choice; an actual continuation increasing E*W; or a lost global/negative mark.
FORBIDDEN: rational primitive equals a marked pair; positive-defect entry is merely assumed; divisor content is reset; a terminal system is called empty because it is finite; H5's polygon is assigned to every corner.
CHECK: `check_r7_h9_h10_positive_defect.py`.

Inputs: reviewed R3-H9 Theorem 1, sections 9--12 and Opus-3 review; H6 section 3; U1 sections 1--4; R6 H10 Theorems 1--3 and its Opus review. The R7 nonprimitive checkpoint leaves the admissible-next-choice lemma open. We prove it and use the ranking E*W.

## 1. Exact state

A state retains the original finite marked coefficient vector and literal pair, kappa!=0, every source support/face equation, an injective rational coordinate pullback Phi, the complete pulled-back F,G including all lower modes, coprime 1<m<n, a common exposed vertex (mW,mE),(nW,nE), source J(F,G)=c(delta)t^p+lower with c(0)!=0, and Z=(p+1)E-W>0. It also retains U1's actual endpoint record and rank stratum, both endpoint marks, polynomial-image equations, divisor content, primitive common root, kernel denominators and fractional resonance data. Auxiliary rational primitives never replace F,G or inherit endpoint data.

## 2. Source equation from a strict common-power face

At a strict face of primitive normal (-a,b), write

    Q=delta^k t^l q(delta^b t^a), q(0)!=0, R=deg q>=1,
    W=l+aR, E=k+bR,
    D=bW-aE=bl-ak>0, T=(p+1)b-a>0.                    (1)

The actual strict source gap forces the two faces to be Q^m,Q^n. Under delta=tau^-a,t=z tau^b, put h(z)=z^l q(z^a). The reviewed complete source-extraction theorem supplies a polynomial V with

    D V'-T(h'/h)V=C z^p, C!=0, rad(h)|V.               (2)

At a nonzero root gamma of h of multiplicity e_gamma, V has a simple zero and D-T e_gamma!=0. If v0=ord_0 V, then

    v0<p+1 => D v0=T l;   v0>p+1 impossible.           (3)

If deg V>p+1, infinity gives D deg(V)=T W.

## 3. Admissible-next-choice lemma

**Lemma 1.** At least one holds:

    Z0=(p+1)k-l>0,
    Z_gamma=T e_gamma-D>0 for a nonzero root gamma.     (4)

Proof. Suppose all are nonpositive and set Psi=V^D/h^T. At every nonzero root of h, ord Psi=D-T e_gamma>=0. At zero, Z0<=0 and (3) give ord_0 Psi>=0. At infinity, T W-(p+1)D=aZ>0; if deg V<=p+1 then D deg V<TW, while if deg V>p+1 equality follows from (3). Hence Psi has no pole on P^1 and is constant. But

    Psi'/Psi=D V'/V-T h'/h=C z^p/V !=0,

a contradiction. QED.

## 4. Strict integer invariant

**Lemma 2.** Either choice in (4) strictly decreases I=E W.

For the lower vertex (l,k), Z0>0 implies k>=1 and l<W,k<E, hence kl<EW. For a nonzero-root choice, after the complete substitution and recentering at gamma,

    E_new=e_gamma, W_new=D=bW-aE,
    e_gamma<=R<=E/b,

so

    E_new W_new <= (E/b)(bW-aE) < EW.                  (5)

The new source degree is T-1 and its leading coefficient is nonzero. No decrease of divisor content or fractional denominator is assumed.

## 5. Positive entry on every H6 chart

**Lemma 3.** For an actual H6 pair there is a nonzero root alpha of M with E=ord_alpha M and (p+1)E-W>0.

Apply the reviewed source theorem to A=M^m,s=mW,T=p+1. It gives polynomial V divisible by rad M with

    W V'-(p+1)(M'/M)V=C, C!=0.

If (p+1)E<=W at every root, V^W/M^(p+1) has no finite pole and order zero at infinity, but has nonzero logarithmic derivative C/V, contradiction. The toric root has

    (p+1)r0-W=(rho-h)r0-(rho r0-h s0)=h(s0-r0)<0,

so a positive-defect root is nonzero. QED.

## 6. Termination theorem

**Theorem 4.** Every actual pair in the above state reaches a sourced noncommuting positive-weight face after fewer than its initial EW strict common-power/lower-vertex moves. Every actual H6 pair enters such a continuation by Lemma 3.

Decrease slope from the current exposed vertex. At the limiting zero-weight slope E/W, T remains positive because Z>0, so (m+n)D-T becomes negative before D reaches zero, impossible for the actual source. Thus a first event occurs at positive D,T: either source equality, which is a terminal sourced contact, or a strict new common-power face. In the latter case Lemma 1 supplies a positive next state and Lemma 2 decreases EW. Infinite continuation is impossible.

At a contact retain

    (m+n)D=(p+1)b-a,  J(H,K)=C t^p, C!=0.              (6)

The separate contact-index theorem gives necessary arithmetic 1<=D<=p, gcd(D,b)=1, b|m or b|n, and

    b((p+1)E-W)=D((m+n)E-1),                            (7)

but these are not emptiness claims.

## 7. Finite terminal systems and first gap

For fixed original corner labels and m,n, path length is bounded by the initial EW and all discrete choices are finite. Each history retains the ORIGINAL coefficient vector, endpoint/rank data and root parameters, and imposes all face, multiplicity, contact and complete source equations on that same vector. Clearing only explicitly nonzero denominators gives an exact finite algebraic compatibility system. No independent endpoint germs are introduced.

At the H5 embedding, use the reviewed exact system (18). The companion surplus-index note proves family n=3m-1 empty. It does not decide n=4m-1 or 2n=5m-1, and other-corner terminal systems are not proved empty here.

## First gap

Exclude the same-coefficient terminal systems with nonzero source, including the two remaining H5 families, uniformly in their parameters. The continuation architecture is closed; the requested terminal emptiness theorem is not.

## Controls

Rational source controls remain outside the regular complete marked-pair hypotheses. U1 K1/K2 retain different endpoint records. Zero-source compositions, noncoprime effective-index examples, non-descending Laurent germs and generic-root specializations are not promoted. Finite checks are regressions, not universal proofs.
