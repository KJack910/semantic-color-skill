# SCS Rendering Compatibility Lab — v1.0

Obiettivo: verificare quali codifiche possono essere emesse dal modello corrente e visualizzate dal renderer reale della chat, separando classificazione, trasporto e resa grafica. Baseline: SCS 2.0 RC3 Standalone, invariata. Il laboratorio non va caricato come skill; non è una dipendenza operativa.

## Avvio rapido

1. Seguire la [procedura CLI](../README.md) per selezionare un campione e creare una scheda JSON. Il pannello HTML storico non è distribuito in questa candidata.
2. Selezionare `basic` e una tecnica. Copiare il prompt (i prompt sono in `fixtures/cases.json`). Inviare in una chat nuova, preferibilmente senza SCS, a impostazioni costanti. **Non inviare il file come allegato da riassumere.** Il modello deve restituire il payload direttamente, non descriverlo e non racchiuderlo in un code fence aggiuntivo. I fence che fanno parte del payload vanno preservati.
3. Osservare la risposta durante lo streaming e dopo il completamento. Registrare eventuale markup letterale, colore assente, errore di parsing, testo mancante o modificato, stile e reset del colore. Confrontare con il testo atteso. In caso di Markdown, confrontare con il controllo plain della stessa fixture, non con i simboli Markdown letterali. Per tagged, rimuovere soltanto i marcatori previsti; per Audit ricostruire concatenando i testi. Non giudicare JSON come se dovesse essere prosa colorata.
4. Se l'host consente di accedere alla risposta grezza, confrontarla con il payload nel dataset. Un'eventuale differenza può dipendere dal modello, dal trasporto o dal copia/incolla: non attribuirla automaticamente al renderer. Per native non esiste un payload comune. Se non si può osservare il raw, lasciare N/O; il testo visibile non è il raw. Per l'ANSI occorre il carattere ESC reale (U+001B), non la stringa `\\u001b`. Non modificare la sicurezza del renderer.
5. Registrare le osservazioni e salvare lo screenshot se utile. Inserire il percorso/nome screenshot nelle note. In un browser con DevTools, controllare il computed style del testo (o fill/stroke SVG se pertinente), sfondo effettivo, font, line-height e baseline, senza modificare il DOM. L'osservazione visiva conferma un colore visibile, non il suo valore RGB esatto. Se non verificabile, indicare N/O.
6. Salvare la scheda JSON e aggregarla con `matrix.py` come indicato nella guida CLI. Non sostituire i risultati mancanti con successi.

`QUICK-START.txt` offre uno screening in un unico messaggio. È esplorativo: l'ordine e la presenza simultanea di sintassi diverse possono influire sul risultato. Le prove isolate sono quelle decisive. Le sequenze ANSI nello screening sono stringhe JSON: decodificarle come da istruzione. `PALETTE-NATIVE.txt` è un test supplementare della palette RC3 e di due colori molto simili, non incluso nelle 288 prove.

## Disegno sperimentale

- 24 varianti, 12 fixture, 288 combinazioni. Le fixture contengono ruoli a/b preassegnati: non si testa la semantica. Ci sono 275 payload canonici e 13 casi senza payload unico (12 native, 1 collisione tagged → audit).
- Fase A: screening `basic` su ogni host; ripetere una prova dubbia in una chat nuova. Fase B: per le varianti cromatiche promettenti eseguire le restanti 11 fixture, su tema chiaro e scuro, desktop e mobile se disponibili. Fase C: usare `END-TO-END.txt` con la RC3 per i renderer che hanno superato le prove; confrontare con tagged/native/plain. Fase D: ripetere almeno tre volte le prove decisive, riportando ogni tentativo, non solo il migliore. Per misurare effetto modello e renderer separatamente, ove possibile confrontare lo stesso payload immesso direttamente nel renderer (es. un harness proprio) e l'output generato dal modello.
- Ambienti consigliati: ChatGPT web/app, Claude web/app, Gemini web/app, DeepSeek web/app, client open-weight e terminali. Sono candidati, non risultati di compatibilità. Specificare data, modello, versione host se nota, browser, sistema operativo, tema e impostazioni. Non dedurre il renderer dal nome del modello.
- I valori HEX #2468D3 / #B54708 sono volutamente differenti dalle ancore SCS; i colori nominali blue/red e gli indici ANSI 33/166 sono prove a gamma limitata, non equivalenti RGB. I bersagli HEX sono riferimenti, non risultati di rendering. Il markup di sfondo non equivale al colore del testo. Unicode è un indicatore non cromatico del testo. Markdown ==highlight== non è standard CommonMark. Legacy font, modelli LaTeX opzionali e display math sono candidati da testare, non raccomandazioni.
- La collisione tagged deve attivare audit; per gli altri formati il testo letterale rimane un test di integrità. Le fixture audit verificano il trasporto/ricostruzione e non costituiscono annotazioni semantiche di riferimento su protezione o motivazione.

