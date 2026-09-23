# Independent oracle (reviewer): GAP Reidemeister-Schreier on the w9r3 (N) leaf cover.
# Inputs (reviewer-derived, s.1-2 of review): [q]=mu_1=(1,0), [h]=(6,9), c^3=h^-bp (bp=2 forced),
# retained fill meridian q, cap fill meridian lambda -> l+(r+s-1)m_K = h^-1 q^4 (as a closed lift).
pt := function(i,f) return 3*(i mod 3)+(f mod 3)+1; end;
F := FreeGroup("q","c","h"); q:=F.1; c:=F.2; h:=F.3;
for bp in [2] do
  rels := [Comm(h,q), Comm(h,c), c^3*h^bp];
  G := F/rels; gq:=G.1; gc:=G.2; gh:=G.3;
  tau := [0,0,(-bp) mod 3]; a := [0,0,1];
  ph := PermList(List([0..8], n->pt(QuoInt(n,3), (n mod 3)+1)));
  pc := PermList(List([0..8], n->pt(QuoInt(n,3)+1, (n mod 3)+tau[QuoInt(n,3)+1])));
  pq := PermList(List([0..8], n->pt(QuoInt(n,3), (n mod 3)+a[QuoInt(n,3)+1])));
  hom := GroupHomomorphismByImages(G, SymmetricGroup(9), [gq,gc,gh], [pq,pc,ph]);
  Print("bp=",bp," hom ok: ", hom<>fail, " transitive: ", IsTransitive(Image(hom),[1..9]), "\n");
  H := PreImage(hom, Stabilizer(Image(hom),1));
  Print("index ", Index(G,H), "\n");
  # element of G carrying point 1 to point p (right action)
  tr := function(p) local w; w := RepresentativeAction(Image(hom),1,p); return PreImagesRepresentative(hom,w); end;
  fills := [];
  for i in [0..2] do
    p := pt(i,0);
    if a[i+1]=0 then w := gq; else w := gh^-1*gq^4; fi;
    if p^Image(hom,w)<>p then Error("fill not closed"); fi;
    t := tr(p); Add(fills, t*w*t^-1);
  od;
  iso := IsomorphismFpGroup(H); Hf := Image(iso);
  Ff := FreeGroupOfFpGroup(Hf);
  K := Ff / Concatenation(RelatorsOfFpGroup(Hf), List(fills, x->UnderlyingElement(Image(iso,x))));
  Print("H_1(V~_1) invariants: ", AbelianInvariants(K), "\n");
  Ks := SimplifiedFpGroup(K); Print("pi_1(V~_1) simplified: gens ", Length(GeneratorsOfGroup(Ks)), " rels ", Length(RelatorsOfFpGroup(Ks)), "\n");
  mq := MaximalAbelianQuotient(K);
  toK := x -> ElementOfFpGroup(FamilyObj(One(K)), UnderlyingElement(Image(iso,x)));
  # abelian target map G -> Z^2 in (lk K_1, lk K_2)
  img := function(x) local e; e := ExponentSums(UnderlyingElement(x)); return e[1]*[1,0] + e[2]*(-bp)*[2,3] + e[3]*[6,9]; end;
  qo := gq*gc;
  res := [];
  for x in [-12..12] do for y in [-12..12] do
    g := qo^x*gh^y;
    if 1^Image(hom,g)=1 and Gcd(x,y)=1 then
      if IsOne(Image(mq, toK(g))) then Add(res, [x,y, img(g)]); fi;
    fi;
  od; od;
  Print("meridian (q_out,h) exps and image in H_1(E): ", res, "\n");
od;
QUIT;
