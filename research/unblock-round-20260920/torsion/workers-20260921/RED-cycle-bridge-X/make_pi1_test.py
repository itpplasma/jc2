#!/usr/bin/env python3
"""Emit pi1_test.g: for each local-ok case (gap_cases.json) compute
pi_1(X) = H / <<retained meridians>>_H, H = stabiliser of sheet 1,
retained meridians = w g_i w^-1 with 1^w in R_i (i=1: g1 for C_1, i=2: g2 for C_2).
pi_1(X)=1 is a necessary condition for X = A2 beyond chi(X)=1."""
import json, sys
cases = json.load(open("gap_cases.json"))
pres = [l for l in open("../RED-two-point-cycle/gap_lowindex.g") if l.startswith(("f :=", "rels", "Add(rels", "G :="))]
out = pres + ['gens := GeneratorsOfGroup(G);;', 'CosetTableDefaultMaxLimit := 2000000;;',
              'Print("cases ", %d, "\\n");' % len(cases)]
for k, c in enumerate(cases):
    out.append('imgs := List(%s, PermList);; P := Group(imgs);; hom := GroupHomomorphismByImages(G, P, gens, imgs);;' % json.dumps(c["gens"]))
    out.append('H := PreImage(hom, Stabilizer(P, 1));; mers := [];;')
    out.append('for s in %s do w := PreImagesRepresentative(hom, RepresentativeAction(P, 1, s)); Add(mers, w*gens[1]*w^-1); od;;' % c["R1"])
    out.append('for s in %s do w := PreImagesRepresentative(hom, RepresentativeAction(P, 1, s)); Add(mers, w*gens[2]*w^-1); od;;' % c["R2"])
    out.append('if not ForAll(mers, m -> m in H) then Print("case %d: meridian not in H\\n"); fi;;' % k)
    out.append('iso := IsomorphismFpGroup(H);; Hfp := Image(iso);; Q := Hfp / List(mers, m -> Image(iso, m));;')
    out.append('ab := AbelianInvariants(Q);; sz := "n/a";;')
    out.append('if ab = [] then r := CALL_WITH_CATCH(Size, [Q]); if r[1] then sz := r[2]; else sz := "coset-limit"; fi; fi;;')
    out.append('Print("case %d idx %d mu %d ledger_ok %s eps1 %s eps2 %s : H1(X)=", ab, " |pi1(X)|=", sz, "\\n");' % (
        k, c["idx"], c["mu"], c["ledger_ok"], c["eps1"], c["eps2"]))
out.append("QUIT;")
open("pi1_test.g", "w").write("\n".join(out) + "\n")
print("wrote pi1_test.g for", len(cases), "cases")
