# postfilter.g: exact Keller filters on rhoenum output (one transitive rho per line).
# PF(presg, infile, outfile, mu): presg defines F, G (or rels), strandC, strandD (1-based
# generator indices of the two ramified components) and LOC (local relations, possibly []).
# Filters, each a test on the permutation images of the original meridian generators:
#   REL  every relator of G maps to () (sanity of the enumeration)
#   TR   transitive on [1..mu]
#   K0   both component meridians nontrivial
#   BW   budget (B_W): rank(a)+rank(b) <= mu-1, rank = mu - #cycles (bl1 s.1, E_w >= 0)
#   K1   every nontrivial orbit at a LOC node is cyclic under exactly one local meridian
#   K2   at a LOC cusp the nontrivial cycles of one local meridian have equal length
#   K3   supp(a)+supp(b)+cusp excess <= mu-1 (VL8 filter.g form)
#   F1   NormalClosure(Im, Stab(1)) = Im and Im not nilpotent (R30 Galois-intermediate thm)
#   BWL  (B_W) with the local terms of the LOC points: m_C + m_D + sum_w E_w <= mu-1,
#        m_w = mu - #orbits<g,h>, E_node = m_w - rank g - rank h, E_cusp = m_w - rank g
#        (bl1-r7-L-deck-budget-lemma s.1; other LOC types contribute 0)
# Output tags: a line passing REL,TR,K0,BW,K1,K2,K3,F1 is a counterexample seed at the filter
# level of this packet: "SEED" with LOC data, "SEED-NOLOC" without (K1/K2 not applicable,
# K3 reduces to supp(a)+supp(b) <= mu-1). BWL is reported (BWLsum) but not required.
Supp := g -> Length(MovedPoints(g));
Rk := function(g, mu) return mu - Length(CycleLengths(g, [1..mu])); end;
PF := function(presg, infile, outfile, mu)
  local inp, outp, line, parts, im, gens, a, b, cnt, g, h, l, O, orbs, lens, ex, ok1, ok2, Im,
        rel, bw, k3, f1, tag, relok, bwl, mw;
  F := 0; G := 0; rels := 0; strandC := 0; strandD := 0; LOC := [];
  Read(presg);
  if not IsFpGroup(G) then G := F / rels; fi;
  gens := GeneratorsOfGroup(F);
  cnt := rec(lines := 0, REL := 0, TR := 0, K0 := 0, BW := 0, K1 := 0, K2 := 0, BWL := 0, K3 := 0, F1 := 0);
  inp := InputTextFile(infile); outp := OutputTextFile(outfile, false);
  SetPrintFormattingStatus(outp, false);
  line := ReadLine(inp);
  while line <> fail do
    if Length(line) > 2 and line{[1..2]} = "L " then
      cnt.lines := cnt.lines + 1;
      parts := SplitString(Chomp(line), " ");
      im := List(SplitString(parts[3], "|"), s -> PermList(List(SplitString(s, ","), Int) + 1));
      relok := ForAll(RelatorsOfFpGroup(G), r -> MappedWord(r, gens, im) = ());
      if not relok then AppendTo(outp, "RELFAIL ", line, "\n"); fi;
      if relok then cnt.REL := cnt.REL + 1; fi;
      Im := Group(im);
      if relok and IsTransitive(Im, [1..mu]) then
        cnt.TR := cnt.TR + 1;
        a := im[strandC[1]]; b := im[strandD[1]];
        if a <> () and b <> () then
          cnt.K0 := cnt.K0 + 1;
          bw := Rk(a, mu) + Rk(b, mu) <= mu - 1;
          if bw then
            cnt.BW := cnt.BW + 1;
            ok1 := true; ok2 := true; ex := 0; bwl := Rk(a, mu) + Rk(b, mu);
            for l in LOC do
              g := MappedWord(l[2], gens, im); h := MappedWord(l[3], gens, im);
              mw := mu - Length(Orbits(Group(g, h), [1..mu]));
              if l[1] = 2 then bwl := bwl + mw - Rk(g, mu) - Rk(h, mu);
              elif l[1] = 3 then bwl := bwl + mw - Rk(g, mu); fi;
              orbs := Filtered(Orbits(Group(g, h), [1..mu]), o -> Length(o) > 1);
              for O in orbs do
                if l[1] = 2 then
                  if not ((ForAll(O, p -> p^g = p) and Length(Cycles(h, O)) = 1) or
                          (ForAll(O, p -> p^h = p) and Length(Cycles(g, O)) = 1)) then ok1 := false; fi;
                elif l[1] = 3 then
                  lens := Set(Filtered(List(Cycles(g, O), Length), k -> k > 1));
                  if Length(lens) <> 1 then ok2 := false; else ex := ex + Length(O) - lens[1]; fi;
                fi;
              od;
            od;
            if ok1 then cnt.K1 := cnt.K1 + 1; fi;
            if ok1 and ok2 then
              cnt.K2 := cnt.K2 + 1;
              f1 := NormalClosure(Im, Stabilizer(Im, 1)) = Im and not IsNilpotentGroup(Im);
              k3 := Supp(a) + Supp(b) + ex <= mu - 1;
              if bwl <= mu - 1 then cnt.BWL := cnt.BWL + 1; fi;
              if k3 then cnt.K3 := cnt.K3 + 1; fi;
              if f1 then cnt.F1 := cnt.F1 + 1; fi;
              if k3 and f1 then
                if LOC = [] then tag := "SEED-NOLOC"; else tag := "SEED"; fi;
                AppendTo(outp, tag, " mu=", mu, " a=", CycleLengths(a, [1..mu]), " b=",
                  CycleLengths(b, [1..mu]), " ex=", ex, " BWLsum=", bwl, " |Im|=", Size(Im), " LOC=", Length(LOC),
                  " rho=", parts[3], "\n");
              fi;
            fi;
          fi;
        fi;
      fi;
    fi;
    line := ReadLine(inp);
  od;
  AppendTo(outp, "COUNTS ", presg, " mu=", mu, " ", cnt, "\n");
  CloseStream(inp); CloseStream(outp);
  return cnt;
end;
