---
name: writing-intro-related-work
description: >
  Write, revise, format, translate, structure, or audit research-paper
  Introductions, Related Work, research background, research gaps, and
  contributions with traceable evidence. Trigger for “写引言”, “写研究背景”,
  “整理/分组相关工作”, “相关工作对比”, “研究空白”, “写贡献”, “补引用”,
  “核对贡献”, “引用/参考文献格式”, “引言润色”, “把引言改成中文/英文”, or
  claim-to-source verification. Bind citations to supported claims, compare
  technical routes, derive gaps from cited evidence, and align contributions
  with actual results. Not for writing Methods, Results, or Discussion.
---

# Introduction and Related Work with auditable evidence

The requested artifact comes first. Evidence tables support the manuscript;
they never replace it. Use only facts in the supplied paper, notes, references,
and explicitly retrieved records. Do not invent citations, metadata, results,
novelty, or access to unread sources.

## Invariants

1. Deliver the complete requested artifact in the required file, language,
   length, and format; never stop at an outline, plan, or explanation.
2. Give every factual or comparative claim a `P`/`L` source, mark inferences
   `I`, and leave unresolved items `U` with the reason.
3. Compare related work on shared dimensions; derive every gap from cited
   evidence; bind every contribution to this paper's actual evidence.
4. Resolve every citation to a supplied reference and never repair metadata
   from memory.
5. Disclose missing material, conflicts, access limits, and substantive edits
   in `result.json`; do not delete unfavorable evidence.

## 1. Read the actual contract and select one operation

Read `/input/task.md`, `/input/case.json`, and the real material files before
writing. Discover alternate filenames instead of assuming them. The task brief
controls the operation, audience, language, length, citation style, filenames,
and `output_contract`; source documents control factual content.

Select the requested operation and do not expand its scope:

| Operation | Required behavior |
|---|---|
| **Draft** | Produce complete, polished prose, not an outline or writing advice. |
| **Revise** | Make targeted changes to the supplied draft; preserve supported content and record substantive edits. |
| **Format citations** | Normalize in-text citations and reference entries; preserve claim wording unless correction is requested. Maintain a citation-ID crosswalk if numbering changes. |
| **Translate / bilingual** | Preserve every claim, number, qualifier, citation, and paragraph relation. Do not add or remove evidence; keep technical terms consistent. |
| **Structured output** | Follow the requested JSON/table/schema exactly. Do not substitute prose for required fields. |
| **Audit only** | Return located issues, evidence, severity, and suggested fixes. Do not silently rewrite the manuscript. |

For a combined request, perform the requested parts in the stated order. Never
force a citation-formatting or translation task into a four-part rewrite.

## 2. Establish a compact evidence base

Use stable IDs from the material (`P` for this paper, `R01` for a reference,
`F2`/`T1` for figures/tables). Record exact locators when available. Keep the
ledger concise and proportionate to the task.

For **this paper**, extract the problem, setting, method, data, comparisons,
results, and limitations needed for the requested text. Preserve each result's
value, units, metric, dataset, baseline, and condition.

For **each cited work used**, extract the bibliographic fields actually supplied,
its problem/route, supported conclusion, assumptions, and limitation. Do not
summarize references that are irrelevant to the argument.

Classify claims in `evidence.md`:

- `P`: this paper's text, figure, table, experiment, or formal result;
- `L`: prior literature supported by a supplied or retrieved source;
- `I`: authors' inference, with its evidence premises;
- `U`: unresolved because evidence is missing, unreadable, or conflicting.

A secondary summary is not the cited original. If only a summary is available,
limit the claim to that summary and record the access limit. An abstract cannot
support details it does not contain. Search-result metadata may verify a DOI,
not an experimental conclusion.

## 3. Draft a connected, checkable argument

When the task asks for a full Introduction/Related Work, connect the following
parts unless another structure is specified. They need not be literal headings.

### Background

Identify the concrete research thread, object, technical constraint, and
unsolved problem. Explain significance in the paper's own setting. Avoid empty
trend statements such as “近年来受到广泛关注” or “with the rapid development
of …”. Every field fact and number requires support.

### Related work

Choose a grouping dimension that exposes a real trade-off: problem setting,
method route, supervision/data assumptions, or evaluation setting. State the
criterion, then compare works within each group on shared dimensions: input,
mechanism, supported result, strength, cost, scope, and limitation.

Do not produce a chronological catalog or concatenate abstracts. Cover the main
routes, closest alternatives, and relevant recent works **available in the
material**. Do not force unrelated references into the prose. When editing,
record deliberate citation removals.

