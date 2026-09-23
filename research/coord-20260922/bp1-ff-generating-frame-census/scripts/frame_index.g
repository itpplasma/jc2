# frame_index.g TAG : read TAG.g, build H_T = <g[1], unibranch K_q gens>, report Index(G,H_T)
# EvType matches scan.g: length1=fold(skip,not unibranch sing), length2 equal=node(skip),
# length3 equal=A2(unibranch, include), other=unibranch higher type(include).
EvType := function(w)
  if Length(w) = 1 then return "fold"; fi;
  if Length(w) = 2 and w[1] = w[2] then return "node"; fi;
  if Length(w) = 3 and w[1] = w[2] and w[2] = w[3] then return "A2"; fi;
  return "other";
end;;
tag := ARG_TAG;;
Read(Concatenation(tag, ".g"));
hom := GroupHomomorphismByImagesNC(F, G, g, GeneratorsOfGroup(G));
gens := [Image(hom, g[1])];
for e in EVTS do
  if EvType(e[2]) in ["A2","other"] then
    Append(gens, List(e[3], x -> Image(hom, x)));
  fi;
od;
H := Subgroup(G, gens);
Print(tag, ": |gens H_T|=", Length(gens), "\n");
ind := Index(G, H);
Print(tag, ": Index(G,H_T) = ", ind, "\n");
QUIT;
