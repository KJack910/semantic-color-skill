# Rendering compatibility lab

[English home](../README.md) · [Italiano](../README.it.md)

**Observe, do not assume.** The 288 isolated cases test 24 encodings against 12 text structures, using preassigned roles so that classification is not the variable. They include native, HTML, LaTeX, ANSI, Markdown, Unicode, Tagged, Audit and plain controls. Not all are foreground-color solutions. Some intentionally stress syntax and may fail.

1. Download/extract the repository. Use the offline fixture selector below. The historical self-contained HTML dashboard is withheld pending separate licensing review.
2. Record actual host, model, platform (browser/OS/host version), theme, date and repetition. Use an isolated `basic` prompt first; then other fixtures for promising methods. See [original lab guide](SCS-Rendering-Lab/README.md).
3. Observe streaming and final rendering; compare text/copy, layout, protected syntax, neutral reset and colors. Record raw output if available; distinguish generation/transport from rendering. Use computed styles or other reliable measurement for exact RGB; screenshot alone is insufficient. Do not bypass host security.
4. Create a blank observation JSON with the selector, edit the ratings and evidence manually, retaining failures. Review for secrets and personal information before sharing. Add the [extended palette](PALETTE-EXTENDED.txt) and [end-to-end test](SCS-Rendering-Lab/END-TO-END.txt) separately using the supplement template.
5. Submit a rendering issue with evidence and case IDs; maintainers aggregate reviewed exports. Never include private raw chat data.

From repository root, select and export a prompt and an initially unobserved record (replace example environment fields with actual values):

```sh
python compatibility/case.py list --fixture basic
python compatibility/case.py prompt native__basic --out local/prompt.txt
python compatibility/case.py blank native__basic --host example --model example --platform example --theme dark --out local/run1.json
```

Open the prompt as plain text; do not execute markup or terminal controls. Edit the JSON after observation using `pass`, `fail`, `partial`, `unknown` or `na`, never guessing. Blank records are not passes. Supply evidence and raw output only if available and sanitized. Copy the environment template to `local/environments.json` and update it before aggregation:

```sh
python compatibility/matrix.py local/run1.json --environments local/environments.json --repetitions 3 --out local/matrix.json --csv local/matrix.csv
```

Three repetitions is a proposed threshold, not a statistical guarantee. Full fixture pass is not primary renderer certification. Keep host versions distinct in the platform field. See [status](STATUS.md).

## Italiano

Usa il selettore locale sopra indicato, imposta ambiente/versione/tema, esegui le prove isolate e compila il JSON anche per i fallimenti. Il pannello HTML storico resta escluso. Parti da `basic`, poi passa alle altre strutture. Controlla testo, copia, colore effettivo, contrasto e streaming. Non confondere errori di generazione e rendering. Invia una issue con evidenze anonimizzate; l'aggregatore non autentica le prove. Palette estesa ed end-to-end sono verifiche separate.
