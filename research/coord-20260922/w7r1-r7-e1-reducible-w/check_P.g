# Oracle for Lemma P (group part of Theorem P) and the mu = 6 survivor datum.
# Run: timeout 120 gap -q check_P.g
# (1) For every transitive G of degree 2..8, every class rep a with exactly one
#     nontrivial cycle, every class rep b != 1 with a fixed point:
#     A = <<a>>_G, B = <<b>>_G. Violation := [A,B] = 1 and <A,B> transitive.
#     Lemma P predicts 0 violations.
# (2) Negative control: drop "b has a fixed point" -> violations must appear.
# (3) Survivor datum mu = 6: a,a' transpositions (braid relation, S_3 on {1,2,3}),
#     Gamma_1 meridian conjugates b1,b2 (disjoint, commuting: the node), b3.
SingleCycle := p -> p <> () and Number(CycleLengths(p, [1..LargestMovedPoint(p)]), x -> x > 1) = 1;
viol := 0; viol_nofix := 0; tested := 0; ngroups := 0;
for n in [2..8] do
  for k in [1..NrTransitiveGroups(n)] do
    G := TransitiveGroup(n, k); ngroups := ngroups + 1;
    reps := List(ConjugacyClasses(G), Representative);
    As := Filtered(reps, SingleCycle);
    Bs := Filtered(reps, p -> p <> ());
    for a in As do
      A := NormalClosure(G, Subgroup(G, [a]));
      for b in Bs do
        B := NormalClosure(G, Subgroup(G, [b]));
        if ForAll(GeneratorsOfGroup(A), x -> ForAll(GeneratorsOfGroup(B), y -> x*y = y*x))
           and IsTransitive(ClosureGroup(A, B), [1..n]) then
          if NrMovedPoints(b) < n then viol := viol + 1;
          else viol_nofix := viol_nofix + 1; fi;
        fi;
        if NrMovedPoints(b) < n then tested := tested + 1; fi;
      od;
    od;
  od;
od;
Print("groups=", ngroups, " tested(a,b with fixed pt)=", tested,
      " violations=", viol, " control(no fixed pt) hits=", viol_nofix, "\n");
# (3) survivor datum, mu = 6
a := (1,2); a2 := (2,3); b1 := (4,5); b2 := (1,6); b3 := (3,4);
G := Group(a, a2, b1, b2, b3);
Print("S3 local: ", Size(Group(a,a2)) = 6, " braid rel h=1: ", a*a2*a = a2*a*a2,
      " h=4: ", (a*a2)^4*a = (a2*a)^4*a2, "\n");
Print("node pair disjoint+commuting: ", Intersection(MovedPoints(b1), MovedPoints(b2)) = [],
      " b's conjugate in G: ", IsConjugate(G, b1, b2) and IsConjugate(G, b1, b3),
      " a,a2 conj: ", IsConjugate(G, a, a2), "\n");
Print("G transitive: ", IsTransitive(G, [1..6]), " |G|=", Size(G),
      " [<<a>>,<<b>>]=1: ", IsAbelian(Group(Concatenation(
        GeneratorsOfGroup(NormalClosure(G, Subgroup(G,[a]))),
        GeneratorsOfGroup(NormalClosure(G, Subgroup(G,[b1])))))), "\n");
# minimal number of b-conjugates: orbit count of <a,a2,b1,b2> for all conj b1,b2
cl := AsList(ConjugacyClass(SymmetricGroup(6), (1,2)));
two := Number(Cartesian(cl, cl), p -> IsTransitive(Group(a, a2, p[1], p[2]), [1..6]));
Print("transitive with only two transposition b-conjugates: ", two, "\n");
QUIT;
