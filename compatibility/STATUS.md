# Compatibility status / Stato compatibilità

## Limited standalone text demonstration (8 December 2026)

Three user-submitted single-response batch reports, not independently captured host traces. The same RC4 standalone text and five scripted steps were supplied to ChatGPT, Claude and Gemini. Model versions/settings and actual installation were not independently observed. No screenshots were provided.

| Environment | Audit | Tagged + syntax protection | Native request | Scope export |
|---|---|---|---|---|
| ChatGPT | 3/3 expected spans; extra terminal LF | 66/66 character labels | Tagged fallback with notice | Expected colors; simulated |
| Claude | 3/3 expected spans; exact source | 66/66 character labels | Tagged fallback with notice | Expected colors; simulated |
| Gemini | 3/3 expected spans; exact source | 63/66 character labels | Tagged fallback; disclosure in report only | Expected colors; simulated |

The annotation reference was derived after the runs from the protocol and whole-target rules; it was not preregistered. Treat a terminal file LF as a delimiter for the main fidelity score; an alternative interpretation is recorded in [validation](../docs/validation.md). All six Tagged bodies reconstructed the intended source and left protected syntax unmarked. Gemini omitted a space and two terminal punctuation characters from task markup. This is a limited functional demonstration, not population-level accuracy, installed-skill verification or observed native color support. Scope was simulated within each batch; real inter-turn expiry and modular retrieval remain untested. ZIP readability and hashing varied by host; do not assume direct archive ingestion.

## RC5 host-profile smoke observations (14 December 2026)

Qualitative, user-supplied screenshots/text and reported follow-up outcomes, not independent browser traces. See PRs [#2](https://github.com/KJack910/semantic-color-skill/pull/2), [#3](https://github.com/KJack910/semantic-color-skill/pull/3), and [#5](https://github.com/KJack910/semantic-color-skill/pull/5), and issue [#4](https://github.com/KJack910/semantic-color-skill/issues/4). These observations did not populate the separate rendering matrix.

- Gemini Web: the inline TeX workaround with small, textsf and allowbreak visually improved prose wrapping and typography. Dedicated preset first activation produced the expected markup; ordinary generated prose returned to color after the exact-source gate. Exact-source fallback was reported successful after a prior visible code-operator alteration.
- ChatGPT: user reported successful genuine native foreground capability probe and dedicated preset first activation. The exact-source fixture used Tagged as intended; the submitted clickable link had an added tracking query parameter. A literal fenced Markdown control and subsequent native restoration were reported successful. The responsible layer is unknown; no claim that clickable links or clipboard bytes are preserved exactly. Preserve the original emitted URL, and use a literal source representation or Audit on request when raw Markdown fidelity is required.
- The user reported successful Plain override, restoration and experimental permission revocation in the Gemini tests. These are limited behavioral observations, not guaranteed cross-session scope handling. No independent exact RGB, computed typography, clipboard byte comparison, streaming, accessibility, broad model/version coverage or modular loading validation. No semantic population accuracy or native Gemini claim.

- Claude Web follow-up (unreleased preset candidate): native capability probe returned an explicit unavailable notice. Six short TeX expressions visibly rendered in the intended hues; an initial long expression displayed literal break markup and overflowed. Subsequent calibrated grouped expressions, independent expressions and mixed-role test all visually wrapped without literal break commands. User reported a successful SCS generated-prose test with explicit experimental instructions; the dedicated automatic preset, exact-source fallback and restoration remain pending. These screenshots do not prove exact emitted markup, RGB, copy fidelity or all viewport widths.

RC5 promotion is a research-preview integration of the tested presentation paths, not a stable or universal compatibility certification. RC4 is archived unchanged and the RC4 pilot remains historical.

## Separate rendering laboratory

The 288-cell rendering matrix remains untested. No actual foreground color, contrast, native markup, accessibility, HTML, ANSI or LaTeX-rendering compatibility is certified. DeepSeek, local clients and terminals are untested; Hermes is a separate prototype with component checks only.

[Minimal host smoke protocol](HOST-SMOKE.md) · [Planned matrix JSON](observations/matrix-empty.json) · [CSV](observations/matrix-empty.csv) · [Environment plan](observations/environments.json).

UNTESTED = no observations. INCOMPLETE = missing evidence/coverage. ISSUES_OBSERVED = failure or partial observation. FIXTURE_SUITE_PASS = configured repetition/coverage threshold passed for the exact environment; not a universal or release claim. Non-color and limited-palette methods must not be reported as arbitrary foreground-color support.

Italiano: dimostrazione testuale standalone limitata su tre piattaforme, in risposta batch unica per piattaforma. Audit e Tagged hanno prodotto risultati utilizzabili con le riserve indicate. Nessuna prova del rendering cromatico nativo, dell'installazione, dei riferimenti modulari o della persistenza tra turni reali. La matrice del laboratorio di rendering rimane non eseguita.
