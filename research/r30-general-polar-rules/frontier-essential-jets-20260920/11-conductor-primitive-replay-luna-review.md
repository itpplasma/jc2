# Luna Max review: Y2 conductor primitive replay

Date: 2026-09-20
Reviewer: Luna Max (fresh independent review)
Controller base: addfd19d6c4fb8d33525523993455824877c3415
Verdict: PASS WITH SCOPE

## Frozen review inputs

The reviewed note is 38675307e55c12c878542cb1e75c1909073658eaff1a238acd749ba73115b45a.
The reviewed checker is 28c29d5166b2ad5a882d5d9597d4a85f3e3be0da878a6f474ba83c68bac94437.
The replay receipt is 716f380b9ee332a601f80b9e4f5262a22b92c242b2a2f3bcc315caf6470de69b.

## Replay

The focused command

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/frontier-essential-jets-20260920/check_conductor_primitive_replay.py

returns PASS_EXACT_CONDUCTOR_PRIMITIVE_NONKELLER_CONTROL. The checker also passes py_compile.

The source-algebra identities were independently reconstructed. With
1+K=xH and y^2=x^3+2x+H, the six displayed surface identities and the U^2
relation reduce exactly. The even/odd decomposition is correct under
D=partial_x-(3x^2+2)partial_H and y^2=R. The central chart x=z^(-2),
y=z^(-3)+z gives H=z^2 and W=z+z^5. The proposed primitive R0 and its
restricted differential alpha reproduce the recorded Laurent expressions,
and the conductor actions check exactly.

The explicit control pair is correctly diagnosed as non-Keller:
Pc=H(1+yK) and Qc=H^2(1/4+W(28+27H^2)), so its original-plane Jacobian is
divisible by H^2. The phrase 1+O(W) can therefore only describe a local or
formal quotient computation; it is not an original-plane identity J(Pc,Qc)=1.

## Scope and first unsupported bridge

This is an exact bounded source-algebra and conductor-primitive replay with
an explicit non-Keller falsifier. It is not a universal Y2 obstruction. The
first unsupported bridge is:

    J(P,Q)=1 in the source algebra
        implies P restricted to E and Q restricted to E are constant.

The replay does not independently prove global primitive descent R in S for a
hypothetical Keller pair, construct the actual retained-prime ideal, or prove
the boundary-constancy implication. It therefore does not close the
positive-essential endpoint or unrestricted JC2.

No PLAN, proof-graph, or frozen-check promotion was performed by this review.
