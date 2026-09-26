# Convert item4 presentations (pres_pts/*.g, pres_ref/*.g) into rhoenum .pres files (comp 0 on
# every generator; no budget role is used for this census).
Read("/home/ert/jc2-hpc-mono/engine/writepres.g");
G:=0;; strandC:=0;; strandD:=0;; LOC:=0;; F:=0;; rels:=0;;
for d in ["pres_pts", "pres_ref"] do
  for fn in Filtered(DirectoryContents(d), f -> Length(f) > 2 and f{[Length(f)-1..Length(f)]} = ".g") do
    nm := fn{[1..Length(fn)-2]};
    if not IsExistingFile(Concatenation(d, "/", nm, ".pres")) then
      G := 0; Read(Concatenation(d, "/", fn)); if not IsFpGroup(G) then G := F/rels; fi;
      Print(d, "/", nm, " ", WritePres(G, List(GeneratorsOfGroup(G), x -> 0), Concatenation(d, "/", nm, ".pres"),
        Length(GeneratorsOfGroup(G)) > 3), "\n");
    fi;
  od;
od;
QUIT;
