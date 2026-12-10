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
