# Semantic Color Skill (SCS)

[English](README.md) · **Italiano**

![Semantic Color Skill — spirale ASCII multicolore](assets/brand/readme-it.png)

**Annotazione semantica programmabile per modelli linguistici.**  
Anteprima pubblica di ricerca — **2.0.0-rc.5** (SCS 2.0 RC5). Sperimentale; non validata indipendentemente.

Fondatore e maintainer: **Leandro Esposito** ([KJack910](https://github.com/KJack910)).

SCS è una skill testuale che chiede al modello responsabile della risposta di classificare porzioni di testo secondo contratti semantici definiti dall'utente, rappresentandole mediante colori o marcatori portabili. Separa significato, appartenenza, precedenza, visibilità e rendering. L'obiettivo è rendere l'informazione più navigabile senza un secondo modello, chiamate di inferenza o runtime obbligatori.

## Perché SCS?

Una risposta può contenere definizioni, risultati, incertezze, limiti e attività proposte nello stesso paragrafo. La formattazione convenzionale mette in risalto il testo, ma non ne definisce il significato. SCS consente all'utente di scegliere significato, granularità, colori e risoluzione dei conflitti. Il profilo di ricerca incorporato è un esempio, non un'ontologia obbligatoria.

| Ruolo | Utilizzo previsto | Colore predefinito |
|---|---|---|
| Concetti | Definizione o principio | `#60A5FA` |
| Evidenze (`observation`) | Risultato riportato o supportato | `#4ADE80` |
| Ipotesi | Spiegazione o previsione non verificata | `#FACC15` |
| Criticità | Rischio, errore o evidenza mancante | `#F87171` |
| Azioni | Attività o verifica | `#C4B5FD` |
| Miglioramenti | Variazione favorevole rispetto a un riferimento o ottimizzazione concreta | `#FB923C` |
| Neutro | Nessun vincitore; colore del testo dell'host | `#9CA3AF` (legenda) |

## Avvio rapido

1. Scegli una sola edizione RC5: [Standalone ChatGPT](skills/rc5/chatgpt/semantic-color/SKILL.md), [Standalone Gemini Web](skills/rc5/gemini-web/semantic-color/SKILL.md), [Standalone Claude Web](skills/rc5/claude/semantic-color/SKILL.md), [Standalone generale](SKILL.md) oppure [Modular](skills/modular/semantic-color/SKILL.md). Leggi l'[avviso di distribuzione](SKILL-NOTICE.md). Caricalo tramite il meccanismo di skill/istruzioni del client oppure incollalo in una chat nuova e chiedi esplicitamente di applicare SCS. Il solo allegato non prova l'attivazione.
2. Chiedi: `Applica SCS a questa chat. Spiega la differenza tra correlazione e causalità utilizzando il profilo predefinito.`
3. Se il colore non è supportato o il supporto è ignoto, chiedi: `Usa la modalità Tagged e conserva il testo originale.`
4. Consulta [configurazione e test host](compatibility/HOST-SMOKE.md), poi prova [profili personalizzati ed esempi](docs/examples.md). Non servono script, chiavi API o un secondo modello per usare la standalone.

Usa **una sola** distribuzione: [Standalone](SKILL.md), autosufficiente, oppure [Modular](skills/modular/semantic-color/SKILL.md), che richiede il recupero dei riferimenti da parte dell'host. La corrispondenza testuale è verificata; l'equivalenza comportamentale no.

### RC5 — profili di rendering (anteprima di ricerca)

RC5 è ora l'anteprima di ricerca principale. Le distribuzioni congelate [RC4 standalone](skills/rc4/standalone/semantic-color/SKILL.md) e [RC4 modulare](skills/rc4/modular/semantic-color/SKILL.md) rimangono disponibili per il confronto storico. Scegli **una sola** distribuzione RC5: [Standalone Gemini Web](skills/rc5/gemini-web/semantic-color/SKILL.md) per una nuova conversazione Gemini Web, [Standalone ChatGPT](skills/rc5/chatgpt/semantic-color/SKILL.md) per la preferenza nativa, [Standalone Claude Web](skills/rc5/claude/semantic-color/SKILL.md) per il metodo Inline TeX sperimentale condiviso, [Standalone generale](skills/rc5/standalone/semantic-color/SKILL.md) per la selezione portabile oppure [Modular](skills/rc5/modular/semantic-color/SKILL.md) se l'host può recuperare i riferimenti. Chiedi `Applica SCS a questa chat.` L'edizione Gemini Web incorpora il profilo di destinazione e prova inline TeX dalla prima risposta sostanziale, senza richiedere identificazione del client o un secondo consenso. L'edizione ChatGPT richiede colori di primo piano nativi dalla prima attivazione se disponibili nell'ambiente corrente; altrimenti usa il fallback senza sostituire TeX. I test positivi di capacità nativa e prima attivazione riferiti dall'utente nella sessione ChatGPT testata non costituiscono certificazione indipendente. Le edizioni generali mantengono il supporto nativo noto o il fallback prudenziale per host ignoti. L'annotazione a sorgente esatta usa il supporto nativo affidabile e senza perdita oppure il fallback portabile, non TeX sperimentale; la prosa generata mantiene il preset Gemini o Claude compatibile. Le prove dirette calibrate su Claude sono riuscite visivamente e l'utente ha riferito il successo della generazione SCS con istruzioni sperimentali esplicite; il preset automatico dedicato resta in validazione di regressione. Restano disponibili modalità esplicite, revoca e fallback. I workaround Gemini e Claude sono sperimentali, non supporto nativo effettivo. Copia esatta, RGB, streaming e portabilità indipendente non verificati. Vedi [test host](compatibility/HOST-SMOKE.md). Per Markdown grezzo esatto, su richiesta usa una rappresentazione letterale: è stata osservata l'aggiunta di un parametro di tracciamento in un link esportato come cliccabile, mentre il controllo letterale è stato riferito riuscito.

### Compatibilità sperimentale

Un test storico batch RC4 standalone su ChatGPT, Claude e Gemini ha esercitato Audit, Tagged e fallback. Tutte le sei risposte Tagged ricostruiscono il testo; restano lievi discrepanze sui confini semantici e sul newline. Quel batch storico non ha verificato colori nativi, skill installate, scadenze tra turni reali o caricamento modulare. Le successive osservazioni qualitative RC5 sono riportate separatamente. [Risultati osservati e limiti](compatibility/STATUS.md).

### Esempio illustrativo, non risultato misurato

```text
[[role:observation]]Il registro riporta un'accuratezza dell'82%.[[/role]] [[role:hypothesis]]Il risultato potrebbe non generalizzare.[[/role]] [[role:action]]Valutare su un dataset indipendente.[[/role]]
```

Un renderer nativo compatibile può visualizzare questi segmenti con i colori configurati. GitHub Markdown non dimostra tale rendering; l'esempio usa volutamente il formato portabile.

## Architettura

SCS definisce contratti semantici in linguaggio naturale, appartenenza ternaria e composizione, precedenze esplicite, sovrapposizioni, modifiche per ambito, filtri visivi facoltativi e protezione sintattica. Il rendering nativo dipende dal client; Tagged e Audit mantengono le annotazioni quando compatibili. Plain conserva il formato/testo richiesto senza annotazioni. Gli adapter deterministici sono facoltativi.

[Architettura](docs/architecture.md) · [Protocollo](protocol/README.md).

## Sperimentazione e contributi

| Obiettivo | Risorsa |
|---|---|
| Segnalare problemi di rendering | [Laboratorio](compatibility/README.md) |
| Testare classificazione e profili personalizzati | [Benchmark](benchmarks/README.md) |
| Verificare Tagged/Audit | [Validatore strutturale](tests/structural/README.md) |
| Proporre adapter | [Stato adapter](adapters/README.md) |
| Inviare issue riproducibili o patch | [Contribuire](CONTRIBUTING.md) |
| Comprendere limiti e criteri di rilascio | [Validazione](docs/validation.md) · [Roadmap](docs/roadmap.md) |

Il laboratorio comprende 24 tecniche × 12 strutture (288 casi), selettore locale dei campioni, aggregatore e prova estesa della palette. Il pilota semantico corrente contiene 24 casi provvisori e 48 richieste generabili su due configurazioni: RC4 e controllo senza SCS. Le distribuzioni RC4 congelate sono archiviate pubblicamente in skills/rc4; il restante materiale storico resta privato. Il distinto pilot sintetico P03-WEB ha registrato 21/24 per il controllo e 24/24 per RC3 e RC4-dev.1 su primario/stato/protezione; punteggio congiunto con secondari abilitati 19/24, 22/24 e 24/24. Tre batch in chat, non inferenze indipendenti per caso; nessuna attribuzione causale. [Evidenze e limiti](docs/validation.md). [Stato compatibilità](compatibility/STATUS.md) · [Stato validazione](docs/validation.md).

Test facoltativi offline, Python 3.10+:

```sh
python scripts/check.py
```

I test non chiamano modelli o rete. Il successo strutturale non dimostra accuratezza semantica, rendering reale o accessibilità.

## Limiti attuali

- Un prompt non può obbligare ogni host a visualizzare colori. La compatibilità si osserva; i fallback non equivalgono a colore del testo.
- Le regole semantiche sono istruzioni, non garanzie di esecuzione. Gli ambiti dipendono dal contesto disponibile.
- La palette incorporata ha contrasto teorico insufficiente su bianco per testo ordinario. Richiedere accesso non cromatico o una palette diversa; nessuna sostituzione silenziosa.
- Accuratezza, risparmio di token, latenza, portabilità tra modelli ed equivalenza delle distribuzioni non sono dimostrati indipendentemente.
- Il prototipo Hermes CLI è un adapter esterno in revisione, non incluso in questa distribuzione.

## Comunità e rilascio

Dal lancio pubblico autorizzato, usa **Issues → New issue** per segnalare rendering, regressioni semantiche, accessibilità, adapter e proposte. Inglese e italiano sono accettati. Non pubblicare segreti, conversazioni private o screenshot identificativi. [Sicurezza](SECURITY.md).

[Feedback workflow](docs/feedback-workflow.md) · [Changelog](CHANGELOG.md) · [Licenza](docs/license-status.md) · [Citazione](CITATION.cff)

## Accesso della comunità e licenze commerciali (C+)

SCS è un progetto di ricerca collaborativo con un modello di licenze miste (efficace dalla distribuzione pubblica autorizzata): **CC BY-NC-SA 4.0 per il nucleo semantico**, **GPL-3.0-only per gli strumenti software indipendenti**, **CC BY-SA 4.0 per la documentazione autonoma**. Utilizzo, adattamento e condivisione non commerciale del nucleo sono consentiti nei limiti della licenza. Gli usi commerciali che richiedono ulteriori diritti potranno essere negoziati con il titolare confermato. Restano libere le implementazioni indipendenti lecite e l'uso commerciale degli strumenti GPL conformi. Le risposte generate non ereditano automaticamente la licenza SCS. Il nucleo è source-available, non open source secondo OSI.

Contatto commerciale: [KJack910@protonmail.com](mailto:KJack910@protonmail.com). Le richieste commerciali sono esclusivamente private: non utilizzare le issue pubbliche. L'anteprima pubblica accoglie Issues e pull request da tutti dopo l'adozione delle procedure privacy e la verifica delle impostazioni. Discussions inizialmente disattivate. La proposta non equivale all'accettazione: i merge sostanziali richiedono diritti documentati e revisione tecnica; auto-merge disattivato. [Privacy del feedback](PRIVACY.md).

[Mappa licenze](LICENSING.md) · [Autorizzazioni commerciali](COMMERCIAL.md) · [Governance](GOVERNANCE.md) · [Autori](AUTHORS.md) · [Provenienza](PROVENANCE.md) · [Diritti sui contributi](CLA.md)

**Ambito del rilascio:** anteprima sperimentale, non versione stabile certificata. Le licenze C+ si applicano dalla distribuzione pubblica autorizzata dello snapshot; la sola circolazione privata non autorizza il rilascio.
