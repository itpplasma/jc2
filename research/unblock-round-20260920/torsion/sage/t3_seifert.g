# T3 Seifert test for B_4 covers of the (3,4) dual-of-graph curve.
# Input: name of a file defining perms pa, pb, pc (images of sigma_1..sigma_3) on [1..mu].
# Link at infinity: torus knot T(3,4); knot group <x,y | x^3 = y^4> -> B_4, x = s1 s2 s3 s1, y = s1 s2 s3, fibre h = Delta^2 = x^3.
# Base sheets = orbits of <Delta^2>; genus of the filled base and exceptional fibres (cone lifts + missing fillings).
SizeScreen([4000,24]);;
Read(pfile);;
mu := Length(MovedPoints(Group(pa,pb,pc)));; Om := [1..mu];;
if not IsTransitive(Group(pa,pb,pc), Om) then Print("not transitive\n"); fi;
y := pa*pb*pc;; x := y*pa;; D2 := y^4;;
if x^3 <> D2 then Print("x^3 <> y^4 ?!\n"); fi;
N := Order(D2);; base := Orbits(Group(D2), Om);; D := Length(base);;
ind := function(g) return PermList(List(base, o -> Position(base, First(base, b -> o[1]^g in b)))); end;;
xb := ind(x);; yb := ind(y);; sb := ind(pa);;
n3 := Length(Orbits(Group(xb), [1..D]));; n4 := Length(Orbits(Group(yb), [1..D]));; tb := Length(Orbits(Group(sb), [1..D]));;
chi := n3 + n4 - D + tb;; genus := (2 - chi)/2;;
exc := [];;
for o in Orbits(Group(xb), [1..D]) do if Length(o) = 1 then Add(exc, 3); fi; od;
for o in Orbits(Group(yb), [1..D]) do if Length(o) = 1 then Add(exc, 4); elif Length(o) = 2 then Add(exc, 2); fi; od;
# missing fillings: peripheral orbits of <sigma, lambda_K> with sigma moving the sheet; lambda_K = Delta^2 sigma^-12
lam := D2 * pa^-12;;
nmiss := 0;; missexc := [];;
for o in Orbits(Group(pa, lam), Om) do
  if o[1]^pa = o[1] then continue; fi;
  nmiss := nmiss + 1;
  cf := Order(RestrictedPerm(D2, o)); cl := Order(RestrictedPerm(lam, o));
  ordr := cf * cl * 12 / Length(o);
  if ordr <> 1 then Add(missexc, ordr); fi;
od;
Print(pfile, ": mu=", mu, " N=|Delta^2|=", N, " base sheets D=", D, " n3=", n3, " n4=", n4, " boundary tori(base)=", tb, " genus of filled base=", genus, " cone exceptional fibres=", exc, " missing tori=", nmiss, " missing-filling exceptional orders=", missexc, "  S3 possible only if genus=0 and #exceptional<=2: ", genus = 0 and Length(exc) + Length(missexc) <= 2, "\n");

# places at infinity of each missing component: Gamma = <a, c, b a^2 b> orbits on non-fixed sheets, each split into <sigma, lambda_K>-orbits
Gam := Group(pa, pc, pb*pa^2*pb);;
plist := [];;
for O in Orbits(Gam, Om) do if O[1]^pa = O[1] then continue; fi; Add(plist, Length(Orbits(Group(pa, lam), O))); od;
Print(pfile, ": missing components (Gamma-orbits of moved sheets): ", Length(plist), ", places at infinity per component: ", plist, "  (T3 requires all ones)\n");
QUIT;
