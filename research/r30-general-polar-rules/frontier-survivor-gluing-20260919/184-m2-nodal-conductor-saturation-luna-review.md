# Independent Luna Max review: nodal conductor saturation

Reviewed against main@9611b950f99d3728d0e0bca5bf9e9c6126aac55f.

Status: INDEPENDENT-PASS-WITH-SCOPE.

Note SHA256:
acfc055db1b12d15be39d36696af6cb5843fb3ba1331acd7322abd6cb0255937

Conditional on the imported companion-scheme theorem, the count is correct:
the 2 delta node preimages yield at least f(2 delta-1)+1 distinct endpoint
points, matching the exact conductor-intersection length. All finite
ramification is therefore over node preimages, the companion scheme is
reduced with exactly that support, and the g>1,f>1 case is excluded using
normalizer smoothness over ordinary nodes.

The companion must remain the one for the individual equation of D; replacing
it by a full multi-component conductor introduces off-diagonal terms. First
unsupported bridge: the imported companion-scheme identity itself.
Downstream global incompatibility and JC2 closure remain open.
