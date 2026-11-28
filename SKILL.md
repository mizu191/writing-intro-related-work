---
name: writing-intro-related-work
description: >
  Draft, reorganize, or audit a research paper's Introduction, Related Work,
  research gap, contributions, and their citations. Use for requests such as
  “写引言”, “整理/分组相关工作”, “补引用”, “核对贡献”, “rewrite the
  introduction”, or citation-to-claim verification. Produces editable prose
  plus a claim-to-source ledger and result.json, without inventing references,
  results, gaps, or metadata. Not for writing Methods, Results, or Discussion.
---

# Source-grounded Introduction and Related Work

Write text that a reviewer can audit. The paper PDF, supplied notes, and case
files are the factual boundary. Prefer a supported narrow statement over a
broad impressive one. Do not turn a plausible research narrative into a fact.

## 1. Read the contract before the literature

At runtime, read the actual `/input/task.md`, `/input/case.json`, and listed
material files. If names differ, discover them rather than assuming this
layout. The task brief controls the requested section, audience, language,
length, citation style, editing operation, output format, and `output_contract`.

Resolve conflicts explicitly: the task brief controls deliverable form; the
paper and cited sources control factual content. Never reconstruct a paper from
its title, filename, discipline label, or prior knowledge. Read only enough of
the source to support the requested claim; an abstract supports only claims
present in that abstract.

If an editable Office or diagram deliverable is requested, also produce the
required rendered PDF/PNG preview. Otherwise use editable Markdown and JSON.

## 2. Save a usable partial result early

Work under `/app/work`; put final artifacts in the task-specified output
directory (normally `/app/output`). After the first evidence pass, save a
clearly partial `draft.md`, `evidence.md`, and `result.json`, then improve them
in place. Do not wait until the final minute to create deliverables.

Under limited time or model calls, prioritize in this order:
1. requested manuscript text and every `output_contract` field;
2. support for numbers, comparisons, cited-work conclusions, and contributions;
3. explicit `missing` and `uncertainty` records;
4. style polishing and optional retrieval.

Stop repeated retrieval after one failed retry for the same source. Do not
exhaust the budget trying to make incomplete material look complete.

## 3. Build the evidence base before drafting

Assign stable source IDs from the material, for example `P` for this paper,
`R03` for its third reference, `N2` for a supplied note, and `F2`/`T1` for its
figures/tables. Record an exact locator whenever available: page, section,
figure/table, paragraph, or a short source phrase.

Create two compact inventories in `evidence.md`:

- **This study:** problem, setting, method, data, comparisons, results,
  limitations, and contribution candidates. Each result keeps its metric,
  numerical value, dataset/setting, and locator.
- **Cited works:** only works needed for the requested argument. For each,
  record bibliographic fields present in the material, research setting,
  technical route, supported conclusion, assumptions/scope, and stated or
  directly evidenced limitation.

Distinguish these evidence classes in the ledger:

- `P`: a claim about this paper, tied to its own text/figure/table.
- `L`: a claim about prior literature, tied to the cited work or supplied note.
- `I`: an inference by the present authors, with its premises listed.
- `U`: unresolved because material is missing, unreadable, or conflicting.

A secondary description in this paper is not proof that you read the cited
original. If only that description is available, attribute it explicitly (for
example, “X et al. report …”, supported by the supplied material) and do not
add conditions or limitations that are not present.

## 4. Plan a connected argument

Unless the task specifies another structure, connect four parts. They may be
paragraphs within one Introduction rather than four literal headings.

### Background — establish the concrete problem

Move from the actual research context to the specific object, technical
constraint, and unresolved problem. Explain why that problem matters in the
paper's own setting. Avoid unsupported trend claims such as “近年来受到广泛
关注”, “with the rapid development of …”, and bare importance assertions.
Every field fact or number needs a source.

### Related work — compare routes on shared dimensions

Group by the dimension that exposes a real choice in this paper: problem
setting, method/technical route, supervision or data assumptions, or evaluation
setting. State the grouping criterion once, then compare works **within each
group on the same dimensions**: input/assumptions, mechanism, supported result,
strength, cost, and limitation.

Do not write a chronological catalog or concatenate abstracts. Do not cite a
work merely because it appears in the reference list. Include the works needed
to establish the field's main routes, the closest alternatives, and recent
relevant work **present in the supplied material**. Unused references may be
omitted from the new prose; record removals when editing an existing draft.

### Research gap — derive, do not declare

Each gap must have a visible chain:

`cited evidence → shared limitation / uncovered setting / conflicting findings
→ unresolved problem → this study's corresponding response`

A limitation is not automatically a valuable gap: explain its consequence for
the stated problem. If the evidence supports only a narrower gap, narrow the
claim. If no defensible gap can be derived, say so in `uncertainty`; do not
manufacture novelty from absence in an incomplete reference set.

### Contributions — align claims with actual evidence

Write 2–5 checkable contributions when the task requests them. Each item links
to a method section, figure, table, experiment, or formal result in this paper.
Preserve dataset, baseline, metric, condition, and direction of improvement.
Do not convert a relative result into “state of the art”, a single dataset into
general superiority, or a proposed mechanism into an experimentally proven
causal effect.

