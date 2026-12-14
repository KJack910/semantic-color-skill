# Semantic benchmark / Benchmark semantico

[English home](../README.md) · [Italiano](../README.it.md)

[RC4 paired pilot](pilot/README.md): 24 provisional synthetic cases, 12 contrastive families, two arms (control and RC4), 48 requests generated on demand. No model calls are made by the tools. The exact frozen RC4 skill is publicly archived under [skills/rc4](../skills/rc4/standalone/semantic-color/SKILL.md); the request generator remains pinned to it. Other historical variants and obsolete reports remain private. Reference annotations require independent review; this fixture suite has not been run on models. Separate preliminary P03-WEB results are summarized in [validation](../docs/validation.md).

The pilot does not establish a ranking of SCS versions, native color support or statistically precise noninferiority. Use fresh sessions, matched settings, frozen references and retain failures. Keep generated requests and raw results in `local/`; exports containing core material retain its applicable licensing boundary.

Italiano: il benchmark corrente confronta RC4 con il controllo, senza duplicare le versioni storiche. I riferimenti sono provvisori, non risultati del modello. Consulta la [procedura](pilot/README.md).
