# All-field source Euler exclusion for full-vector Burau actions

20 September 2026. **AUTHOR PROOF; independent review pending.** This
controller argument generalizes Fable's degree-342 control in
`torsion/09-burau-survivor-and-euler-bound.md` to an all-field source
exclusion. Base: the merge of author C/34 with Fable's `38ed0618` control.
The exact source-retention input is C/31. No new cover enumeration is used.

## Quartic theorem

Let `q` be any prime power and `t` a nonzero element of `F_q`. Suppose the
reduced Burau representation of `B4` on `F_q^3` is transitive on all
`q^3-1` nonzero vectors. Then this action cannot be the complement
monodromy of an actual Keller map whose complete nonproper divisor is the
canonical two-cusp quartic from C/14.

The theorem does not claim that the corresponding abstract stabilizer fails
C4. Fable's exact degree-342 calculation reports that C4 can hold, and the
same script has been replayed successfully here. It is the plane Euler
condition, not the proposed universal half-twist theorem, that excludes it.

## Fixed-vector count and Euler contradiction

For reduced dimension `r>=2`, the matrices used in Fable's exact script
are the identity except in row `i`, where the diagonal is `-t`, the left
neighbor is `t` if present, and the right neighbor is `1` if present.
They satisfy the Artin relations. Each `M_i-I` has exactly one nonzero row
and at least one nonzero off-diagonal entry. Thus its rank is one and it
fixes a vector hyperplane. On the nonzero vector set the fixed count is

    f=q^(r-1)-1.

The actual retained degree is at most this number; it need not equal it,
and no peripheral-transitivity claim is needed.

For the quartic, `r=3`, `mu=q^3-1`, and C/31 gives

    1=chi(A2_source)=mu-3d+sum_{singular points} n_p,
    0<=d<=q^2-1,       n_p>=0.

For `q>=3` this is impossible:

    1 >= q^3-1-3(q^2-1)=q^2(q-3)+2 >= 2.              (1)

For `q=2`, necessarily `t=1`. Then `M_i=I+N_i` with `N_i^2=0`, so
`M_i^2=I`. The action factors through the ordinary Coxeter quotient `S4`.
The reviewed C/22 pure-braid obstruction excludes any nontrivial transitive
action of this kind from C4. This completes the all-field theorem.

Proper orbits inside the nonzero vectors are outside the full-vector
hypothesis. Neither their degrees nor their fixed counts may be replaced
by `q^3-1` and `q^2-1` in (1).

## Conditional higher-braid consumer

The same proof is available to Fable's higher-braid lane without extending
the group's source adapter silently. Suppose an actual complete divisor has
a proper coprime-degree `(r,r+1)` parametrization, exactly `r-1` ordinary
cusps, and only ordinary nodes otherwise, with `r>=3`. Suppose its actual
meridian-marked group is `B_(r+1)` and the monodromy is the full nonzero
vector Burau action on `F_q^r`.

Genus gives

    v=(r-1)(r-2)/2,       beta-1=2v+(r-1)-1=r(r-2).

C/31's Euler bound requires

    mu*v <= 1+d*(beta-1),
    mu=q^r-1,             d<=q^(r-1)-1.

The difference between the left side and the largest possible right side is

    q^(r-1)*(r-2)*((r-1)*q/2-r)
      + (r-2)*(r+1)/2-1.                              (2)

For `q>=3,r>=3`, the first term is nonnegative and the second is positive
(already one for `r=3`). This contradicts the bound. For `q=2` the same
involutory-meridian argument uses C/22 for `B_(r+1)`.

This algebra does not prove the general marked complement theorem for
duals of polynomial graphs. For `r>=4`, its geometric applicability remains
conditional on that separate theorem and the stated singularity data.

## Exact control and handoff

The frozen GAP input in Fable's degree-342 log is `p=7, texp=2`, meaning
`t=Z(7)^2`. The local GAP replay prints its prime-field integer value as
`2`, not `3`. The reciprocal logged value `Z(7)^4` is `4`. Therefore the
prose parameter pair `3,5` in the original note is not the exact input of
the stored degree-342 receipts; use the logged field expressions.

The replay command, from the `torsion/sage` directory, was

```text
timeout 90s gap -q --quitonbreak -c 'name:="B4";; p:=7;; texp:=2;;' burau_c4n.g
```

It exited zero and returned `mu=342`, trivial all-half-twist quotient, and
empty quotient abelian invariants. This is a replay, not independent
specification review. The universal proof (1)--(2) needs no successful C4
computation, only the full-vector action and its fixed-hyperplane count.

The live universal problem is the combined source-labelled conditions,
including Euler and PB. A group-only half-twist obstruction cannot be used
as the universal target while this exact countercontrol stands.
