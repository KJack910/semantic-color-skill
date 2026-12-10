# Optional rendering adapters

[English home](../README.md) · [Italiano](../README.it.md)

Adapters are presentation-only. They should consume already classified spans, preserve the original source and raw tags, apply a validated palette, respect protected content, never invoke another model and never bypass host safety. Streaming and persistent conversation state should be handled separately.

## Hermes CLI — candidate 0.1.1 (not distributed here)

A contributor-provided prototype converts Tagged spans to ANSI Truecolor with standard-library runtime code. Ten component tests were previously rerun successfully; real Hermes CLI integration and rendering were not verified. The prototype is excluded from this package until distribution rights and license are explicit and security/integration concerns are addressed: existing terminal controls, literal markers in code, raw Markdown, persistent output mutation, profile-wide streaming hold, palette synchronization and documentation. No installation instructions for unreviewed code are endorsed.

Other adapters (browser, local clients) are proposals only. Use the adapter issue form for reproducible designs or defects.

Italiano: il prototipo Hermes resta facoltativo e fuori da questa release per licenza e sicurezza. Nessun adapter è necessario alla skill; i futuri adapter devono conservare testo e annotazioni originali e non riclassificare.
