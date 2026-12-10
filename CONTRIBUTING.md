# Contributing / Contribuire

[English home](README.md) · [Italiano](README.it.md)

English or Italian reports and pull requests from everyone are welcome from authorized public launch, after privacy adoption. Use the issue forms rather than mixing unrelated findings. Search existing issues first; attach minimal, synthetic reproductions whenever possible. Do not include personal data, API keys, confidential prompts or identifying screenshots. Redact without silently changing the tested text; if redaction changes a test, rerun a synthetic equivalent and disclose it.

## Report workflow

1. Pick rendering, semantic, accessibility, adapter or research form. Include exact version, environment, case/role, expectation and observed result. Mark missing raw evidence as unknown, not pass.
2. Maintainers classify: `needs-reproduction`, `confirmed`, `blocked`, `enhancement`, or `invalid-evidence` (proposed labels; configure on GitHub). Distinguish model, transport, renderer, protocol and tooling. Acknowledgment is not confirmation.
3. Reproduce in a separate environment where useful. Record observation JSON and evidence provenance; retain failures. For matrix imports, review privacy, schema and duplicate conflicts before committing.
4. Link PRs to issues; include before/after reproduction, new regression tests, local check output, impact on semantic contracts, performance evidence if relevant, and both-language README changes when applicable. Do not change the frozen skill just to fit a test reference.
5. Close after documented resolution or explained non-reproducibility; reopen on new evidence. Avoid treating votes as measurements.

Keep raw runs and private observations in ignored `local/`. Public evidence should be minimized and shared with necessary permissions. Do not submit copyrighted third-party material without permission; license terms must be approved before accepting public code contributions.

## Italiano

Dal lancio pubblico autorizzato, cerca issue esistenti, scegli il modulo corretto e fornisci versione, ambiente, caso, atteso, osservato ed evidenze riproducibili. Distingui generazione/trasporto/rendering. Non condividere dati privati. Collega ogni PR alla issue, aggiungi test e aggiorna entrambi i README se necessario. I risultati non osservati restano tali. Prima di accettare contributi pubblici occorre approvare la licenza.

## Contribution rights (C+)

Read [LICENSING.md](LICENSING.md), [CLA.md](CLA.md) and [GOVERNANCE.md](GOVERNANCE.md). Technical issues and PR submissions are welcome from authorized launch; no binding CLA for ordinary reports. Do not submit any commercial requests in public; contact the designated commercial address privately. Public technical reports must contain only minimized synthetic evidence. Substantive patches and incorporation of protected evidence require verified rights; no substantive external merge until the CLA/permission process is approved. A PR submission or sign-off does not itself grant commercial relicensing rights. The proposed CLA contemplates alternative commercial licensing while contributors retain ownership; it is not operative. Never enable auto-merge or merge an external substantive contribution until the applicable inbound permissions and technical review are documented.

Italiano: l'apertura di issue e PR non richiede un CLA; non equivale a concessione di diritti di rilicenziamento commerciale. Per integrare contributi tutelabili servono permessi verificati; nessun merge sostanziale prima della procedura approvata. Le richieste commerciali vanno indirizzate esclusivamente al recapito privato confermato.
