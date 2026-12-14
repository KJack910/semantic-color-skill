# SPDX-License-Identifier: GPL-3.0-only
"""Static distribution checks; not a model or host-rendering test."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RC5 = ROOT / "skills/rc5"
S = RC5 / "standalone/semantic-color/SKILL.md"
M = RC5 / "modular/semantic-color/SKILL.md"
G = RC5 / "gemini-web/semantic-color/SKILL.md"
C = RC5 / "chatgpt/semantic-color/SKILL.md"
D = RC5 / "claude/semantic-color/SKILL.md"

class HostProfiles(unittest.TestCase):
    def test_same_profile_in_both_distributions(self):
        def profile(path):
            return path.read_text(encoding="utf-8").split(
                "### Host rendering profiles (RC5 research preview)", 1
            )[1].split("Opt-in native/tagged filters", 1)[0]
        self.assertEqual(profile(S), profile(M))
        for marker in ("auto (default)", "gemini-inline-tex", "select gemini-inline-tex by default", "No separate permission request", "permission revocation",
                       "reliable support", "Tagged, then Audit", "response-only override",
                       "never embed real math inside textcolor", "at most one applicable legend", "Do not infer Gemini Web merely from Gemini model identity",
                       r"\small", r"\textsf", r"\allowbreak"):
            self.assertIn(marker, profile(S))

    def test_gemini_preset_and_tagged_delimiter(self):
        generic = S.read_text(encoding="utf-8")
        gemini = G.read_text(encoding="utf-8")
        self.assertIn('version: "2.0.0-rc.5"', gemini)
        self.assertIn("## Distribution preset — Gemini Web (experimental)", gemini)
        self.assertIn("even if current host identity or visual capability cannot be independently established", gemini)
        self.assertIn("reported failure", gemini)
        self.assertEqual(generic.split("## 1. Scope and updates", 1)[1],
                         gemini.split("## 1. Scope and updates", 1)[1])
        self.assertNotIn("## Distribution preset", generic)
        for path in (S, M, G, C, D):
            self.assertIn("Always close every run with the literal [[/role]]", path.read_text(encoding="utf-8"))

    def test_chatgpt_native_preference(self):
        generic = S.read_text(encoding="utf-8")
        chatgpt = C.read_text(encoding="utf-8")
        self.assertIn('version: "2.0.0-rc.5"', chatgpt)
        self.assertIn("## Distribution preset — ChatGPT (native preference)", chatgpt)
        self.assertIn("native presentation preference for the current chat, not a claim of native capability", chatgpt)
        self.assertIn("Never automatically switch the ChatGPT preset to Gemini TeX", chatgpt)
        self.assertIn("If native styling is unavailable or incompatible with the required source", chatgpt)
        self.assertEqual(generic.split("## 1. Scope and updates", 1)[1],
                         chatgpt.split("## 1. Scope and updates", 1)[1])

    def test_claude_preset_and_shared_renderer(self):
        generic = S.read_text(encoding="utf-8")
        claude = D.read_text(encoding="utf-8")
        self.assertIn('version: "2.0.0-rc.5"', claude)
        self.assertIn("## Distribution preset — Claude Web (experimental)", claude)
        self.assertIn("selects claude-inline-tex", claude)
        self.assertIn("Do not apply it to exact-source annotation", claude)
        self.assertEqual(generic.split("## 1. Scope and updates", 1)[1],
                         claude.split("## 1. Scope and updates", 1)[1])
        for path in (S, M, G, C, D):
            content = path.read_text(encoding="utf-8")
            for marker in ("claude-inline-tex", "Do not infer this interface from Claude model identity alone",
                           "Shared Inline TeX experimental presentation", "never inside a " + r"\textsf" + " argument",
                           "For exact-source tasks, do not use gemini-inline-tex or claude-inline-tex",
                           "Never automatically switch the ChatGPT preset to Gemini TeX or Claude TeX"):
                self.assertIn(marker, content)

    def test_exact_source_gate_and_protected_syntax(self):
        for path in (S, M, G, C, D):
            text = path.read_text(encoding="utf-8")
            gate = text.split("- Exact-source fidelity gate", 1)[1].split("- Shared Inline TeX experimental presentation", 1)[0]
            for marker in ("takes priority over the Gemini preset", "For exact-source tasks, do not use gemini-inline-tex",
                           "otherwise Tagged, then Audit", "does not change chat presentation preference",
                           "Protected syntax isolation", "reproduce protected substrings verbatim",
                           "never translate, verbalize, normalize", "outside semantic TeX wrappers",
                           "inserted tags must be the only changes", "Do not claim a deterministic check"):
                self.assertIn(marker, gate)

    def test_frozen_semantic_sections(self):
        for old, new in ((ROOT / "skills/rc4/standalone/semantic-color/SKILL.md", S),
                         (ROOT / "skills/rc4/modular/semantic-color/SKILL.md", M)):
            def core(path):
                return path.read_text(encoding="utf-8").split("## 1. Scope", 1)[1].split("## 5. Representation", 1)[0]
            self.assertEqual(core(old), core(new))

    def test_modular_references_exact(self):
        for name in ("default-profile.md", "audit.md"):
            original = ROOT / "skills/rc4/modular/semantic-color/references" / name
            candidate = M.parent / "references" / name
            self.assertEqual(original.read_bytes(), candidate.read_bytes())

    def test_release_metadata_and_full_alignment(self):
        standalone, modular = (p.read_text(encoding="utf-8") for p in (S, M))
        self.assertIn('version: "2.0.0-rc.5"', standalone)
        self.assertIn('version: "2.0.0-rc.5"', modular)
        refs = M.parent / "references"
        default = (refs / "default-profile.md").read_text(encoding="utf-8")
        audit = (refs / "audit.md").read_text(encoding="utf-8").removeprefix("## Audit formats\n")
        body = standalone[standalone.index("## 1. Scope"):].split("## 6. Evaluation", 1)[0].rstrip()
        rebuilt = modular[modular.index("## 1. Scope"):].replace("## 5. Representation", default + "## 5. Representation").rstrip() + "\n" + audit.rstrip()
        self.assertEqual(body, rebuilt)

    def test_primary_entrypoints_and_notices(self):
        self.assertEqual((ROOT / "SKILL.md").read_bytes(), S.read_bytes())
        self.assertEqual((ROOT / "skills/modular/semantic-color/SKILL.md").read_bytes(), M.read_bytes())
        notice = (ROOT / "SKILL-NOTICE.md").read_bytes()
        self.assertIn(b"version 2.0.0-rc.5.", notice)
        for path in (S, M, G, C, D):
            self.assertEqual(path.with_name("NOTICE.md").read_bytes(), notice)
        for name in ("default-profile.md", "audit.md"):
            self.assertEqual((ROOT / "skills/modular/semantic-color/references" / name).read_bytes(),
                             (M.parent / "references" / name).read_bytes())

if __name__ == "__main__":
    unittest.main()
