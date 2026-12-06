# Retrieval-augmented generation evaluation report

- Corpus: **15** documents | Evaluation set: **40** questions
- Embedder: `tfidf` | Index: `numpy` | Judge: `local`
- Bootstrap resamples: 10,000 | Permutations: 20,000 | Significance level: 0.05

## Headline

- **recall@5**, `baseline` vs `large_chunks`: no significant difference (delta=+0.0000; p=1.0000)
- **recall@5**, `baseline` vs `low_dim`: no significant difference (delta=-0.0375; p=0.4960)

## Configurations

| Configuration | Chunk size | Overlap | Top-k | Embedder | Chunks indexed |
| --- | ---: | ---: | ---: | --- | ---: |
| `baseline` | 55 | 12 | 12 | `tfidf(svd_dim=None)` | 30 |
| `large_chunks` | 110 | 20 | 12 | `tfidf(svd_dim=None)` | 15 |
| `low_dim` | 55 | 12 | 12 | `tfidf(svd_dim=8)` | 30 |

## Per-configuration metrics (mean with 95% bootstrap CI)

### `baseline`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.8750 | [0.7750, 0.9750] |
| recall@1 | 0.7583 | [0.6458, 0.8625] |
| ndcg@1 | 0.8750 | [0.7750, 0.9750] |
| hit_rate@1 | 0.8750 | [0.7750, 0.9750] |
| precision@3 | 0.3833 | [0.3333, 0.4333] |
| recall@3 | 0.9125 | [0.8375, 0.9750] |
| ndcg@3 | 0.8896 | [0.8138, 0.9516] |
| hit_rate@3 | 0.9750 | [0.9250, 1.0000] |
| precision@5 | 0.2450 | [0.2150, 0.2800] |
| recall@5 | 0.9500 | [0.8875, 1.0000] |
| ndcg@5 | 0.9074 | [0.8363, 0.9624] |
| hit_rate@5 | 0.9750 | [0.9250, 1.0000] |
| mrr | 0.9250 | [0.8542, 0.9833] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.2590 | [0.2252, 0.2945] |
| context_utilization | 0.0525 | [0.0494, 0.0559] |

### `large_chunks`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.8250 | [0.7000, 0.9250] |
| recall@1 | 0.7083 | [0.5875, 0.8250] |
| ndcg@1 | 0.8250 | [0.7000, 0.9250] |
| hit_rate@1 | 0.8250 | [0.7000, 0.9250] |
| precision@3 | 0.3917 | [0.3417, 0.4417] |
| recall@3 | 0.9250 | [0.8500, 0.9875] |
| ndcg@3 | 0.8768 | [0.8017, 0.9404] |
| hit_rate@3 | 0.9750 | [0.9250, 1.0000] |
| precision@5 | 0.2450 | [0.2150, 0.2800] |
| recall@5 | 0.9500 | [0.8875, 1.0000] |
| ndcg@5 | 0.8887 | [0.8177, 0.9479] |
| hit_rate@5 | 0.9750 | [0.9250, 1.0000] |
| mrr | 0.9000 | [0.8250, 0.9625] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.2465 | [0.2153, 0.2795] |
| context_utilization | 0.0325 | [0.0316, 0.0337] |

### `low_dim`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.8000 | [0.6750, 0.9250] |
| recall@1 | 0.6833 | [0.5542, 0.8000] |
| ndcg@1 | 0.8000 | [0.6750, 0.9250] |
| hit_rate@1 | 0.8000 | [0.6750, 0.9250] |
| precision@3 | 0.3833 | [0.3333, 0.4333] |
| recall@3 | 0.9042 | [0.8208, 0.9750] |
| ndcg@3 | 0.8576 | [0.7665, 0.9330] |
| hit_rate@3 | 0.9500 | [0.8750, 1.0000] |
| precision@5 | 0.2550 | [0.2250, 0.2850] |
| recall@5 | 0.9875 | [0.9625, 1.0000] |
| ndcg@5 | 0.8945 | [0.8279, 0.9510] |
| hit_rate@5 | 1.0000 | [1.0000, 1.0000] |
| mrr | 0.8767 | [0.7917, 0.9500] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1479 | [0.1152, 0.1829] |
| context_utilization | 0.0593 | [0.0553, 0.0634] |

## Pairwise comparisons

Each pair is evaluated on the same questions. The difference is config A minus config B; the p-value comes from a two-sided paired permutation test.

