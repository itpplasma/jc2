# chirality-world control on the coprime case: T(3,4), mu=10, e=6: the 4 S^3-consistent covers
# have dW_Y = S^3_n(K_cap) with n=-5, K_cap = T(2,-3) by (0.1); then |pi_1(dW_Y)| = 5 (lens space
# L(5,.) = -S^3_5(T(2,3))).  In the mirror world it would be S^3_{-5}(T(2,3)), infinite pi_1.
Read("knots.g");
PermOnCosets := function(T, idx, x) return PermList(List([1..idx], i -> PositionCanonical(T, T[i]*x))); end;
k := knots.T34; G := k.G; mu := k.mu;
iso := IsomorphismSimplifiedFpGroup(G); Gs := Range(iso); mus := Image(iso, mu);
ab := MaximalAbelianQuotient(Gs);
cands := [Image(iso, k.lbp * mu^(-k.w)), Image(iso, k.lbm * mu^(k.w))];
L5 := LowIndexSubgroupsFpGroup(Gs, 5);
good := Filtered(cands, cand -> IsOne(Image(ab, cand)) and ForAll(L5, H -> PermOnCosets(RightTransversal(Gs,H), Index(Gs,H), cand) * PermOnCosets(RightTransversal(Gs,H), Index(Gs,H), mus) = PermOnCosets(RightTransversal(Gs,H), Index(Gs,H), mus) * PermOnCosets(RightTransversal(Gs,H), Index(Gs,H), cand)));
lams := good[1]; CHI := -1; g := 3; e := 6; idx := 10;
L := LowIndexSubgroupsFpGroup(Gs, 10);
Print("classes of subgroups of index <= 10: ", Length(L), "\n");
cnt := 0;
for H in L do
  if Index(Gs, H) <> idx then continue; fi;
  T := RightTransversal(Gs, H);
  pm := PermOnCosets(T, idx, mus); pl := PermOnCosets(T, idx, lams);
  M := MovedPoints(pm);
  if Length(M) <> e or Order(RestrictedPerm(pm, M)) <> e then continue; fi;
  if not ForAll(M, i -> i^(pl * pm^(2*g*CHI)) = i) then continue; fi;
  relY := []; relX := [];
  for i in [1..idx] do
    if i in M then Add(relY, T[i]*mus^e*T[i]^-1); Add(relX, T[i]*lams*mus^(2*g*CHI)*T[i]^-1);
    else Add(relY, T[i]*mus*T[i]^-1); Add(relX, T[i]*mus*T[i]^-1); fi;
  od;
  isoH := IsomorphismFpGroup(H); FH := Range(isoH); FR := FreeGroupOfFpGroup(FH);
  QX := FR / Concatenation(RelatorsOfFpGroup(FH), List(relX, r -> UnderlyingElement(Image(isoH, r))));
  if AbelianInvariants(QX) <> [] then continue; fi;
  QY := FR / Concatenation(RelatorsOfFpGroup(FH), List(relY, r -> UnderlyingElement(Image(isoH, r))));
  cnt := cnt + 1;
  Print("survivor ", cnt, ": H1(dW_Y)=", AbelianInvariants(QY), "  |pi_1(dW_Y)| = ", Size(QY), "  (expected 5: lens space, K_cap=T(2,-3), n=-5)\n");
od;
Print("survivors: ", cnt, "\n");
QUIT;
