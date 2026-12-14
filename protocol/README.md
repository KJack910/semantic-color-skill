# Representation protocol (RC5; inherited RC4 Tagged/Audit formats)

[English home](../README.md) · [Italiano](../README.it.md)

The authoritative definitions are in [section 5 of SKILL.md](../SKILL.md#5-representation). RC5 adds host presentation selection and an exact-source fidelity gate without redefining the inherited Tagged/Audit structures. Do not treat this summary as a new protocol version.

- Tagged: `[[role:ID]]text[[/role]]`; ASCII ID `[A-Za-z0-9_.-]+`, nonempty, nonnested, nonoverlapping runs. Neutral and protected text unmarked. Strip inserted tags to reconstruct source exactly. Legend and notices are outside the body. Literal reserved markers or incompatible IDs require Audit, not escaping or renaming.
- Audit: source plus ordered, contiguous, nonempty segments (empty source allows zero); primary role, secondary roles, status, protected flag, short reason and optional metadata. Applied rendered color is null in Audit; hypothetical projection is distinct. Compact Audit is explicit opt-in and uses ordered rows; concatenation reconstructs source.
- Native: foreground spans only with known host capability. Plain: no annotations. Accessibility: textual labels/legend or span map on request; do not silently replace colors.

Illustrative standard Audit:

```json
{"source":"Check it.","segments":[{"text":"Check it.","primary_role":"action","secondary_roles":[],"status":"classified","protected":false,"reason":"Requested task","rendered_color":null}]}
```

Validate structure with [validate.py](../tests/structural/validate.py), not meaning. Adapters should preserve raw annotated output separately from presentation and treat content as untrusted. No terminal control injection, HTML execution or bypass of host sanitization.

## Italiano

Tagged conserva il testo mediante marcatori non annidati; Audit usa segmenti ordinati e metadati. I marcatori letterali incompatibili richiedono Audit. Il validatore controlla la struttura, non il significato. La specifica RC5 è normativa per la distribuzione principale; i formati Tagged/Audit ereditati da RC4 sono invariati.

## Licensing boundary

The normative text and expressive adaptations of the core are licensed under CC BY-NC-SA 4.0 upon authorized public distribution. This does not claim exclusive rights over functional interoperability or independent implementations. See [licensing](../LICENSING.md).
