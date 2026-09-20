Read(Concatenation("G_", name, ".g"));;
out := Concatenation("li6_", name, ".log");;
for k in [2..7] do
  li := LowIndexSubgroupsFpGroup(G, k);;
  if Length(li) > k then AppendTo(out, "index <= ", k, ": ", Length(li), " classes (Z has ", k, ")  => NONABELIAN\n"); else AppendTo(out, "index <= ", k, ": ", Length(li), " classes (Z has ", k, ")\n"); fi;
od;
AppendTo(out, "done\n");
