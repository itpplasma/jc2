# Concurrent-head reconciliation and the precise new claim

Read this note before result.md. Integration parent:
`e0dd125c815448947b629c35e7e8f96ac15e8588`.
The author packet was frozen against `a85f42fb`; its proof/verifier hashes
remain unchanged. Its first commit object `20b477d0ec37f18583979877569fe2996e0d0404`
was NOT pushed to main. The branch advanced during the pre-push refresh.
No existing source, queue, review, or proof-graph file is overwritten.

## What the concurrent checkpoint already did

The new head independently reviewed and integrated the q=1 common gap,
all-Phi key algebra, weak-edge selector and complete terminal facet.
Consequently Sections 1-5 and the coefficient/root-count part of Section 6
of this packet are an overlapping reconstruction, NOT new parent closure
relative to this integration head. Keep the other workers' provenance.

Read at that head:

- `research/jobs/B0/whole-source-completion-sol-20261002/q1-complete-terminal-facet/sol-complete-facet.md`,
  blob `d375925faac680ffcf0e005b7ce413d152e3ccce`.
- Sibling `sol-root-discriminator.md`,
  blob `86a38ddc429945b082373a1053352d095053d426`.

The notation correspondence is F=A, b=B_edge, w=a, k0=k=H in those
packets. This proof uses the FULL critical stabilizer k0, not just the
minimal degree of the edge root. Its grouped facet formula agrees with
the concurrent all-phase formula.

## New author-level delta: regular roots really give valuation extensions

Section 5 of the concurrent root discriminator stops at a terminal-key
curve branch and explicitly leaves the transfer to the ordinary-target
valuation open. The proposed new result here is narrower than all roots,
but goes beyond that necessary-centre statement:

    For every simple terminal-facet root alpha with F(alpha)!=0,
    there exists exactly one extension of the restricted ordinary-target
    valuation centred at (x=alpha,y=infinity), and it has e=f=1.

No assertion is made for roots of F. No genericity of the actual pair or
of alpha is assumed. For c=0 there are no roots in the asserted class.
For c!=0 the final characteristic gcd is h=1.

The proof uses actual regular parameters

    t=1/y, zhat=t^(B+1)*Z(x,1/t),

not the formal root rho. The simple facet root makes their completed local
ring C[[t,zhat]]. All scalar keys have a nonzero leading y coefficient at
alpha. Earlier characteristic steps have coefficient const*w^nu_i;
a possible final step at 1-d has const*b*w^(nu_i-1), also nonzero.
Their lower y powers cannot dominate at a valuation centred there.

With D=p+1 and G=gcd(D,2), the required orders are the coprime weights

    v(t)=D/G, v(zhat)=(D-2)/G.

On every canonical monomial of R, with scalar exponent S and terminal
power l, the local leading term is

    const*t^(-S-(B+1)*l)*zhat^l.

Different canonical monomials have different exponent pairs, including
at tied weighted degrees. Thus the monomial valuation agrees with
-deg/G on ALL R and hence restricts to the designated target valuation.
This verifies the missing actual-target carrier, rather than merely
constructing the curve Z=0. It gives existence.

The actual target residue generator maps to a nonzero scalar times
`t^((D-2)/G)/zhat^(D/G)`, which generates the local monomial residue
field. Thus f=1. Conversely, any extension at that centre has the same
parameter ratio, with transcendental residue of this primitive ratio.
It is therefore this monomial valuation, and normalization gives e=1.
This gives uniqueness and retains the distinction between source and
restricted target valuation.

Consequently equation (18) in result.md counts the full regular-centre
contribution N_free instead of treating those centres as possible places.
The entire unbounded contribution at F-roots is still present.

## Review and remaining global problem

This extra root-to-valuation theorem has NOT had an independent mathematical
review. The 639 executable checks are identities and bounded controls;
none certifies the completed-local-field argument. The proposed new review
should concentrate on Section 6 and the preceding carrier verification.
The existing reviews in main do not certify this stronger claim.

The root-centre sums, the q>=2 light-axis family, and the unrestricted finite
boundary defect's vanishing remain open. These are ordinary-target-infinity
valuations; their e=f=1 conclusion is NOT a finite-target conductor upper
bound. No proof of JC2, global mu upper bound, or parent promotion follows.
