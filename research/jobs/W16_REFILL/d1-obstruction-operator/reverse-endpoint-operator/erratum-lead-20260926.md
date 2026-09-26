# Erratum — reverse-endpoint support cut withdrawn

26 September 2026. Consumer: `W16_INTEGRALITY`.

The claim in `continuation-luna-support-cut-20260926/result.md` that complete support forces `z=W_t(s,0)=0` because `w>=3` is withdrawn. Under the strict-array convention, `W=Q^h-lambda*P^k=t^w G(s,t^{-1})` with `G(s,z)=sum_{i=0}^w G_i(s)z^i`; in ordinary powers, `W=sum_i G_i(s)t^{w-i}`. Hence `W(s,0)=G_w` and `W_t(s,0)=G_{w-1}`. The degree cutoff at the high-`t` end does not force this low coefficient to vanish.

The later divisibility argument `r'|g^(h-1)` and `r'|f^(k-1)` depends on that unsupported vanishing, so the claimed exclusion of the coprime and shared-simple-root strata is not established and must not be used. A separate derivation forcing `G_{w-1}=0` from the full same-pair power, Jacobian, and membership system would be needed before any repair.

The earlier endpoint packet `continuation-luna-20260926/result.md` remains intact: endpoint and membership lifts alone do not guarantee the required high-degree power cutoff; its exact degree-16 control falsifies an automatic-lift claim but is not a full Keller pair. Next discriminator: derive a valid low-coefficient constraint from the complete same-pair rows, retaining both root strata and `kappa!=0`. No theorem or parent status is promoted here.
