# Architecture

[English home](../README.md) · [Italiano](../README.it.md)

The primary normative implementation is the [RC5 skill](../SKILL.md). The inherited semantic engine is preserved from the frozen [RC4 skill](../skills/rc4/standalone/semantic-color/SKILL.md); RC5 extends presentation with host-specific profiles and an exact-source gate. The following is an explanatory overview, not additional activation instructions.

1. Available configuration layers resolve from default to user, workspace, chat, execution and section. These are precedence scopes, not guarantees of storage.
2. Interpret the whole qualified target and evaluate matching, non-matching and unresolved contracts. Composed roles use three-valued AND/OR/NOT. Missing/cyclic dependencies remain unresolved; disabled roles can be predicates but cannot win.
3. Project overlapping targets onto intervals. Among enabled matches use strict explicit transitive precedence, then configured contextual criteria, then tie priorities. Material uncertainty can prevent a winner. A requested local assignment is recorded separately from interpreted membership.
4. Apply optional visibility filters after selection; a hidden primary does not promote a secondary. Protect syntax; preserve exact source in annotation tasks. Do not equate role membership with truth.
5. Select the compatible output mode: native, Tagged, Audit or plain. A color is representation metadata, not a semantic contract. No automatic theme recoloring. Optional adapters consume tags deterministically, without reclassifying.

Standalone contains all rules; Modular loads default profile and audit references only when needed. Reference loading and context overhead depend on the host. No demonstrated token savings are claimed.

## Italiano — sintesi

Il nucleo interpreta i bersagli completi, valuta le appartenenze ternarie, risolve precedenze e sovrapposizioni, applica eventuali filtri e produce una rappresentazione compatibile. Le configurazioni sono livelli di precedenza, non memoria garantita. Gli adapter sono esclusivamente di presentazione. Il file RC5 è normativo per la distribuzione principale; RC4 è conservata nell'archivio.
