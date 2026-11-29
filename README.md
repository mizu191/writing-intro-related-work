# writing-intro-related-work

Source-grounded drafting and verification for research-paper Introductions,
Related Work, research gaps, contributions, and citation-to-claim alignment.

## Responsibility and boundary

Use this Skill for requests such as “写引言”, “整理相关工作”, “补引用”,
“核对贡献”, or “rewrite the introduction”. It addresses five recurring failure
modes: unsupported background padding, chronological abstract concatenation,
gaps not derivable from the cited literature, contributions whose scope exceeds
the results, and citations that cannot be traced to a supplied reference.

It does not write Methods, Results, or Discussion, and it does not invent
sources, bibliographic fields, numerical results, evaluation scores, or access
to an unread original.

## Supported operations

The task brief selects the operation: new drafting, targeted revision, citation
formatting, bilingual conversion, structured output, or audit-only review. The
Skill does not turn every request into a full rewrite. In particular, citation
formatting preserves the scientific prose, bilingual conversion preserves all
claims and qualifiers, and audit-only mode returns located issues without
silently editing the manuscript.

## Inputs

At evaluation or runtime, read the actual task brief, case JSON, and material
files. The expected paths are `/input/task.md` and `/input/case.json` when those
exist. The task brief controls the deliverable and `output_contract`; the paper
and cited sources control factual content.

## Outputs

Unless the case specifies otherwise, produce:

- `draft.md`: editable manuscript text in the requested language, length, and
  citation style;
- `evidence.md`: source inventory, this-study evidence, prior-work evidence,
  claim-to-source ledger, and any needed gap/contribution matrices;
- `result.json`: original `case_id`, every original `output_contract` field,
  honest status, artifact paths, uncertainty, missing material, and change log.

Save partial artifacts early and improve them in place. Office/diagram outputs
also require actual rendered PDF/PNG previews when requested by the runtime
contract.

## Method

1. Read the contract and inventory the actual material.
2. Assign stable source IDs and record exact locators.
3. Separate this-paper facts (`P`), literature facts (`L`), authors' inferences
   (`I`), and unresolved claims (`U`).
4. Compare related work within explicit groups and on shared dimensions.
5. Derive each gap through evidence premises and link it to a contribution.
6. Map every contribution to this paper's method, figure, table, experiment,
   or formal result, retaining dataset, metric, baseline, and scope.
7. Draft, then audit claim support, paraphrase fidelity, citation identity,
   coverage, and output completeness in a separate pass.

The rules and exception table are in `SKILL.md`.

## Reusable resources

- `assets/templates/evidence_ledger.md`: source and claim traceability tables.
- `assets/templates/argument_matrices.md`: grouping, gap, and contribution
  matrices.
- `assets/templates/manuscript_blueprint.md`: a paragraph-purpose, evidence,
  citation, and transition plan used only for full drafting tasks.
- `scripts/audit_draft.py`: read-only structural checker using only the Python
  3 standard library. Resolve it relative to the loaded `SKILL.md`.

Example invocation:

```bash
python3 <skill-dir>/scripts/audit_draft.py --output-dir /app/output
```

To check numeric citations against an actual supplied reference list:

```bash
python3 <skill-dir>/scripts/audit_draft.py \
  --output-dir /app/output --references /app/work/references.txt
```

`--references` accepts a UTF-8 text list beginning with `[1]`/`1.` entries, or
a JSON list/object with `id`, `key`, or `number` fields. `--case-json` may point
to the real case JSON to check the keys of a dictionary-valued
`output_contract`. The checker is a mechanical aid, not scientific validation.

## Minimal illustrative example

Input (example only): “将所附论文的相关工作按方法路线重写为中文，保留已有
引用，并标出无法确认的内容。”

Illustrative `result.json`:

```json
{
  "case_id": "demo-case-01",
  "status": "partial",
  "main_result": "draft.md",
  "sources": "evidence.md",
  "uncertainty": [
    "GAP-1 depends on the supplied secondary description of R03; the original was not available."
  ],
  "change_log": [
    "Reorganized R01–R03 by supervision assumption rather than publication year.",
    "Narrowed C-1 to dataset D because no cross-dataset result was supplied."
  ],
  "missing": ["R03 venue is absent from the supplied reference list."],
  "notes": "Chinese; retained the source's author-year citation style. Example only."
}
```

This is an interface example, not a formal case result or evidence of a score.

## Compatibility and maintenance

The instructions support Chinese and English, author-year and numeric styles,
new drafting and targeted revision. No third-party package is required for the
optional checker. Keep `SKILL.md`, templates, and the checker on the same
version; update the checker when the artifact names or output contract change.
