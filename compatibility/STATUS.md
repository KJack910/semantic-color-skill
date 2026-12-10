# Compatibility status / Stato compatibilità

## Limited standalone text demonstration (8 December 2026)

Three user-submitted single-response batch reports, not independently captured host traces. The same RC4 standalone text and five scripted steps were supplied to ChatGPT, Claude and Gemini. Model versions/settings and actual installation were not independently observed. No screenshots were provided.

| Environment | Audit | Tagged + syntax protection | Native request | Scope export |
|---|---|---|---|---|
| ChatGPT | 3/3 expected spans; extra terminal LF | 66/66 character labels | Tagged fallback with notice | Expected colors; simulated |
| Claude | 3/3 expected spans; exact source | 66/66 character labels | Tagged fallback with notice | Expected colors; simulated |
| Gemini | 3/3 expected spans; exact source | 63/66 character labels | Tagged fallback; disclosure in report only | Expected colors; simulated |

The annotation reference was derived after the runs from the protocol and whole-target rules; it was not preregistered. Treat a terminal file LF as a delimiter for the main fidelity score; an alternative interpretation is recorded in [validation](../docs/validation.md). All six Tagged bodies reconstructed the intended source and left protected syntax unmarked. Gemini omitted a space and two terminal punctuation characters from task markup. This is a limited functional demonstration, not population-level accuracy, installed-skill verification or observed native color support. Scope was simulated within each batch; real inter-turn expiry and modular retrieval remain untested. ZIP readability and hashing varied by host; do not assume direct archive ingestion.

## Separate rendering laboratory

The 288-cell rendering matrix remains untested. No actual foreground color, contrast, native markup, accessibility, HTML, ANSI or LaTeX-rendering compatibility is certified. DeepSeek, local clients and terminals are untested; Hermes is a separate prototype with component checks only.

[Minimal host smoke protocol](HOST-SMOKE.md) · [Planned matrix JSON](observations/matrix-empty.json) · [CSV](observations/matrix-empty.csv) · [Environment plan](observations/environments.json).

UNTESTED = no observations. INCOMPLETE = missing evidence/coverage. ISSUES_OBSERVED = failure or partial observation. FIXTURE_SUITE_PASS = configured repetition/coverage threshold passed for the exact environment; not a universal or release claim. Non-color and limited-palette methods must not be reported as arbitrary foreground-color support.

Italiano: dimostrazione testuale standalone limitata su tre piattaforme, in risposta batch unica per piattaforma. Audit e Tagged hanno prodotto risultati utilizzabili con le riserve indicate. Nessuna prova del rendering cromatico nativo, dell'installazione, dei riferimenti modulari o della persistenza tra turni reali. La matrice del laboratorio di rendering rimane non eseguita.
