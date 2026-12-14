# Semantic Color Skill (SCS)

**English** · [Italiano](README.it.md)

![Semantic Color Skill — multicolor ASCII spiral](assets/brand/readme-en.png)

**Programmable semantic annotation for large language models.**  
Public research preview — **2.0.0-rc.5** (SCS 2.0 RC5). Experimental; not independently validated.

Founding creator and lead maintainer: **Leandro Esposito** ([KJack910](https://github.com/KJack910)).

SCS is a prompt-based skill that asks the answering model to classify portions of its response according to user-defined semantic contracts and represent the resulting annotations with colors or portable text markers. It separates meaning, category membership, precedence, visibility and rendering. The aim is to make information easier to navigate without a mandatory second model, inference call or runtime dependency.

## Why SCS?

A response can contain definitions, findings, uncertainty, limitations and proposed work in the same paragraph. Conventional formatting highlights text, but does not define what the highlights mean. SCS lets the user specify the meaning, granularity, colors and conflict rules. Its built-in research profile is an example, not a required ontology.

| Role | Example of intended use | Default color |
|---|---|---|
| Concept | Definition or principle | `#60A5FA` |
| Evidence (`observation`) | Reported or supported result | `#4ADE80` |
| Hypothesis | Unverified explanation or forecast | `#FACC15` |
| Limitation | Risk, error or missing evidence | `#F87171` |
| Action | Task or check | `#C4B5FD` |
| Improvement | Favorable change against a baseline or concrete optimization | `#FB923C` |
| Neutral | No winning role; displayed in host foreground | `#9CA3AF` (legend) |

## Quick start

1. Choose one RC5 edition: [ChatGPT Standalone](skills/rc5/chatgpt/semantic-color/SKILL.md), [Gemini Web Standalone](skills/rc5/gemini-web/semantic-color/SKILL.md), [Claude Web Standalone](skills/rc5/claude/semantic-color/SKILL.md), [general Standalone](SKILL.md), or [Modular](skills/modular/semantic-color/SKILL.md). Read its [distribution notice](SKILL-NOTICE.md). Load it into your client's supported skill/instruction mechanism, or paste its text into a new conversation and explicitly ask to apply SCS. A file upload alone does not establish activation.
2. Ask: `Apply SCS for this chat. Explain the difference between correlation and causation using the default profile.`
3. If colors are not supported or known, use Tagged: `Use Tagged mode, with the original wording preserved.`
4. See [host setup and smoke test](compatibility/HOST-SMOKE.md), then try [custom profiles and examples](docs/examples.md). You do not need a script, API key or separate model to use the standalone skill.

Use **one** distribution at a time: [Standalone](SKILL.md) contains all instructions; [Modular](skills/modular/semantic-color/SKILL.md) needs an environment that can retrieve its reference files. Their shared text has been checked; their behavioral equivalence is unproven.

### RC5 — host rendering (research preview)

RC5 is now the primary research preview. The exact frozen [RC4 standalone](skills/rc4/standalone/semantic-color/SKILL.md) and [RC4 modular](skills/rc4/modular/semantic-color/SKILL.md) remain available for historical comparison. Choose **one** RC5 distribution: [Gemini Web Standalone](skills/rc5/gemini-web/semantic-color/SKILL.md) for a fresh Gemini Web conversation, [ChatGPT Standalone](skills/rc5/chatgpt/semantic-color/SKILL.md) for a native styling preference, [Claude Web Standalone](skills/rc5/claude/semantic-color/SKILL.md) for the experimental shared Inline TeX method, [general Standalone](skills/rc5/standalone/semantic-color/SKILL.md) for portable host selection, or [Modular](skills/rc5/modular/semantic-color/SKILL.md) when reference loading is supported. Ask `Apply SCS for this chat.` The Gemini Web edition embeds the intended presentation target and attempts inline TeX on the first substantive answer, without requiring the model to identify its client or a second opt-in. The ChatGPT edition requests genuine inline foreground colors on first activation when the current environment supports them; otherwise it falls back, without substituting TeX. User-reported native capability and first-activation tests are positive in the tested ChatGPT session; they are not independent certification. The general editions prefer verified native support or conservative fallback when the host is unknown. Exact-source annotation uses reliable lossless native rendering or the portable fallback, not experimental TeX; newly composed prose retains the eligible Gemini or Claude preset. Claude's calibrated direct rendering probes passed visually and a user reported successful SCS generation with explicit experimental instructions; the dedicated automatic preset remains under regression validation. Explicit modes, revocation and failure fallback remain available. The Gemini and Claude workarounds are experimental, not genuine native foreground support. Exact copy, RGB, streaming and independent portability remain unverified. See [host tests](compatibility/HOST-SMOKE.md). For exact raw Markdown, use a literal source representation when requested: a clickable-link export was observed to add a tracking parameter, while the literal Markdown control was reported successful.

### Experimental compatibility

A historical RC4 standalone text batch on ChatGPT, Claude and Gemini exercised Audit, Tagged and fallback. All six Tagged outputs reconstructed the source; small boundary and newline discrepancies remain. That historical batch did not verify native foreground colors, installed skills, real multi-turn expiry or modular loading. Later RC5 qualitative host observations are reported separately. See [observed results and limits](compatibility/STATUS.md).

### Example (illustrative, not a measured model output)

```text
[[role:observation]]The log reports 82% accuracy.[[/role]] [[role:hypothesis]]The result may not generalize.[[/role]] [[role:action]]Evaluate on an independent dataset.[[/role]]
```

A compatible native renderer can display these spans in the configured colors. GitHub Markdown does not serve as proof of that rendering; the example deliberately uses the portable syntax.

## Architecture

```mermaid
flowchart LR
    A[User semantic profile] --> B[Answering LLM + SCS]
    B --> C[Semantic annotation]
    C --> D[Native if supported]
    C --> G[Gemini / Claude Web experimental profiles]
    C --> E[Tagged / Audit / Plain]
    E -. optional .-> F[Deterministic adapter]
```

SCS provides natural-language semantic contracts, three-valued membership and composition, explicit precedence, overlap resolution, scoped edits, optional display filters and protected syntax. Native formatting depends on the client; Tagged and Audit preserve semantic information when compatible. Plain preserves the requested text/format without annotations. [Architecture](docs/architecture.md) · [Protocol](protocol/README.md).

## Test it and contribute evidence

| Goal | Start here |
|---|---|
| Report a rendering problem | [Rendering lab](compatibility/README.md) |
| Test classification or custom semantics | [Benchmarks](benchmarks/README.md) |
| Validate Tagged/Audit structure | [Structural validator](tests/structural/README.md) |
| Propose or review an adapter | [Adapter status](adapters/README.md) |
| Share a reproducible issue or patch | [Contributing](CONTRIBUTING.md) |
| Understand limitations and release gates | [Validation](docs/validation.md) · [Roadmap](docs/roadmap.md) |

The rendering lab contains 24 techniques × 12 structures (288 cases), an offline fixture selector, an aggregation tool and an extended palette test. The current semantic pilot contains 24 provisional cases, with 48 requests generated on demand across RC4 and a no-SCS control. Frozen RC4 distributions remain publicly archived in skills/rc4; other historical material is retained privately. The separate P03-WEB synthetic logic pilot recorded 21/24 control and 24/24 each RC3 and RC4-dev.1 on primary/status/protection; joint enabled-secondary scores were 19/24, 22/24 and 24/24. Three single-chat batches, not independent per-case runs; no causal claim. See [evidence and limitations](docs/validation.md). See [compatibility status](compatibility/STATUS.md) and [validation status](docs/validation.md).

Run the optional offline checks with Python 3.10+:

```sh
python scripts/check.py
```

The checks do not call a model or the network. A passing structural test is **not** evidence of semantic accuracy, actual rendering or accessibility.

## Current limitations

- A prompt cannot force an arbitrary host to render colored text. Host-specific support must be observed; fallback formats are not foreground-color successes.
- Natural-language contracts and precedence are instructions, not guaranteed model execution. Scope is limited to the context/configuration available to the model.
- The built-in palette has insufficient contrast for normal text on white in theoretical calculations. Use non-color access or request a different palette; do not silently recolor.
- Semantic accuracy, token savings, latency, cross-model portability and standalone/modular equivalence are not independently established.
- The Hermes CLI prototype is an optional external adapter under review, not part of this distribution.

## Community and release status

From the authorized public launch, use the repository's **Issues → New issue** forms for rendering observations, semantic regressions, accessibility, adapter bugs and research proposals. English and Italian are welcome. Never upload secrets, private conversations or identifying screenshots. See [security reporting](SECURITY.md).

[Feedback workflow](docs/feedback-workflow.md) · [Changelog](CHANGELOG.md) · [License status](docs/license-status.md) · [How to cite](CITATION.cff)

## Community access and commercial licensing (C+)

SCS uses a mixed-license model (effective on authorized public distribution): **CC BY-NC-SA 4.0 for the semantic core**, **GPL-3.0-only for independent software tools**, and **CC BY-SA 4.0 for independent documentation** as specified in the file map. Noncommercial use, adaptation and sharing of the core are permitted under the applicable license. Commercial permissions requiring additional rights may be negotiated with the confirmed rights holder. Lawful independent implementations and commercial use of separate GPL tools remain welcome. Generated responses are not automatically licensed as SCS. The core is source-available, not OSI open source.

Commercial inquiries: [KJack910@protonmail.com](mailto:KJack910@protonmail.com). Commercial requests are private only; never use public issues for them. The public preview welcomes Issues and pull requests from everyone after privacy procedures are adopted and launch settings verified. Discussions remain off initially. Submission is not acceptance: substantive merges require documented rights and technical review; auto-merge is off. See [feedback privacy](PRIVACY.md).

[Licensing map](LICENSING.md) · [Commercial permissions](COMMERCIAL.md) · [Governance](GOVERNANCE.md) · [Authors](AUTHORS.md) · [Provenance](PROVENANCE.md) · [Contribution rights](CLA.md)

**Release scope:** experimental research preview, not a certified stable release. The C+ grants apply upon authorized public distribution of this snapshot. No public release is authorized by private circulation alone.
