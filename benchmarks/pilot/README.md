# RC4 paired pilot / Studio pilota RC4

24 synthetic candidate cases in 12 contrastive families. References are provisional, authored alongside the cases; not independently validated. Compare the no-SCS control with frozen RC4 standalone. Generate 48 local requests from the root:

```sh
python benchmarks/pilot/prepare.py --out local/pilot-requests
```

Give an independent annotator `inputs.json` and `review-template.json`, without provisional answers. Reconcile and freeze reference labels before seeing predictions. Use fresh conversations, identical model/version/settings and record every output, failure and actual token usage. The control messages are identical to the RC4 user messages. Save parsed outputs as `{"answers": [...]}`. Score from the root:

```sh
python benchmarks/pilot/score.py local/predictions.json --reference local/reviewed-reference.json --strict-colors
```

The scorer evaluates declared hypothetical colors, not actual rendering; it checks primary labels and boundaries, not all secondary memberships. Explicit replacement profiles do not establish inherited default behavior. 12 families are insufficient for a narrow noninferiority claim. No independent inference or empirical score for this fixture suite is included. This is not P03-WEB. Historical arms are retained privately; no comparison against them is claimed here.

Italiano: 24 casi provvisori, due configurazioni, 48 richieste generabili localmente. Revisione indipendente dei riferimenti prima delle predizioni; conserva tutti gli esiti e i token misurati. Nessun risultato empirico incluso. Esportazioni con il nucleo: conservare NOTICE e rispettare CC BY-NC-SA 4.0 dalla distribuzione pubblica autorizzata.
