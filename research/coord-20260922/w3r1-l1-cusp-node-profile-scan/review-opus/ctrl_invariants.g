inv := function(G) return [AbelianInvariants(G), List([2..5], n->Length(LowIndexSubgroupsFpGroup(G, n))),
  List([3,4,5], n->Length(GQuotients(G, SymmetricGroup(n))))]; end;;
