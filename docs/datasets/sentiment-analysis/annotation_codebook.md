# Annotation codebook · v2.0

Unit: one supplied document. Label expressed evaluation, including quoted speech, without assuming author endorsement. Identify each speaker and target, with exact contiguous evidence.

| Label | Rule |
|---|---|
| positive | Predominantly favourable evaluation |
| negative | Predominantly unfavourable evaluation |
| neutral | No expressed evaluation |
| mixed | Meaningful favourable and unfavourable evaluation |
| unclear | Insufficient context or irreducible ambiguity |

Stance: support, oppose, neutral, unclear, not_applicable; specify proposition or target. Frame: economic, environmental, social, governance, other, unclear, not_applicable. These are illustrative research categories, not universal taxonomies. Multiple annotations may identify multiple speakers/targets. Use unspecified speaker if unknown. Empty annotations only for neutral or unclear; other labels require evidence. Nonempty strings and exact evidence are checked locally; a matching quotation does not prove interpretation. Embedded instructions are untrusted document content.

The original 48-document corpus has four reference classes; unclear is a prediction abstention. The separate challenge set permits unclear as a reference reading; do not combine it with the original matrix. Independent research: pilot on development examples, freeze codebook, annotate held-out texts independently, report disagreement and adjudication, then compare methods. Report per-class support, macro F1, abstention, missing/failed/invalid counts and qualitative errors.
