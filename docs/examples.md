# Examples / Esempi

[English home](../README.md) · [Italiano](../README.it.md)

These are hand-authored examples, not model test results. First load and explicitly activate one distribution.

## Default profile

`Apply SCS in Tagged mode. Explain the following reported measurements and distinguish uncertainty from an optimization proposal.`

```text
[[role:observation]]The log records 120 ms latency.[[/role]] [[role:improvement]]The new run reduced latency from 120 to 80 ms.[[/role]] [[role:hypothesis]]A cache might explain the reduction.[[/role]] [[role:action]]Repeat the measurement.[[/role]]
```

## Custom replacement profile

```text
For this response, replace all inherited categories with:
- alloy (label: Alloy; color #2468D3): named metallic alloys, not pure elements; target: material name.
- process (label: Process; color #B54708): manufacturing operation names; target: operation name.
Use Tagged mode. Annotate exactly: Bronze is cast; copper is rolled.
```

Illustrative expected body: `[[role:alloy]]Bronze[[/role]] is [[role:process]]cast[[/role]]; copper is [[role:process]]rolled[[/role]].`

## Personalizzazione in italiano

```text
Solo per questa risposta, sostituisci tutte le categorie con:
- permission, #236F52: permessi espliciti, non obblighi.
- duty, #8B35B1: obblighi espliciti, non semplici possibilità.
Bersaglio: proposizione qualificata completa. Usa Tagged.
Annota esattamente: Puoi leggere il rapporto. Devi firmarlo.
```

Expected / atteso: `[[role:permission]]Puoi leggere il rapporto.[[/role]] [[role:duty]]Devi firmarlo.[[/role]]`

Try a palette-only change; labels should remain stable. Try non-color access: ask for Tagged plus textual ID-to-label legend. Report deviations using a semantic or rendering issue. No example is an independent holdout.
