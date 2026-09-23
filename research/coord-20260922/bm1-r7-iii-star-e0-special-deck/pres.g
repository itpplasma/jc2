Read("bm_D-3_c0.g");
G := F / List(rels, t -> AssocWordByLetterRep(FamilyObj(F.1), t));
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
x1:=F.1;; x2:=F.2;; x3:=F.3;; x4:=F.4;;
# substitute x3 -> x2 (vertical tangent relation)
sub := w -> MappedWord(w, [x1,x2,x3,x4],[x1,x2,x2,x4]);
rr := Set(List(rels, t -> CyclicallyReducedWord(sub(W(t)))));
rr := Filtered(rr, w -> Length(w) > 0);
for w in rr do Print(w, "\n"); od;
for l in loc do Print(l[1]," ", l[2], " ", List(l[4], t -> sub(W(t))), "\n"); od;
QUIT;