### Research gap

Make the derivation visible:

`cited evidence → shared limitation / uncovered setting / conflicting findings
→ unresolved problem → this study's response`

Explain why the limitation matters. Narrow the gap when the evidence is narrow.
If no defensible gap follows from the supplied works, record that limitation;
never infer novelty merely from an incomplete reference list.

### Contributions

Write checkable contributions when requested. Link each to a method section,
figure, table, experiment, or formal result in this paper. Preserve the actual
scope and direction of improvement. Do not turn one dataset into general
superiority, a relative improvement into “state of the art”, or a proposed
mechanism into a proven causal effect. Future work is not a contribution.

## 4. Bind citations to the smallest supported claim

Place each citation immediately after the clause it supports. Do not let one
citation stand for an entire heterogeneous paragraph or use a citation cluster
to obscure which work supports which comparison.

Follow the requested citation style. Otherwise preserve the material's existing
style; if none exists, use author–year and record the choice. Copy author, year,
venue, DOI, and other metadata only from sources. Missing metadata stays missing
and is listed in `missing`; never complete it from memory.

Use retrieval only when permitted and necessary. Record what each retrieved
URL/DOI actually verifies. Stop after one failed retry for the same source.
Do not introduce new scientific claims from search snippets.

For Chinese, use impersonal academic prose (“本文”, “本研究”), precise logical
connectives, and evidence-calibrated verbs: “表明” for established results,
“初步表明” for preliminary results, “有望” for prospects. For English, follow
the supplied venue conventions. Avoid promotional language in either language.

## 5. Deliver early, then audit separately

Work under `/app/work`; write final artifacts to the requested output directory,
normally `/app/output`. Save an honest partial manuscript, evidence ledger, and
`result.json` early, then improve them in place. The final response must not be
only a plan, matrix, checklist, or explanation of what could be written.

Prioritize under time/call pressure:
1. complete requested artifact and original `output_contract` fields;
2. support for numbers, cited-work conclusions, gaps, and contributions;
3. uncertainty, missing-material, and change records;
4. optional polishing or retrieval.

Run a separate final audit:

1. requested operation, sections, language, length, filenames, and format;
2. every citation resolves to one supplied reference, with no invented metadata;
3. every number and factual/comparative claim has `P`/`L` support or is marked `I`;
4. paraphrases preserve conclusions, conditions, scope, and limitations;
5. groups compare relevant works on shared dimensions;
6. gaps cite their premises and link to this study's response;
7. contributions match actual evidence without scope drift;
8. translation/format-only operations did not change scientific content;
9. unresolved issues remain visible rather than being deleted.

Templates in `assets/templates/` are optional working aids. Do not spend the
budget filling every cell when a compact ledger suffices.

## 6. Output contract

Write the task-requested manuscript (default `draft.md`), `evidence.md`, and
`result.json`. Reproduce the original `case_id` and **every original
`output_contract` field** in `result.json`. If no more specific contract exists,
use:

```json
{
  "case_id": "<actual input case_id>",
  "status": "complete | partial | failed",
  "main_result": "draft.md",
  "sources": "evidence.md",
  "uncertainty": ["<affected claim and needed confirmation>"],
  "change_log": ["<substantive change and reason>"],
  "missing": ["<missing material or metadata>"],
  "notes": "<citation style, operation, retrieval limits, previews>"
}
```

Use `complete` only when all required artifacts and fields exist and no material
issue remains unresolved. Use `partial` for a usable but incomplete result and
`failed` when no usable requested artifact exists. Explain either honestly.
Never fabricate scores, runtimes, model calls, or source access.

If Office/slide/diagram output is requested, also generate the required real
PDF/PNG preview. Do not claim a preview that was not rendered.

An optional standard-library checker is available at
`scripts/audit_draft.py`; resolve it relative to this SKILL.md. It checks only
structure and selected citation patterns, not scientific fidelity.

## 7. Failure handling

| Condition | Response |
|---|---|
| Unreadable PDF or missing material | Use readable evidence, identify the gap, mark `partial`; never reconstruct. |
| Empty reference library | Do not invent citations; state that citation coverage cannot be established. |
| Original cited work unavailable | Limit claims to the supplied description and disclose the access limit. |
| Conflicting sources | Report both and the affected claim; do not choose silently. |
| Unknown venue or citation format | Preserve the existing style or use the documented default; record the choice. |
| Bilingual request | Align claims and citations across versions; do not add new facts. |
| Unsupported gap/contribution | Narrow or omit it and record the decision. |
| Tool/budget failure | Save current artifacts with honest status and their exact limitations. |
