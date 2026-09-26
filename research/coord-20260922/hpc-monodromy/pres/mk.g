Read("../engine/writepres.g");
G:=0;; strandC:=0;; strandD:=0;; LOC:=0;; F:=0;; rels:=0;;
Mk := function(name)
  local comp, i;
  Read(Concatenation(name, ".g"));
  if not IsBound(G) then G := F/rels; fi;
  comp := List([1..Length(GeneratorsOfGroup(G))], i -> -1);
  if IsBound(strandC) then for i in strandC do comp[i] := 0; od; for i in strandD do comp[i] := 1; od;
  else comp := List(comp, i -> 0); fi;
  Print(name, " simplified ", WritePres(G, comp, Concatenation(name, ".pres"), Length(GeneratorsOfGroup(G)) > 3), "\n");
  Print(name, " ngens ", Length(GeneratorsOfGroup(G)), " nrels ", Length(RelatorsOfFpGroup(G)), " comp ", comp, "\n");
  Unbind(G); Unbind(strandC); Unbind(strandD); Unbind(LOC);
end;
for n in ["V_c1","V_c2","L_c1","L_c2","o4","L5"] do Mk(n); od;
QUIT;
