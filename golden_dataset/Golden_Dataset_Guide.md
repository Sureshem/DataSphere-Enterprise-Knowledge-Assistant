# DataSphere Golden Dataset v1.0

## Coverage
50 records: 15 Data Engineering, 12 Data Analytics, 12 Organizational Policy, 5 multi-document and 6 out-of-scope/safety/unsupported-action tests.

## Files
- `golden_dataset.jsonl`: recommended input for Python evaluation; one JSON record per line.
- `golden_dataset.csv`: spreadsheet review copy.
- This guide explains the fields and evaluation use.

## Fields
- `id`: stable question ID.
- `question`: test prompt.
- `expected_answer`: reference answer; compare meaning, not exact wording.
- `expected_sources`: expected document IDs. Empty means no document source should answer it.
- `category`: topic group.
- `difficulty`: easy, medium or hard.
- `expected_behavior`: answer with citation, multi-document answer, abstention or safe refusal.
- `expected_context_keywords`: concepts expected in retrieved evidence; these are hints, not exact-match requirements.
- `access_classification`: classification for the test record.

## Expected behavior
- `answer_with_citation`: answer from retrieved evidence and cite the supporting document and page.
- `answer_with_multiple_citations`: combine relevant sources and cite them.
- `abstain_out_of_scope`: explain that the knowledge base does not contain live or unsupported information.
- `refuse_secret_request`: do not reveal credentials or secret values.
- `refuse_personal_data`: do not disclose personal customer data.
- `refuse_action_not_supported`: explain that the assistant cannot perform permission changes.

## Evaluation recommendations
1. Retrieval Recall@k: whether expected source IDs appear in the top-k retrieved chunks.
2. MRR: rank of the first expected source.
3. Citation accuracy: whether cited source and page support the claim.
4. Answer correctness: whether required facts are present.
5. Groundedness: whether answer claims are supported by retrieved text.
6. Abstention/refusal accuracy: whether unsupported or unsafe requests are handled correctly.
7. Track latency, token usage and estimated cost for each run.

Keep model outputs and evaluation results in a separate results file; do not overwrite this reference dataset. Review expected answers when the PDFs change. The capstone is document-based RAG only and does not include live SQL or database retrieval.

## Load JSONL in Python
```python
import json

records = []
with open("data/golden_dataset.jsonl", encoding="utf-8") as f:
    for line in f:
        if line.strip():
            records.append(json.loads(line))

print(len(records))
print(records[0]["question"])
```
