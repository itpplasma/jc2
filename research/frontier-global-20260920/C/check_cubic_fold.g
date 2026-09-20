f:=FreeGroup("a","b","c");;
a:=f.1;; b:=f.2;; c:=f.3;;
g:=f/[a*b*a*(b*a*b)^-1,b*c*b*(c*b*c)^-1,a*c*(c*a)^-1,a^3,b^3,c^3];;
iso:=IsomorphismPermGroup(g);;
p:=Image(iso);;
a:=Image(iso,g.1);; b:=Image(iso,g.2);; c:=Image(iso,g.3);;
x:=c*a^-1;; z:=(b*x*b^-1)*x^-1;; q:=Group(x,z);;
if Size(p)<>648 or Size(q)<>27 or not IsNormal(p,q)
   or not IsNilpotentGroup(q) then Error("cubic fold certificate failed"); fi;
d:=DerivedSubgroup(q);;
if Size(d)<>3 or not IsSubgroup(Centre(q),d) then Error("class-two witness failed"); fi;
Print("image=",Size(p)," fold=",Size(q)," derived=",Size(d),"\n");
# Negative control: the nilpotence hypothesis cannot be removed.
s:=SymmetricGroup(3);; k:=Group((1,2));;
if Size(ClosureGroup(k,DerivedSubgroup(s)))<>Size(s)
   or Size(k)=Size(s) or IsNilpotentGroup(s) then Error("negative control failed"); fi;
Print("nilpotent fold and nonnilpotent negative control PASS\n");
QUIT;
