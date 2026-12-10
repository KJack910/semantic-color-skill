# SCS 2.0 RC3 — Architecture and Accessibility

Two alternative distributions; do not activate both. Standalone is self-contained. Modular has the same normative core and loads default-profile.md when inherited roles remain, and audit.md when needed. The modular loading policy and offline evaluation placement differ; textual correspondence is not behavioral equivalence. No runtime script or external inference is required. Host reference reads may add operations and context. Counts include entire selected files, not host overhead or tokenizer measurements.

## Changes from RC2
- Historical anchors retained privately outside the active skill. Not independent data. The default profile retains palette, IDs and membership contracts. Its tie/context rules now distinguish a reported favorable comparison from a raw reported value; orange with improvement enabled is a provisional rule, not an additional user-approved anchor.
- Optional non-color accessibility uses tagged plus textual legend, or native with supported labels/sidecar if requested. No contrast or accessibility certification. No automatic palette substitution.
- Optional offline validator consolidates earlier compact-audit encoding ideas and checks tagged syntax, exact source, audit schema, status/role consistency and relation indices. Audit accepts Unicode IDs; tagged uses ASCII. Local overrides in audit now record interpreted primary membership separately. No semantic validation, no actual rendering checks, no detection of protected markup without explicit semantic metadata, no guarantee of maximal runs. The validator accepts separately supplied source and optional ID list; strip legend/notices before supplying the tagged body. It does not authenticate reference provenance.

## Run
```sh
python -m unittest -v test_validate
python validate.py tagged source.txt tagged.txt --ids ids.json
python validate.py audit source.txt audit.json --ids ids.json
```
UTF-8 input; no normalization or newline conversion. IDs JSON is an optional array of strings. Validator is not part of either activation package.

## Review priorities
1. Confirm the default distinction between reported measurement, favorable change, and proposed intervention. Test that the rule is not applied to custom profiles, including mixed profiles.
2. Check native vs tagged/audit fallback on actual hosts, including explicit plain and reserved tag literals.
3. Compare standalone vs modular with identical profiles and settings, record loaded references and real usage. Try missing references. Verify output without relying on color, and inspect contrast on real backgrounds.
4. Review unseen cases independently; freeze predictions before inspecting references. Reuse RC1 release criteria with newly collected evidence; no validated release claim.

25 validator unit tests are included. Historical laboratory tests are archived privately. No independent model inference, token count or actual accessibility evaluation. See ../../docs/checks.json.
