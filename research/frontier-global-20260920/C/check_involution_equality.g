CheckControl := function(label, omega, a, b, c)
  local g, aa, bb, cc, v, pure, fold, euler;
  g := Group(a,b,c);
  aa := Filtered(omega, x -> x^a=x);
  bb := Filtered(omega, x -> x^b=x);
  cc := Filtered(omega, x -> x^c=x);
  v := Difference(omega,Union(aa,bb));
  pure := NormalClosure(g,Subgroup(g,[a^2,b^2,c^2]));
  fold := NormalClosure(g,Subgroup(g,[a*c^-1]));
  euler := Length(omega)-3*Length(aa)
    +2*Length(Intersection(aa,bb))+Length(Intersection(aa,cc));
  Print(label,": braid=",a*b*a=b*a*b and b*c*b=c*b*c and a*c=c*a,
    " transitive=",IsTransitive(g,omega)," group_order=",Size(g),
    " fixed=",List([aa,bb,cc],Length),
    " intersections=",List([Intersection(aa,bb),Intersection(bb,cc),
      Intersection(aa,cc)],Length)," euler=",euler,
    " pure_orbits=",List(Orbits(pure,omega),Length),
    " fold_orbits=",List(Orbits(fold,omega),Length),"\n");
end;
CheckControl("three_sheet",[1..3],(1,2),(2,3),(1,2));
CheckControl("nine_sheet",[1..9],(4,7,5,8,6,9),(1,7,2,8,3,9),(4,7,5,8,6,9));
QUIT;

