# Independent audit: rank-two saturation repair

Date: 2026-09-21.  Scratch proof audit; no repository or Git state changed.

## Frozen inputs

Candidate:
`/home/ert/proj/jc2-scratch.WuqWEE/codex-rank-two-saturation-repair.md`

Candidate SHA-256:
`3e8821f52a3e543e92ac71620eb1f56ec603cf308b1a2eb2acf6864e3b31698a`.

Comparison source:
`research/unblock-round-20260920/torsion/39-pair-separation-triple-rank-structure.md`,
working-tree SHA-256
`f8f9b9ce27bcc580c908561cef51d5bbd3a0a06a23cc7f771ae3704a51729435`,
read at research HEAD `e6fccc7be122b41e371395e83d50115a47366417`.

## Verdict

**VERDICT: PASS, at the stated abstract polynomial-module scope.** The
countercontrol really satisfies the advertised rank-two and pair-separation
conditions while refuting the additional assertion that a saturated cyclic
generator can be chosen in the original direction space.  The replacement
PID theorem is correct and gives a generator outside `L_0` with the claimed
degree bound.  No geometric jet-stratum or Keller-source assertion is
certified here.

**REVIEWED SCOPE:** the explicit `p=t^3-t` example; the failure of
`m in L_0`; saturation over `R=C[p]`; and the proof of the repaired theorem
for a finite-dimensional affine `L=q_*+L_0` under its explicitly listed
rank and degree hypotheses.  Theorem T is used only to identify the printed
membership claim being corrected.

**FIRST BAD BRIDGE:** none in the repaired abstract theorem.  In torsion/39
Theorem T, the sentence that the saturated rank-two module has a generator
`m_1 in L_0` is false as an unqualified module implication; the packet's
example is a direct counterexample to that sentence.

## Countercontrol

Put `R=C[p]`, `p=t^3-t`, `q_*=p^2t`, and
`L_0=span_C{1,p,p^2,(p-1)t}`.  The ordinary `t`-degrees of the directions
are at most `6`, while `q_*` has degree `7`; hence every member of
`L=q_*+L_0` is monic of degree seven.  Here
`C[p]_{degree_t <=6}=span_C{1,p,p^2}`.

On a squarefree fibre `p=u` with `u != 1`, the values of `(p-1)t` are
`(u-1)t_i`, so every pair of distinct roots is separated.  At the same
time every member of `L` evaluates on a root triple as a linear combination
of `(1,1,1)` and `(t_1,t_2,t_3)`: `q_*` contributes `u^2t`, and the only
nonconstant direction contributes `(u-1)t`.  Thus the triple evaluation
rank is at most two.  The finite critical points of `t^3-t` are simple with
distinct critical values; the resulting two transpositions generate `S_3`,
so the advertised symmetric/3-transitive control is present.

Every `m in L_0` has the form `A(p)+c(p-1)t`, with `c in C`.  If `c=0`,
`R+Rm=R` cannot contain `q_*`.  If `c != 0`, the coefficient of `t` in
every element of `R+Rm`, using the `R`-basis `1,t,t^2` of `C[t]`, is
divisible by `p-1`; the coefficient of `t` in `q_*` is `p^2`, which is not.
Therefore no `m in L_0` has `L subset R+Rm`.

The rank-two saturation computation is also exact.  Over `K=C(p)`, the
span is `K+Kt`, and intersection with `C[t]=R\oplus Rt\oplus Rt^2` gives
`R+Rt`.  In fact the unsaturated generators already produce `t`, since
`p^2-(p+1)(p-1)=1`; in particular the saturation generator `t` is not in
`L_0`.  This strengthens, rather than weakens, the countercontrol.

## Repaired PID theorem

Let `E=C[t]`, with `R=C[p]` and `K=C(p)`.  Since `p` has degree `r`,
`E` is free over `R` with basis `1,t,...,t^(r-1)` (monicity is unnecessary;
the leading coefficient can be divided out).  For
`V=span_K(L)` and `S=V intersect E`, `S` is an `R`-submodule containing
`R*1`, has rank two, and is saturated: if nonzero `a in R` has `a x in S`,
then `x=(a x)/a` lies in `V`, hence in `S`.

The quotient `S/R` embeds in the free module `E/R`; it is therefore a
torsion-free rank-one finitely generated module over the PID `R`, hence
free of rank one.  A lift `m in S` of its generator gives
`S=R+Rm`, and `m notin R`.

Subtracting a suitable element of `R` whenever the current `m` has degree
divisible by `r` cancels its leading term.  This is possible because
`deg A(p)` is a multiple of `r` and the leading coefficient of `p` is
nonzero.  The degree strictly decreases, the class modulo `R` is unchanged,
and the nonzero generator class prevents the process from ending in `R`.
Thus we may assume `deg m` is not divisible by `r`.

Choose the assumed `f in L_0\R`.  Write `f=A(p)+B(p)m`.  Since `f notin R`,
`B != 0`.  The two summands have degree residues `0` and `deg(m)` modulo
`r`, so their leading terms cannot cancel.  Consequently
`deg f=max(deg A(p), deg B(p)+deg m)` and `deg m <= deg f <= s-1`.
As `L subset S`, this proves `L subset R+Rm` with `m notin R` and the
advertised degree bound.  No step requires `m in L_0`.

## Relation to torsion/39

The packet correctly isolates the false part of Theorem T.  The rank bound
`dim_K span_K(L) <= 2`, if obtained from the 3-transitive triple-minor
argument in Theorem T, is enough for the repaired theorem once pair
separation supplies a direction outside `R`.  The resulting lower-degree
representation `q=A(p)+B(p)m` survives, but any downstream statement needing
the chosen `m` itself to lie in the original geometric direction space is
not discharged.  The packet explicitly and correctly leaves the
triple-rank argument, member adapter, filling topology, and geometric
realizability outside scope.

## CONDITIONAL SUFFIX THAT SURVIVES

Under the repaired theorem's rank-two, pair-separation, and degree hypotheses,
the algebraic lower-degree/de Jonquieres representation survives.  The
original stronger `m in L_0` conclusion and any geometric consequences that
depend on that membership must be removed or separately proved.

## UNNECESSARY DEPENDENCIES / NON-CLAIMS

No geometry, source identity, actual jet-stratum realization, complement
group, or universal JC2 conclusion is used.  The monodromy discussion is
needed only to verify that the abstract example meets Theorem T's advertised
control; it is not used in the PID proof.

## REOPENING CONDITION

Reopen only with an additional geometric hypothesis proving that the
saturated rank-two generator can be selected in `L_0` (or an explicitly
equivalent replacement).  The abstract module implication is permanently
refuted by the displayed example.
