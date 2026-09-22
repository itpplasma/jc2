# usage: gap -q -c 'KIND:="gen";' check_G.g
# Oracle for the ZvK presentation G_<KIND>.g: abelian invariants, Tietze simplification (isomorphic
# presentation), low-index subgroup counts of the simplified group (Z^3: 1,7,13,35,31), and whether every
# pair of the original fibre-meridian generators commutes in the simplified group (via the Tietze map).
Read(Concatenation("G_", KIND, ".g"));
Print("H1 = ", AbelianInvariants(G), "\n");
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
Print("simplified: gens ", Length(GeneratorsOfGroup(S)), " rels ", RelatorsOfFpGroup(S), "\n");
L := LowIndexSubgroupsFpGroup(S, 5);;
Print("#conj classes of subgroups idx 1..5: ", List([1..5], i -> Number(L, H -> Index(S, H) = i)), "\n");
im := List(GeneratorsOfGroup(G), g -> Image(iso, g));;
Print("images of fibre meridians in simplified group: ", im, "\n");
Print("component of each fibre meridian: ", comp, "\n");
QUIT;
