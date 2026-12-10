# Feedback and evidence workflow / Flusso di feedback

[English home](../README.md) · [Italiano](../README.it.md)

At authorized public launch, after adoption of the privacy notice and actual intake process, Issues and PR submissions are open to everyone for reproducible reports, actionable proposals and patches. Discussions remain disabled initially. Settings must be verified by the repository owner. Commercial inquiries are private only. Auto-merge remains disabled; substantive external merges require documented inbound permissions and technical review, even though PR submission is open. No telemetry or automatic collection is part of the skill.

## Triage

1. Assign an area and `needs-reproduction`. Confirm that public evidence is sanitized.
2. Reproduce using the exact skill/host versions and settings; identify whether the problem is in semantics, generation, transport, rendering, protocol, or tooling. Unknowns remain unknown.
3. Mark `confirmed` only with reproducible evidence; `blocked` if missing host/reference access; `invalid-evidence` if a submission cannot support the claim. Use `enhancement` for proposed changes.
4. Review the export, assign an issue-linked evidence ID, retain failures, and aggregate only reviewed observations. Store public, synthetic evidence under `compatibility/observations/reviewed/` (create as needed); raw private evidence stays outside the repository. Record the test date and version.
5. Link regression cases and PRs. Before closing, document what was fixed and what remains uncertain.

The proposed label list is in [labels.json](../.github/labels.json); it is configuration data, not an installed label set. Configure labels manually or via the GitHub CLI after the repository exists.

## Privacy triage / Minimizzazione

Do not copy raw reports, private messages or identifying attachments into Git or AI services. If personal information appears, limit access, remove or redact where possible and request a synthetic replacement. Closing or locking a thread is not deletion. Keep private correspondence, data-rights and incident registers outside Git. Review closed noncontractual correspondence within 12 months; assess contractual/security retention annually. Route rights requests and suspected breaches to the controller using the privacy notice. No substantive external merge without documented rights. These operating procedures must be implemented before public feedback channels are enabled.

## Feedback quality signals

Track number of distinct environments and observed fixture coverage, confirmed issues by area, unresolved reports, reproducible regressions and accepted reference reviews. Count duplicate reports separately from independent evidence; do not treat issue votes or popularity as accuracy. Publish aggregate results only after review.

## Italiano

Le issue raccolgono problemi riproducibili; le Discussions, se attivate, raccolgono idee e domande. Ogni osservazione deve indicare versione, ambiente, test, esito ed evidenza. I manutentori distinguono i difetti confermati dalle ipotesi e conservano i fallimenti. Nessuna telemetria è integrata.
