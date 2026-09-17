# Chunk 4 — cross R12-07 key descent with R12-15 source resonances

Date: 2026-09-16
Current main: `4e547206fa4cb54efb3dbe521851959da1bd8575` (re-fetched unchanged).
New sibling pin inspected: R12-07 `4be5df198ba2bf1457664db8a3862430887901ed`; R12-15 remains `4823b672328a45217266dad3b6ee08f77d852df3`.

**FOLLOW THROUGH**

## Next executable target

Translate the R12-07 terminal key stopping arithmetic and the R12-15
canonical-source resonance arithmetic into one common set of variables and
test the implication

    complete source compatibility at a positive-degree R12-07 stopping key
        => stopping degree is one of the legal R12-07 pivot degrees.

If true, apply the exact low-weight target shear/translation, strictly lower
`deg_x K`, and iterate to the already impossible x-independent base. This
would give the requested genuinely well-founded H9 descent using the full
source response rather than fixed-V iteration.

The two exact lists to compare are:

R12-07 pivot degrees (in its normalized `ell` variable):

    ell in {n*dT} union {j*m*dT : 1<=j<=floor(n/m)+1}.

R12-15 source-response resonances:

    j_row=S-r*q,
    k=(d_contact/g)*r,
    q=M/g, g=gcd(M,d_contact),

with `1<=k<=d_contact-1` and all resonances before `S`.

The comparison must preserve the distinction between key x-degree, angular
contact degree, radial row index, and source-root degree. No identification
will be made from symbol names alone.

## Falsifier

An admissible exact arithmetic record satisfying all currently proved
same-state identities but with a positive R12-07 nonpivot stopping degree and
no source-response resonance contradiction falsifies this composition. Such
a record is useful only as an arithmetic control unless it is also realized by
the complete marked Keller equations.
