# Exact Euler test T2 for covers of B_k (dual-of-graph curve of type (k-1,k)): nu = (k-2)(k-3)/2 nodes, k-2 cusps, beta = 2 nu + k - 2.
# mu*nu = 1 + d(beta-1) - (k-2) n_c - nu n_n, with n_c = #Fix<s1,s2>, n_n = #Fix<s1,s3> (conjugation-invariant counts), all fixed sheets retained.
SizeScreen([4000,24]);; Read(Concatenation("G_", name, ".g"));; k := Length(GeneratorsOfGroup(G)) + 1;; nu := (k-2)*(k-3)/2;; beta := 2*nu + k - 2;;
subs := LowIndexSubgroupsFpGroup(G, mumax);; nfix := 0;; npass := 0;;
for H in subs do mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H); g := List(GeneratorsOfGroup(G), x -> Image(act, x)); d := Number([1..mu], s -> s^g[1] = s); if d = 0 then continue; fi; nfix := nfix + 1;
  fx := function(gens) return Number([1..mu], s -> ForAll(gens, h -> s^h = s)); end;
  nc := fx([g[1], g[2]]); nn := fx([g[1], g[3]]); rhs := 1 + d*(beta-1) - (k-2)*nc - nu*nn; lhs := mu*nu;
  if lhs = rhs then npass := npass + 1; fi;
  Print(name, " mu=", mu, " d=", d, " n_c=", nc, " n_n=", nn, " mu*nu=", lhs, " rhs=", rhs, " T2:", lhs = rhs, "\n");
od; Print(name, " index<=", mumax, ": ", nfix, " covers with a fixed sheet; T2 (Euler equality) holds for ", npass, "\n");
