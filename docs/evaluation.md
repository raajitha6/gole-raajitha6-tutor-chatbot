# GOLE Tutor Chatbot- Evaluation

## Evaluation Setup
- Questions in evaluation set: 50
- Questions tested: 20
- Baseline: Qwen2:7B with dense retrieval
- Improved: Qwen3.5:4B with hybrid retrieval (dense + BM25 + RRF)

## Scoring
- Correct = 1
- Partial = 0.5
- Incorrect = 0

**Answer Accuracy**

$$
\frac{C + 0.5P}{N}\times100
$$

**Citation Accuracy**

$$
\frac{\text{Source Matches}}{\text{Citation Questions}}\times100
$$

**Conversion Accuracy**

$$
\frac{\text{Correct Conversions}}{\text{Tested Conversions}}\times100
$$

## Results

| Metric | Baseline | Improved |
|---|---:|---:|
| Correct answers | 16 | 17 |
| Partial answers | 2 | 2 |
| Incorrect answers | 2 | 1 |
| Weighted answer accuracy | 85% | 90% |
| Strict accuracy | 80% | 85% |
| Citation source matching | 92.86% | 85.71% |
| Conversion accuracy | 100% | 100% |

## Hallucination and Error Log

| Question | Issue | Observation |
|---|---|---|
| Q01 | Missing full form | Unresolved |
| Q11 | Incorrect stroke count | Hybrid regression |
| Q22 | Incorrect pronunciation order | Improved with hybrid |
| Q29 | Formal alphabet not retrieved | Unresolved |
| Q48 | Unrelated answer after refusal | Corrected with hybrid |

## Conclusion

The improved configuration achieved 90% weighted answer accuracy compared with 85% for the baseline. Conversion accuracy remained 100% across the three tested conversion questions. Citation source matching decreased from 92.86% to 85.71%.

## Limitations
- Only 20 of the 50 evaluation questions were tested.
- Conversion accuracy is based on three test cases.
- Answer scoring was performed manually.
- Citation accuracy measures expected source URL matching, not claim-level verification.
- The comparison changes both the LLM and retrieval method, so the improvement cannot be attributed to either change independently.