### `baseline` vs `large_chunks`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.8750 | 0.8250 | +0.0500 | [0.0000, 0.1250] | 0.5010 | no significant difference (delta=+0.0500; p=0.5010) |
| recall@1 | 0.7583 | 0.7083 | +0.0500 | [0.0000, 0.1250] | 0.5010 | no significant difference (delta=+0.0500; p=0.5010) |
| ndcg@1 | 0.8750 | 0.8250 | +0.0500 | [0.0000, 0.1250] | 0.5010 | no significant difference (delta=+0.0500; p=0.5010) |
| hit_rate@1 | 0.8750 | 0.8250 | +0.0500 | [0.0000, 0.1250] | 0.5010 | no significant difference (delta=+0.0500; p=0.5010) |
| precision@3 | 0.3833 | 0.3917 | -0.0083 | [-0.0250, 0.0000] | 1.0000 | no significant difference (delta=-0.0083; p=1.0000) |
| recall@3 | 0.9125 | 0.9250 | -0.0125 | [-0.0375, 0.0000] | 1.0000 | no significant difference (delta=-0.0125; p=1.0000) |
| ndcg@3 | 0.8896 | 0.8768 | +0.0128 | [-0.0186, 0.0494] | 0.5006 | no significant difference (delta=+0.0128; p=0.5006) |
| hit_rate@3 | 0.9750 | 0.9750 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| precision@5 | 0.2450 | 0.2450 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| recall@5 | 0.9500 | 0.9500 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| ndcg@5 | 0.9074 | 0.8887 | +0.0187 | [-0.0066, 0.0528] | 0.3769 | no significant difference (delta=+0.0187; p=0.3769) |
| hit_rate@5 | 0.9750 | 0.9750 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| mrr | 0.9250 | 0.9000 | +0.0250 | [-0.0083, 0.0708] | 0.5010 | no significant difference (delta=+0.0250; p=0.5010) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.2590 | 0.2465 | +0.0125 | [0.0023, 0.0243] | 0.0276 **\*** | baseline is significantly better (delta=+0.0125; p=0.0276) |
| context_utilization | 0.0525 | 0.0325 | +0.0201 | [0.0169, 0.0235] | <0.0001 **\*** | baseline is significantly better (delta=+0.0201; p=0.0000) |

### `baseline` vs `low_dim`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.8750 | 0.8000 | +0.0750 | [-0.0500, 0.2000] | 0.4515 | no significant difference (delta=+0.0750; p=0.4515) |
| recall@1 | 0.7583 | 0.6833 | +0.0750 | [-0.0375, 0.2000] | 0.2945 | no significant difference (delta=+0.0750; p=0.2945) |
| ndcg@1 | 0.8750 | 0.8000 | +0.0750 | [-0.0500, 0.2000] | 0.4515 | no significant difference (delta=+0.0750; p=0.4515) |
| hit_rate@1 | 0.8750 | 0.8000 | +0.0750 | [-0.0500, 0.2000] | 0.4515 | no significant difference (delta=+0.0750; p=0.4515) |
| precision@3 | 0.3833 | 0.3833 | +0.0000 | [-0.0333, 0.0333] | 0.7426 | no significant difference (delta=+0.0000; p=0.7426) |
| recall@3 | 0.9125 | 0.9042 | +0.0083 | [-0.0500, 0.0750] | 0.8734 | no significant difference (delta=+0.0083; p=0.8734) |
| ndcg@3 | 0.8896 | 0.8576 | +0.0320 | [-0.0355, 0.1091] | 0.4262 | no significant difference (delta=+0.0320; p=0.4262) |
| hit_rate@3 | 0.9750 | 0.9500 | +0.0250 | [0.0000, 0.0750] | 1.0000 | no significant difference (delta=+0.0250; p=1.0000) |
| precision@5 | 0.2450 | 0.2550 | -0.0100 | [-0.0300, 0.0100] | 0.6215 | no significant difference (delta=-0.0100; p=0.6215) |
| recall@5 | 0.9500 | 0.9875 | -0.0375 | [-0.1125, 0.0250] | 0.4960 | no significant difference (delta=-0.0375; p=0.4960) |
| ndcg@5 | 0.9074 | 0.8945 | +0.0128 | [-0.0492, 0.0780] | 0.7042 | no significant difference (delta=+0.0128; p=0.7042) |
| hit_rate@5 | 0.9750 | 1.0000 | -0.0250 | [-0.0750, 0.0000] | 1.0000 | no significant difference (delta=-0.0250; p=1.0000) |
| mrr | 0.9250 | 0.8767 | +0.0483 | [-0.0233, 0.1275] | 0.2607 | no significant difference (delta=+0.0483; p=0.2607) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.2590 | 0.1479 | +0.1110 | [0.0891, 0.1352] | <0.0001 **\*** | baseline is significantly better (delta=+0.1110; p=0.0000) |
| context_utilization | 0.0525 | 0.0593 | -0.0067 | [-0.0118, -0.0017] | 0.0135 **\*** | low_dim is significantly better (delta=-0.0067; p=0.0135) |

**\*** marks a statistically significant difference at the 0.05 level.

## Statistical power and minimum detectable effects

