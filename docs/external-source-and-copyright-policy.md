# External-source and copyright policy

This repository may inspect external papers, repositories, preprints, formalizations, code, issue discussions, and other research sources. Access is not permission to copy protected expression.

## Default rule

Treat third-party material as copyrighted unless an explicit compatible license or written permission applies. A public GitHub repository without a license is not an open-source code base merely because GitHub allows it to be viewed or forked.

Allowed research use, with scholarly attribution where relevant:

- mathematical facts, theorem statements, ideas, methods, principles, formulas, algorithms, and discoveries;
- reading an external proof to understand prior art, test a route, or locate a gap;
- independently re-deriving a proof and writing new exposition;
- independently implementing an algorithm from a mathematical specification;
- short quotations when genuinely needed for criticism/provenance and precisely cited.

Do **not** commit the following without an explicit compatible license or written permission and all required notices:

- copied or lightly edited source code, scripts, tests, formal proof code, comments, documentation, diagrams, tables, or proof prose;
- line-by-line translations, ports, mechanical refactors, or close paraphrases of unlicensed material;
- AI-generated adaptations whose substantive structure comes from supplied unlicensed code or prose;
- datasets or compilations with unresolved reuse terms.

Changing names, syntax, programming/proof language, formatting, or wording does not by itself create an independent work.

## Clean-room procedure for unlicensed mathematical sources

When an unlicensed source contains a useful idea:

1. record the source URL/repository, path, exact revision/date, and the mathematical claim or idea used;
2. state an independent mathematical specification/theorem without copying the source exposition or code structure;
3. derive the proof or implementation independently;
4. do not import source-specific identifiers, comments, helper structure, fixtures, generated artifacts, or distinctive prose;
5. if similarity could reasonably be questioned, run and record a comparison/provenance audit before committing.

For `royvanrijn/jacobian-research` specifically, no repository-wide license was present when this rule was added. It may be inspected and cited as concurrent public research, but unlicensed code/prose/formal artifacts must not be copied or adapted here without an applicable scoped license or explicit permission.

## Licensed intake

For any licensed reuse, record source and exact revision, exact files/components, license and scope, compatibility, and all attribution/NOTICE/copyleft/source obligations. Preserve required notices. A license on one upstream subdirectory or artifact does not license the entire upstream repository.

## AI handling

AI assistance does not change these rules. Do not ask an agent to copy, translate, refactor, port, or near-paraphrase unlicensed third-party source into this repository. Agents may inspect it for ideas, prior art, falsifiers, interfaces, or specifications, then produce independently derived mathematics/code. Treat close outputs as potentially derivative until reviewed.

## Provenance, priority and authorship

Mathematical ideas should be cited even when copyright does not protect the idea itself. Copyright, priority, and authorship are distinct: independent reconstruction does not create novelty, and citation alone does not create coauthorship. Track substantive contributions and external dependencies so a later paper can assign credit from actual contributions.

Before publication/release, search for third-party copyright headers, distinctive external identifiers, unattributed URLs/verbatim passages, and fragments with unclear provenance. Quarantine or remove uncertain material until rights and provenance are resolved.

This is an operational research policy, not jurisdiction-specific legal advice.