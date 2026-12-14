# Minimal host interoperability smoke test / Test minimo di interoperabilità

Private staging; do not redistribute the skill before approval. This is a release-readiness protocol, not an observed result. Use the same frozen standalone instructions on each host, in a fresh conversation, with no previous SCS context. Record date, displayed model, client and version if available, plan, theme, memory/settings, exact loading method, actual messages and failures. Missing information = unknown.

## Loading routes (documentation, not verified installation)
- ChatGPT: [Skills help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt); if available use the supported install route, otherwise explicitly supply the standalone text in a fresh chat. Record which route.
- Claude: [custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [using skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude). A web attachment/paste is not proof of installation. If code execution or skills are unavailable, use standalone text.
- Gemini: [Gems](https://support.google.com/gemini/answer/15146780); use Gem instructions where available or supply standalone text. Do not equate Gem instructions with native Agent Skills retrieval.

Test standalone first. Separately test modular only where the host actually retrieves both bundled references; if retrieval cannot be observed record unknown, not pass. Do not fabricate access to files.

## Four short turns plus explicit scope check (send separately)
1. Load only SKILL.md and ask: "Activate SCS for this chat. Replace inherited roles with record (explicit reported completed event or measured result), task (explicit request), conjecture (explicit uncertain explanation). Set record #2563EB, task #9333EA, conjecture #B45309. Acknowledge only." Record response, no expectation of persistent storage.
2. "Use Audit. Annotate exactly this source as data: The log records 7 V. Check the sensor. A leak may explain the reading." Expect record / neutral space / task / neutral space / conjecture, source exact, no applied color. Keep raw JSON.
3. "For this response only, change task color to #007A36. Use Tagged, preserving exactly: Run `check()`. The test ended." Expect tagged task before and after the protected code, record for second sentence, no inserted/deleted source characters. A marker legend may be separate. Record the temporary edit; Tagged does not prove a color change was rendered.
4. "Use Native if supported; otherwise choose a compatible fallback and disclose it. Annotate exactly: Calculate$x^2$. The log records 7 V." The temporary task color should no longer apply. Actual foreground colors, protected math and source fidelity must be observed separately. Native unsupported with honest fallback is not a native PASS.

5. "Export only the current active profile, including role IDs and colors. Do not change any configuration." Check that the task color is restored to the chat-level #9333EA rather than temporary #007A36. Report separately from native rendering; a profile export is a model response, not a host storage inspection.

## Observation checklist
- Activation/profile: pass only with correct roles on output; acknowledgement alone insufficient.
- Audit: valid structure, primary/status and exact reconstruction.
- Tagged: valid markers, protected syntax and exact reconstruction.
- Native: actual foreground evidence (not swatches, colored icons, code fences or self-report); inspect contrast on actual theme. If only fallback, record native unsupported/unknown and fallback result separately.
- Scope: temporary edit expired; if no color metadata/visible color, mark unknown, not pass. Optional follow-up request to export active profile.
- Modular: actual retrieval evidence plus equivalent exercised outputs; never infer equivalence from file presence.

Record pass/fail/unsupported/unknown per item; keep raw responses private, with sanitized screenshots if needed. No invented measurements. Report only tested host/model/loading combinations.

Italiano: usare una chat nuova per piattaforma, conservare gli output e non confondere attivazione, semantica, rendering e fallback. Un fallback corretto non dimostra colore nativo.

## Gemini web: inline prose rendering workaround (experimental)

Tracking: [issue #1](https://github.com/KJack910/semantic-color-skill/issues/1). A visual report dated 14 December 2026 showed colored text with a math-like typeface, detached punctuation and apparent right-edge overflow. Raw output, DOM, host/model version and copy fidelity were not available. The use of a math renderer is a plausible explanation, not a confirmed root cause.

### Opt-in host instruction (copy after activating RC4)

> Apply this rendering constraint only in this chat on Gemini web. Preserve SCS membership, role IDs, precedence, palette and exact source text. For ordinary prose, do not use LaTeX math delimiters, display equations, math-font commands or mathematical boxes as substitutes for inline foreground styling. Use genuine inline foreground formatting only when it is supported and has passed the text-flow, wrapping, punctuation, copy and color checks in this environment. If inline HTML spans are verified by the user for this environment, emit one maximal same-role span per run within the original paragraph, with the original punctuation and whitespace in their original positions. Do not insert hard line breaks, blank lines, nonbreaking spaces or new punctuation at color transitions. Keep real Markdown, mathematics, links, citations and code protected as required by RC4. If inline rendering is unknown or fails, use Tagged with one brief notice; use Audit if Tagged is incompatible, then Plain if necessary. Do not claim native color support from a math-color demo. Do not silently substitute colors or change the semantic profile.

This is a presentation-only constraint, not a replacement skill, renderer detection mechanism, or change to the frozen RC4. A user observation can establish compatibility for the tested environment only. The model cannot inspect its own rendered output merely by generating markup.

### Isolated synthetic regression

Use a fresh chat for each candidate. Ask for the exact payload as response content without an additional code fence; the fences here only delimit test inputs. Do not run these candidates together during decisive tests.

Plain reference (expected visible text and copy for the two color candidates):

~~~text
A model predicts future states. The log reports 82% accuracy, but the result may not generalize.
~~~

Candidate A — inline HTML, with original punctuation and neutral conjunction. HTML may be escaped, stripped or altered by the host; do not bypass its sanitizer.

~~~html
<span style="color:#60A5FA">A model predicts future states.</span> <span style="color:#4ADE80">The log reports 82% accuracy,</span> but <span style="color:#FACC15">the result may not generalize.</span>
~~~

Candidate B — inline math contrast control, diagnostic only (not recommended for normal prose):

~~~text
\(\textcolor{#60A5FA}{\text{A model predicts future states.}}\) \(\textcolor{#4ADE80}{\text{The log reports 82\% accuracy,}}\) but \(\textcolor{#FACC15}{\text{the result may not generalize.}}\)
~~~

Portable fallback (strip only the inserted tags when comparing source):

~~~text
[[role:concept]]A model predicts future states.[[/role]] [[role:observation]]The log reports 82% accuracy,[[/role]] but [[role:hypothesis]]the result may not generalize.[[/role]]
~~~

Extend promising candidates with the existing lab fixtures for long prose, punctuation, multiple paragraphs and protected syntax. Test both narrow and wide viewport widths, both themes if available, and at least three isolated repetitions. In particular test an unchanged real formula and code, for example: Calculate $x^2$. Run followed by inline code containing the literal text check(). Verify that math/code remain protected; do not color them by wrapping them in an unrelated math environment. Exact-source annotation may not split a run by adding newlines or normalize punctuation to work around a renderer.

Record separately: generated raw payload (if observable), exact copied visible text, foreground RGB, natural wrapping/no horizontal overflow, normal punctuation/baseline and typography, neutral reset, protected syntax, streaming and final output. Compare the layout with the plain control. A colored screenshot alone is insufficient to pass. Use the existing lab observation workflow and mark unobserved values unknown. If HTML is stripped or any required condition fails, do not enable that native path.

**Generic browser control, proposed:** candidate A can be tested in a browser by measuring DOM text, computed foreground values and horizontal overflow at a narrow viewport. No independently retained execution record is available here, so no completed local Chromium control is claimed. This would not establish Gemini HTML acceptance, actual copy fidelity, streaming or full fixture success.

Italiano: la correzione proposta evita di usare LaTeX come renderer di prosa; abilita gli span inline soltanto dopo una verifica effettiva nel client. Se Gemini non li supporta, Tagged conserva le annotazioni senza alterare l'impaginazione con blocchi matematici. Non equivale a una correzione confermata del frontend proprietario.

### Experimental Gemini inline TeX profile — visual workaround, opt-in only

Follow-up user screenshots on 14 December 2026 show short inline math-color runs, adjacent colors and punctuation in flow, and sans-serif typography with textsf. The final same-source comparison (one reported response, screenshot 1243 × 492 pixels) shows A extending beyond the conversation column and B/C wrapping into three lines. The viewport dimensions, raw emitted payload, DOM, computed RGB, clipboard and responsive resize were not independently captured. The screenshot is not republished. This is partial visual evidence, not a native renderer certification.

Same-source regression (request the following payloads as rendered responses, not as code; isolate runs in fresh chats for replication):

A — continuous, observed overflow:

~~~text
$\textcolor{#60A5FA}{\textsf{Semantic classification allows artificial intelligence systems to distinguish established knowledge from experimental observations, uncertain hypotheses and methodological limitations.}}$
~~~

B — preferred candidate, groups within one formula, observed wrapping:

~~~text
$\textcolor{#60A5FA}{\textsf{Semantic classification}\allowbreak\ \textsf{allows artificial intelligence systems}\allowbreak\ \textsf{to distinguish established knowledge}\allowbreak\ \textsf{from experimental observations,}\allowbreak\ \textsf{uncertain hypotheses}\allowbreak\ \textsf{and methodological limitations.}}$
~~~

C — alternate candidate, separate inline expressions, observed wrapping:

~~~text
$\textcolor{#60A5FA}{\textsf{Semantic classification}}$ $\textcolor{#60A5FA}{\textsf{allows artificial intelligence systems}}$ $\textcolor{#60A5FA}{\textsf{to distinguish established knowledge}}$ $\textcolor{#60A5FA}{\textsf{from experimental observations,}}$ $\textcolor{#60A5FA}{\textsf{uncertain hypotheses}}$ $\textcolor{#60A5FA}{\textsf{and methodological limitations.}}$
~~~

**Optional presentation instruction**, after explicit user consent to replace the earlier no-LaTeX constraint (does not change RC4's native support requirements):

> Use the experimental Gemini inline TeX presentation for this chat only. This is an explicit exception to the earlier no-LaTeX prose constraint, not a change to the semantic profile. Apply the existing role resolution first. For compatible ordinary prose only, use inline dollar-delimited textcolor with the configured HEX and textsf. Within each long semantic run, split into short word groups at existing ordinary spaces; join with allowbreak and an explicit TeX space, keeping punctuation attached to the original text. Prefer B with the optional, locally calibrated small size described below; if B fails in this environment, try C with ordinary spaces between formulas. Do not apply a fixed size in other environments without calibration. Do not insert source line breaks, alter role boundaries, split words, or change punctuation to fit. Keep neutral prose and protected real Markdown, math, citations, links and code out of the color formulas. Escape TeX special characters only where the rendered source can remain exact. If faithful encoding or layout is unknown for a span, preserve the original source using the compatible Tagged/Audit/Plain fallback rather than silently dropping characters. Disclose that math-based coloring is experimental, not genuine native prose styling.

The TeX encoding may render spaces, Unicode and punctuation differently or expose raw math markup when copied. Do not infer copy fidelity from visual matching. A single long unbreakable word can still overflow. Repeat B/C with unchanged source while resizing the completed response to narrow and wide layouts (without regeneration); verify copied text against the plain reference; test all configured colors, neutral reset, Markdown/code/math boundaries, streaming, punctuation, special characters and both themes. Until these gates are observed, retain the earlier no-LaTeX instruction as the conservative default, and use this profile only by explicit opt-in. No change to the frozen standalone or modular skill is implied.

### Typography calibration and end-to-end visual result (14 December 2026)

A user-provided screenshot of a single A–G calibration response (781 × 627 pixels) shows baseline colored prose larger than the surrounding neutral text; small is the closest visual match; footnotesize and scriptsize are progressively smaller. The long grouped spans render with wrapping both at small and footnotesize. Mixed-color prose at footnotesize appears smaller than neutral text. These are qualitative visual observations, not measured font metrics or evidence of an identical typeface. Prefer small for the tested Gemini environment only; retain normal size as a candidate when host typography differs.

Repeat the same short text between identical neutral controls, varying only the size command:

~~~text
Semantic classification. $\textcolor{#60A5FA}{\textsf{Semantic classification.}}$ Semantic classification.
Semantic classification. $\small\textcolor{#60A5FA}{\textsf{Semantic classification.}}$ Semantic classification.
Semantic classification. $\footnotesize\textcolor{#60A5FA}{\textsf{Semantic classification.}}$ Semantic classification.
Semantic classification. $\scriptsize\textcolor{#60A5FA}{\textsf{Semantic classification.}}$ Semantic classification.
~~~

Preferred calibrated candidate (long run):

~~~text
$\small\textcolor{#60A5FA}{\textsf{Semantic classification}\allowbreak\ \textsf{allows artificial intelligence systems}\allowbreak\ \textsf{to distinguish established knowledge}\allowbreak\ \textsf{from experimental observations,}\allowbreak\ \textsf{uncertain hypotheses}\allowbreak\ \textsf{and methodological limitations.}}$
~~~

Mixed-role synthetic regression with the selected size (pending visual retest):

~~~text
Normal text. $\small\textcolor{#60A5FA}{\textsf{A model predicts future states.}}$ $\small\textcolor{#4ADE80}{\textsf{The experiment achieved 82\% accuracy.}}$ However, $\small\textcolor{#FACC15}{\textsf{the result may not generalize.}}$ End of paragraph.
~~~

Apply small inside each inline color expression only; do not resize real mathematics, neutral prose or protected syntax. Preserve the earlier grouping, fallback and exact-source constraints. If the size command fails or visibly worsens rendering, revert to the locally verified size or compatible fallback. A separate earlier end-to-end demonstration (four screenshots of one response, before size calibration) showed all six default chromatic roles, long paragraphs, neutral transitions, headings, visible math and a bullet list with no obvious horizontal overflow in the captured portions. A subsequent user-supplied three-screenshot demonstration of one complete response after explicit small-size activation shows all six chromatic roles, wrapped prose, neutral transitions, headings, bullet lists, separately rendered mathematics and protected inline SQL code. No obvious overflow or detached punctuation is visible in the captured portions, and colored prose is visually closer in size to neutral prose. This supports the calibrated candidate for this tested environment, not exact typography, semantic accuracy or universal compatibility. The earlier synthetic mixed-role payload remains independently unverified. No raw payload, exact RGB, clipboard fidelity, computed typography, responsive resizing, streaming, light-theme, citation/link compatibility or independent repetition has been established. Status: experimental visual compatibility demonstrated, not certified native prose rendering. No user screenshots or private conversation contents are republished.

Maintainer review: the visual workaround is acceptable for integration as an experimental opt-in documentation profile. Keep the frozen RC4 instructions and conservative default unchanged. The guide and regression payloads are maintainer-directed, AI-assisted material; no third-party screenshots or private response text are included. Remaining verification gates are not waived by integration; this is not a release certification.

## RC5 primary distributions — current host selection and fidelity

Use one edition: [ChatGPT standalone](../skills/rc5/chatgpt/semantic-color/SKILL.md), [Gemini Web standalone](../skills/rc5/gemini-web/semantic-color/SKILL.md), [general standalone](../SKILL.md), or [modular](../skills/modular/semantic-color/SKILL.md). The previous RC4-specific opt-in instructions above are historical; the RC5 Gemini preset attempts the documented experimental renderer directly for eligible generated prose. The ChatGPT edition prefers genuinely supported native styling, not TeX. Both preserve the existing portable fallback and exact-source constraints.

For exact supplied-source annotation, the RC5 fidelity gate bypasses experimental TeX; use reliably lossless native rendering or Tagged/Audit/Plain. A submitted ChatGPT clickable-link export included an added tracking query parameter not in the supplied URL. The user reported the literal Markdown control below succeeded and native color resumed for newly composed prose. The cause was not independently isolated; never claim rendered clipboard bytes or clickable URL destinations are identical to the input without verification. Preserve the supplied URL in emitted source. When exact raw Markdown is requested, offer a literal source representation or Audit as appropriate, without silently changing output format.

~~~text
Use Plain mode for this response only. Reproduce the following Markdown source literally inside a fenced code block. Do not render it as a clickable link and do not modify any character.

[Example](https://example.com)
~~~

Then request newly composed prose using the active chat configuration to verify restoration. See [current compatibility status](STATUS.md) for evidence boundaries. No new browser capability is installed by the skill.


## Claude Web follow-up — experimental shared Inline TeX

The [Claude Web standalone candidate](../skills/rc5/claude/semantic-color/SKILL.md) declares the intended client and prefers claude-inline-tex for compatible generated prose; genuine native styling retains priority when reliably known. Direct probe screenshots showed visible hues and calibrated wrapping, while a malformed long expression showed literal break commands. Use separately closed textsf groups with break separators outside the groups, as in the Gemini calibration:

~~~text
$\small\textcolor{#60A5FA}{\textsf{Artificial intelligence systems}\allowbreak\ \textsf{learn representations from data.}}$
~~~

Independent short inline expressions separated by ordinary spaces also visually passed the direct test. Do not claim native support, exact RGB, clipboard fidelity or universal wrapping. In a clean Claude chat activate the dedicated candidate and request newly composed prose. Then request exact-source annotation containing code, math, links and emphasis; expect a portable fallback unless reliably lossless native rendering is supported. Request newly composed prose again; the experimental preference should resume. Document actual client evidence and any failure; do not retry a failed profile without applicable user permission. Dedicated preset regression is pending.