For each requested configuration pair, the table reports a 80% power minimum detectable effect (MDE) using the observed standard deviation of paired per-question differences and a two-sided normal approximation at the configured alpha. Values are in each metric's native 0–1 scale. This is an approximation for interpretation, not a post-hoc claim that a non-significant result proves equivalence.

| Pair | Metric | n | Paired SD | MDE (80% power) |
| --- | --- | ---: | ---: | ---: |
| `baseline` vs `large_chunks` | precision@1 | 40 | 0.2207 | 0.0978 |
| `baseline` vs `large_chunks` | recall@1 | 40 | 0.2207 | 0.0978 |
| `baseline` vs `large_chunks` | ndcg@1 | 40 | 0.2207 | 0.0978 |
| `baseline` vs `large_chunks` | hit_rate@1 | 40 | 0.2207 | 0.0978 |
| `baseline` vs `large_chunks` | precision@3 | 40 | 0.0527 | 0.0233 |
| `baseline` vs `large_chunks` | recall@3 | 40 | 0.0791 | 0.0350 |
| `baseline` vs `large_chunks` | ndcg@3 | 40 | 0.1129 | 0.0500 |
| `baseline` vs `large_chunks` | hit_rate@3 | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `large_chunks` | precision@5 | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `large_chunks` | recall@5 | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `large_chunks` | ndcg@5 | 40 | 0.1013 | 0.0449 |
| `baseline` vs `large_chunks` | hit_rate@5 | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `large_chunks` | mrr | 40 | 0.1337 | 0.0592 |
| `baseline` vs `large_chunks` | faithfulness | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `large_chunks` | answer_relevance | 40 | 0.0362 | 0.0160 |
| `baseline` vs `large_chunks` | context_utilization | 40 | 0.0107 | 0.0047 |
| `baseline` vs `low_dim` | precision@1 | 40 | 0.4168 | 0.1846 |
| `baseline` vs `low_dim` | recall@1 | 40 | 0.3678 | 0.1629 |
| `baseline` vs `low_dim` | ndcg@1 | 40 | 0.4168 | 0.1846 |
| `baseline` vs `low_dim` | hit_rate@1 | 40 | 0.4168 | 0.1846 |
| `baseline` vs `low_dim` | precision@3 | 40 | 0.1068 | 0.0473 |
| `baseline` vs `low_dim` | recall@3 | 40 | 0.2031 | 0.0900 |
| `baseline` vs `low_dim` | ndcg@3 | 40 | 0.2346 | 0.1039 |
| `baseline` vs `low_dim` | hit_rate@3 | 40 | 0.1581 | 0.0700 |
| `baseline` vs `low_dim` | precision@5 | 40 | 0.0632 | 0.0280 |
| `baseline` vs `low_dim` | recall@5 | 40 | 0.2084 | 0.0923 |
| `baseline` vs `low_dim` | ndcg@5 | 40 | 0.2066 | 0.0915 |
| `baseline` vs `low_dim` | hit_rate@5 | 40 | 0.1581 | 0.0700 |
| `baseline` vs `low_dim` | mrr | 40 | 0.2427 | 0.1075 |
| `baseline` vs `low_dim` | faithfulness | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `low_dim` | answer_relevance | 40 | 0.0741 | 0.0328 |
| `baseline` vs `low_dim` | context_utilization | 40 | 0.0165 | 0.0073 |

## Interpreting context utilization

Context utilization is a diagnostic coverage ratio: it estimates the fraction of retrieved context sentences that are reflected in the answer. A higher value is not automatically better: an answer may use many retrieved sentences because retrieval returned redundant or overly broad material. A low value can indicate irrelevant context, but can also occur when a concise answer needs only a small part of a useful passage. Interpret it alongside Precision@k, Recall@k, MRR and nDCG, and alongside faithfulness; do not treat it as a standalone retrieval or answer-quality score.

## Positioning against existing RAG evaluation tools

RAGAS provides component-level metrics such as context precision/recall, faithfulness and answer relevance; ARES trains task-oriented LM judges and applies prediction-powered inference with a small human-labelled set; and TruLens provides composable feedback functions plus offline batch evaluation. These tools already cover substantial metric and judge functionality. The narrower contribution here is an integrated workflow that emphasizes paired configuration comparisons, bootstrap confidence intervals, permutation-based significance tests and a deterministic offline retrieval path. This is not a claim that RAGAS, ARES or TruLens cannot be combined with statistical tests or used on offline datasets; statistical significance and end-to-end offline reproducibility are simply not the central workflow demonstrated by this repository.

References: [RAGAS metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/); [ARES, NAACL 2024](https://aclanthology.org/2024.naacl-long.20/); [TruLens offline batch evaluation](https://www.trulens.org/getting_started/quickstarts/offline_batch_evaluation/).
