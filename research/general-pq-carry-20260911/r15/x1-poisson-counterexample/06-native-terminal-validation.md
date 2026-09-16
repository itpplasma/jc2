# Native terminal validation and controls
future pair must additionally be expanded into Q[x,y], verified to have
globally constant Jacobian, and evaluated at both collision points before any
counterexample status is assigned.
No `{F,G}=1` pair was found in the bounded systems submitted in this packet,
so no JC2 counterexample is claimed. The independent native checker verifies
the decoder that would be used immediately if a pair appears:

    D=1+x^n y,
    q=xD,
    w=D^n,
    r=(D^n-1)/x^n.

It checks the literal relation
`q^n r=w(w-1)`, the three generator Jacobian identities, and for even n the
collision

    (x,y)=(1,0),(-1,-2) -> (q,w,r)=(1,1,0).

The checker is exact SymPy arithmetic and uses no rational source map. A
future pair must additionally be expanded into Q[x,y], verified to have
globally constant Jacobian, and evaluated at both collision points before any
counterexample status is assigned.

The X2 rational degree-three model remains a hostile control: its collision
and constant rational Jacobian do not satisfy native polynomiality. The known
polynomialized pair is also rejected because its Jacobian is nonconstant.
