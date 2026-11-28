# Evidence ledger

Use stable IDs that already exist in the material where possible. Do not invent
source metadata or identifiers. One row may cover several adjacent sentences
only when they make the same supported claim.

## Source inventory

| source_id | kind | bibliographic data as supplied | usable content | exact locator | access limit |
|---|---|---|---|---|---|
| P | this paper | title/authors if supplied | method, setting, results | section/page | none or describe |
| R01 | cited work | author/year/venue/DOI as supplied | supported conclusion | page/section/note | original, abstract, or secondary only |

## This-study evidence

| evidence_id | source_id | method/result/limitation | value and units | dataset/setting/baseline | locator |
|---|---|---|---|---|---|
| P-E1 | P |  |  |  |  |

## Prior-work evidence

| evidence_id | source_id | setting/route | supported conclusion | assumptions/scope | limitation and its basis | locator |
|---|---|---|---|---|---|---|
| R01-E1 | R01 |  |  |  | stated / derived / unavailable |  |

## Claim-to-source ledger

| claim_id | draft statement or precise summary | class P/L/I/U | evidence_id(s) | locator | paraphrase/change | status |
|---|---|---|---|---|---|---|
| BG-1 |  | L | R01-E1 |  |  | verified/unresolved |
| RW-1 |  | L |  |  |  |  |
| GAP-1 |  | I | premises:  |  | inference, not a sourced fact | needs review/resolved |
| C-1 |  | P | P-E1 |  |  |  |

For `I`, list the premises and explain the inference. For `U`, state exactly
what material or confirmation is needed. A row marked verified means the
locator was actually checked, not merely that the citation looks plausible.
