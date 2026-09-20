# Luna Max review: HK quotient inverse audit

Date: 20 September 2026
Reviewer: Luna Max (fresh independent review)
Frozen base: main@2dcffc027a56ebe38e2bcc31ced4cfe1ba46b541
Verdict: PASS WITH SCOPE

## Frozen inputs

Audit note SHA-256:
921ae82414ef4154019c131cba0d4bd6a96c6d1c663b8061c8e5bdb036ea5094

Checker SHA-256:
6fd98e9ac1cb6a267e287c2a1fac6fd7c1d5a4ee2bd1d0adad92fcb4ba69cc01

Receipt SHA-256:
5fe1d6e8bcf7631e330c3c25747b3642d4dca147a406137c0e7a9605b51243a0

## Independent verification

For the exact chart x=z^(-2), y=z^(-3)+z+z^6w, the source expansions are

    V=2w+4w^2z+O(z^4),
    W=z+4wz^2+4w^2z^3+O(z^4).

Substitution of the concurrent packet's displayed inverse gives

    V-t=12t^4s^3+O(s^4),
    W-s=t s^2-2t^2s^3+O(s^4),

so it is not an inverse to the stated order. The corrected coefficients

    z=s-2t s^2+9t^2s^3+O(s^4),
    w=t/2-(t^2/2)s+2t^3s^2-11t^4s^3+O(s^4)

give V=t+O(s^4) and W=s+O(s^4). The checker returns
PASS_EXACT_HK_INVERSE_AUDIT.

## Scope

The first invalid bridge is the displayed source-chart inverse to the
transformed differential expansions and quotient classes in the concurrent
HK packet. This does not refute the abstract completed-quotient idea; those
expansions and classes require recomputation with the corrected inverse. No
JC2 or Keller conclusion follows.
