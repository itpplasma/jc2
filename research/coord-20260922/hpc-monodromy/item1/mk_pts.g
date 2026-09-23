# Convert every pres_pts/p*_c*.g (localbm_points.sage output) into rhoenum .pres files.
Read("/home/ert/jc2-hpc-mono/engine/writepres.g");
G:=0;; strandC:=0;; strandD:=0;; LOC:=0;; F:=0;;
files := Filtered(DirectoryContents("pres_pts"), f -> Length(f) > 2 and f{[Length(f)-1..Length(f)]} = ".g");;
for fn in files do
  nm := fn{[1..Length(fn)-2]};
  if not IsExistingFile(Concatenation("pres_pts/", nm, ".pres")) then
    Read(Concatenation("pres_pts/", fn));
    comp := List([1..Length(GeneratorsOfGroup(G))], i -> -1);
    for i in strandC do comp[i] := 0; od; for i in strandD do comp[i] := 1; od;
    Print(nm, " ", WritePres(G, comp, Concatenation("pres_pts/", nm, ".pres"), true), " loc=", Length(LOC), "\n");
  fi;
od;
QUIT;
