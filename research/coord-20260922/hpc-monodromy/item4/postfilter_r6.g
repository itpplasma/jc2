# R6(a') index-9 census filters on rhoenum output (single curve). Meridians: MERW (words in the
# generators, from sirocco's meridian dictionary) if bound and nonempty, else the generators strandC.
# FA  (F1 parts 2-3, R30 IPWS): exclude if the image is nilpotent or NormalClosure(Stab(1)) <> image
# FB  (F1 s.2): exclude if a meridian image has no fixed point
# FC  (ledger d=5, UNREVIEWED): meridian cycle type exactly 2^2 1^5 or 3 1^6 (mu = 9 only)
# Tags: "SEED" passes FA, FB, FC at mu=9; "SEED-AB" passes FA, FB but not FC (reported, not loud).
PF6 := function(presg, infile, outfile, mu)
  local inp, outp, line, parts, im, gens, cnt, Im, relok, mer, fa, fb, fc, ct;
  F := 0; G := 0; rels := 0; strandC := 0; strandD := 0; LOC := []; MERW := [];
  Read(presg);
  if not IsFpGroup(G) then G := F / rels; fi;
  gens := GeneratorsOfGroup(F);
  cnt := rec(lines := 0, REL := 0, TR := 0, FA := 0, FB := 0, FC := 0);
  inp := InputTextFile(infile); outp := OutputTextFile(outfile, false); SetPrintFormattingStatus(outp, false);
  line := ReadLine(inp);
  while line <> fail do
    if Length(line) > 2 and line{[1..2]} = "L " then
      cnt.lines := cnt.lines + 1;
      parts := SplitString(Chomp(line), " ");
      im := List(SplitString(parts[3], "|"), s -> PermList(List(SplitString(s, ","), Int) + 1));
      relok := ForAll(RelatorsOfFpGroup(G), r -> MappedWord(r, gens, im) = ());
      if not relok then AppendTo(outp, "RELFAIL ", line, "\n"); else cnt.REL := cnt.REL + 1; fi;
      Im := Group(im);
      if relok and IsTransitive(Im, [1..mu]) then
        cnt.TR := cnt.TR + 1;
        if MERW <> [] then mer := List(MERW, w -> MappedWord(w, gens, im)); else mer := im{strandC}; fi;
        fa := not IsNilpotentGroup(Im) and NormalClosure(Im, Stabilizer(Im, 1)) = Im;
        fb := ForAll(mer, g -> NrMovedPoints(g) < mu);
        ct := Set(mer, g -> SortedList(CycleLengths(g, [1..mu])));
        fc := mu = 9 and Length(ct) = 1 and (SortedList(ct[1]) = [1,1,1,1,1,2,2] or SortedList(ct[1]) = [1,1,1,1,1,1,3]);
        if fa then cnt.FA := cnt.FA + 1; fi;
        if fa and fb then cnt.FB := cnt.FB + 1; fi;
        if fa and fb and fc then cnt.FC := cnt.FC + 1; fi;
        if fa and fb then
          AppendTo(outp, SEEDTAG(fc), " mu=", mu, " mertypes=", ct, " |Im|=", Size(Im),
            " primitive=", IsPrimitive(Im, [1..mu]), " rho=", parts[3], "\n");
        fi;
      fi;
    fi;
    line := ReadLine(inp);
  od;
  AppendTo(outp, "COUNTS ", presg, " mu=", mu, " ", cnt, "\n");
  CloseStream(inp); CloseStream(outp);
  return cnt;
end;
SEEDTAG := function(fc) if fc then return "SEED"; else return "CAND-AB"; fi; end;