Future work, aspirations, and unsupported explanations are not contributions.
If a plausible contribution lacks evidence, downgrade it or record it as `U`.

## 5. Draft with citations attached to claims

Write the required language, genre, length, and citation style. Put citations
immediately after the smallest clause they support. One citation need not
support an entire paragraph; a multi-citation cluster must not hide which work
supports which comparison.

Use author–year or numbered citations exactly as requested. If unspecified,
choose the style already used by the material; otherwise use author–year and
record the choice. Preserve metadata as supplied. Missing author, year, venue,
or DOI remains missing and appears in `missing`; never complete it from memory.

Use search tools only when the task permits and the information is necessary.
Distinguish metadata verification from evidence for a scientific claim: a
search-result record may verify a DOI but not an experiment or limitation.
Record retrieved URL/DOI and what it verified. Do not add new scientific facts
or references from snippets alone.

For Chinese academic prose, use impersonal formulations such as “本文” and
“本研究”, precise transitions, and evidence-calibrated verbs (“表明” for
reported evidence, “初步表明” for preliminary results, “有望” for prospects).
For English, use the target venue's conventions when supplied. Do not add
promotional adjectives or decorative metaphors.

When revising an existing draft, retain supported text, make targeted changes,
and record substantive additions, deletions, and weakened/strengthened claims
with reasons. Do not silently remove conflicting or unfavorable evidence.

## 6. Audit separately from writing

Run a second pass over the artifacts, using
`assets/templates/evidence_ledger.md` and
`assets/templates/argument_matrices.md` as needed. Check:

1. **Contract:** requested sections, language, length, format, and all original
   `output_contract` fields are present.
2. **Claim support:** every number and factual/comparative claim maps to `P`,
   `L`, or an explicitly marked `I`; unresolved items are `U`.
3. **Citation identity:** every citation resolves to exactly one supplied
   reference; no invented metadata; no citation is required to support more
   than its source states.
4. **Paraphrase fidelity:** prior-work conclusions retain their conditions,
   direction, scope, and limitations.
5. **Comparison quality:** groups have explicit criteria and compare at least
   two relevant works on shared dimensions where the material permits.
6. **Gap logic:** every gap names its premises and links to a contribution;
   absence of evidence is not presented as proof of novelty.
7. **Contribution evidence:** every contribution points to actual paper
   evidence and has the same scope as the result.
8. **Coverage:** main routes, closest works, and material-provided recent work
   needed for the argument are covered, without forcing every reference in.
9. **No unsupported additions:** remove content outside the material, or move
   a necessary authors' interpretation to an explicitly marked `I` statement.

If a failure cannot be fixed from the available evidence, keep an honest
partial artifact and document the limitation instead of concealing it.

## 7. Output contract

Write the task-requested manuscript (default `draft.md`), `evidence.md`, and
`result.json`. In `result.json`, reproduce **all original `output_contract`
fields and the original `case_id`**, adding fields only when allowed. When no
more specific contract exists, use:

```json
{
  "case_id": "<actual input case_id>",
  "status": "complete | partial | failed",
  "main_result": "draft.md",
  "sources": "evidence.md",
  "uncertainty": ["<specific item, affected claim, and needed confirmation>"],
  "change_log": ["<substantive change and reason>"],
  "missing": ["<specific missing material or metadata>"],
  "notes": "<citation style, retrieval limits, and preview paths if any>"
}
```

Use `complete` only when the required deliverable and mandatory fields exist
and the audit found no unresolved material issue. Use `partial` when usable
text exists but evidence, material, or requested scope is incomplete. Use
`failed` when no usable requested artifact could be produced; explain why.
`status` is not a quality score. Never fabricate benchmark results, runtime,
model calls, or source access.

Optionally run the mechanical checker, resolving it relative to this SKILL.md,
not the current working directory:

```bash
python3 <skill-dir>/scripts/audit_draft.py --output-dir /app/output
```

It checks structure and selected citation patterns only; it cannot verify
scientific fidelity. Read its warnings and correct real issues, but do not
change accurate prose merely to silence a heuristic.

## 8. Failure handling

| Condition | Required response |
|---|---|
| PDF unreadable or material missing | Extract what is readable, record the exact gap, and mark `partial`; do not reconstruct. |
| Reference library empty | Write only supported prose; record that citation coverage cannot be established. |
| Citation original unavailable | Restrict claims to the supplied description and disclose that limitation. |
| Sources conflict | Report the conflict and affected claim; do not choose silently. |
| Format or venue unspecified | Use the material's existing style or the documented default; record the choice. |
| Language switch or bilingual request | Keep claim IDs and source bindings aligned across versions. |
| Gap or contribution lacks evidence | Narrow or omit it and record the decision. |
| Existing valid draft | Preserve it; make traceable targeted edits rather than replacing wholesale. |
| Tool or budget failure | Save current artifacts with honest status and resume from them if possible. |
