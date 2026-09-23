MAXMU:=10;;
# Lemma D check on P_L: transitive rho, mu>=2. (*) at the D-node (supp b0 n supp b1 = empty) => supp<a0,a1> = Omega.
Read("PL.g");
Supp := g -> Length(MovedPoints(g));
Disj := function(g,h) return Intersection(MovedPoints(g),MovedPoints(h))=[]; end;
L := LowIndexSubgroupsFpGroup(PL, MAXMU);; c := [0,0,0,0,0,0,0];
for U in L do mu := Index(PL,U); if mu=1 then continue; fi;
  hom := FactorCosetAction(PL,U); im := List(GeneratorsOfGroup(PL), x->Image(hom,x)); c[1]:=c[1]+1;
  full := Length(Union(MovedPoints(im[1]),MovedPoints(im[2])))=mu;
  if not full then c[2]:=c[2]+1; fi;                       # negative control: S != Omega occurs
  if Disj(im[3],im[4]) then c[3]:=c[3]+1; if not full then c[4]:=c[4]+1; Print("LEMMA D FAILS ",mu,im,"\n"); fi; fi;
  k0 := im[1]<>() and im[3]<>();
  k1 := Disj(im[2],im[3]) and Disj(im[1],im[4]) and Disj(im[3],im[4]);
  if k0 then c[5]:=c[5]+1; fi; if k0 and k1 then c[6]:=c[6]+1;
    # budget line: m_cusp >= |supp<a0,a1>| = mu, m_D >= supp(b0) >= 2  => mu + 2 > mu - 1 always
    if Length(Union(MovedPoints(im[1]),MovedPoints(im[2]))) + Supp(im[3]) <= mu-1 then c[7]:=c[7]+1; fi; fi;
od;
Print("MAXMU ",MAXMU," [all, S!=Omega, Dnode(*), Dnode(*)&S!=Omega, K0, K0&K1, K0&K1&(|S|+supp b0<=mu-1)] = ",c,"\n");
QUIT;
