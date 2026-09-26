# Case 1: Broughton u = x + x^2*y over C. Exact genus/puncture/atypical analysis.
print("=== Case 1: Broughton u = x + x^2*y ===")
R.<x,y> = QQ[]
u = x + x^2*y
ux, uy = u.derivative(x), u.derivative(y)
print("u_x =", ux, "u_y =", uy)
crit = R.ideal(ux, uy)
print("finite critical locus dim (-1 = empty):", crit.dimension())
print("=> no finite critical values. Any atypical value must come from infinity.")

print()
print("-- Generic fiber via explicit isomorphism --")
print("For any c: x + x^2 y = c with x != 0  <=>  y = (c-x)/x^2.")
print("Map x |-> (x,(c-x)/x^2) is an isomorphism A^1\\{0} -> {u=c} (x is literally the")
print("x-coordinate, so it's injective; it's also surjective onto the whole affine fiber")
print("since x=0 forces 0=c, impossible unless c=0). Valid for ALL c != 0.")
print("Hence for c!=0: affine fiber = A^1\\{0} = C^*.  Compact genus 0, punctures = 2.")
print()

print("-- c = 0 fiber --")
print("u = x + x^2 y = x(1+xy) = 0  => two components: {x=0} and {1+xy=0}.")
print("Component x=0: full affine line A^1_y. genus 0, 1 puncture (y=infinity).")
print("Component 1+xy=0 (hyperbola xy=-1): isomorphic to C^*. genus 0, 2 punctures.")
print("Intersection of the two components: x=0 AND xy=-1 => 0=-1, empty. Disjoint union.")
print()

print("-- Euler characteristics (chi(C)=1, chi(C^*)=0, chi(pt)=1) --")
chi_gen = 0   # C^*
chi_x0  = 1   # A^1
chi_hyp = 0   # C^*
chi_c0 = chi_x0 + chi_hyp - 0  # disjoint, no shared points
print("chi(generic fiber) =", chi_gen)
print("chi(fiber at c=0)  =", chi_c0, " (= chi(x=0 line) + chi(hyperbola), disjoint)")
print("jump Delta_chi(0) = chi(F_0) - chi(F_gen) =", chi_c0-chi_gen)
print()
print("-- Suzuki formula check: chi(C^2)=1 = chi(F_gen)*(chi(C)-|Atyp|) + sum_{Atyp} chi(F_c)")
Atyp=[0]
lhs = chi_gen*(1-len(Atyp)) + sum([chi_c0])
print("RHS =", lhs, " vs chi(C^2)=1  -> match:", lhs==1)
print()
print("GENUS DROP: generic compact genus 0 -> at c=0 compact genus still 0 for both")
print("components (no genus drop here; this is a REDUCIBILITY / puncture-count jump,")
print("not a genus drop). Recorded as the baseline 'no genus available to drop' control.")