## Esiti e decisione

PASS = requisito verificato; FAIL = osservato errore; PARZIALE = non uniforme; N/O = non osservato; N/A = non applicabile. Separare generazione e rendering. L’aggregatore offre un esito orientativo conservativo; non è una certificazione automatica. Se raw non identico, l'esito indica generazione da riesaminare; se il raw non è disponibile, l'evidenza visiva resta utile ma il motivo di un eventuale difetto non è determinato. Le varianti non cromatiche non vanno contate come successo di colorazione. Per le varianti strutturate si giudica la ricostruzione e la delimitazione, non la tipografia della prosa.

Accettazione come renderer primario SCS: foreground inline, colori arbitrari verificati, neutro/reset corretto, confini e testo integri, layout naturale, compatibilità con Markdown/matematica/link/codice, copia utile, contrasto nel tema testato, nessuna dipendenza aggiuntiva obbligatoria. Un PASS su due parole non è sufficiente; se il colore funziona solo per frammenti, classificare come supporto parziale. Se non esiste una soluzione compatibile, Tagged (o Audit in caso di collisione) rimane fallback esplicito, non falso successo cromatico. Per un eventuale adattatore esterno, mantenere la classificazione nel modello e il rendering deterministico.

Il costo dei payload è espresso in caratteri Unicode e byte UTF-8; non è una misura dei token. Il copia-incolla può normalizzare newline. Per un confronto byte per byte usare esportazioni raw e strumenti locali. Misurare i token solo quando il tokenizer o l'uso API effettivo è noto; misurare latenza in condizioni comparabili. Nessuna misurazione di inferenza è stata eseguita qui.

`fixtures/contrast-reference.json` contiene i rapporti teorici della palette RC3 su #FFFFFF, #000000, #202124, secondo la formula di luminanza relativa. Soglia WCAG AA per testo ordinario 4.5:1; contrasto da solo non garantisce accessibilità. Verificare su sfondi effettivi e non modificare la palette senza consenso.

## Fonti tecniche (non risultati sugli host)

- CommonMark: https://spec.commonmark.org/spec
- GFM: https://github.github.com/gfm/
- KaTeX: https://katex.org/docs/supported e https://katex.org/docs/options.html
- MathJax: https://docs.mathjax.org/en/latest/input/tex/extensions/color.html
- hterm SGR: https://chromium.googlesource.com/apps/libapps/%2B/442e2a007406f2bb161e9b589079a665ec8fb10a/hterm/docs/ControlSequences.md
- WCAG 2.2: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

## File

- `../case.py`: selettore offline e generatore di schede vuote.
- `QUICK-START.txt`, `PALETTE-NATIVE.txt`, `END-TO-END.txt`: prompt supplementari.
- `fixtures/cases.json`: sorgente canonica dei prompt isolati.
- `fixtures/cases.json`: payload, sorgenti, run, metadati, prompt; `methods.json`: indice tecniche.
- Le verifiche correnti sono riportate in `../../docs/checks.json`; non misurano le prestazioni degli host.

Limite: non esaurisce tutte le codifiche proprietarie o tutte le combinazioni possibili di markup; estendere il dataset con i nuovi renderer quando documentati. Nessun test indipendente nelle chat esterne è stato svolto. Non cambia la RC3.
