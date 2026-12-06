# Retrieval-augmented generation evaluation report

- Corpus: **15** documents | Evaluation set: **40** questions
- Embedder: `tfidf` | Index: `numpy` | Judge: `local`
- Bootstrap resamples: 10,000 | Permutations: 20,000 | Significance level: 0.05

## Headline

- **recall@5**, `baseline` vs `reranked`: no significant difference (delta=-0.0500; p=0.2446)

## Configurations

| Configuration | Chunk size | Overlap | Top-k | Embedder | Chunks indexed |
| --- | ---: | ---: | ---: | --- | ---: |
| `baseline` | 55 | 12 | 12 | `tfidf(svd_dim=None)` | 30 |
| `reranked` | 55 | 12 | 12 | `tfidf(svd_dim=None) + rerank(cross-encoder/ms-marco-MiniLM-L-6-v2)` | 30 |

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

### `reranked`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 1.0000 | [1.0000, 1.0000] |
| recall@1 | 0.8583 | [0.7833, 0.9250] |
| ndcg@1 | 1.0000 | [1.0000, 1.0000] |
| hit_rate@1 | 1.0000 | [1.0000, 1.0000] |
| precision@3 | 0.4167 | [0.3667, 0.4667] |
| recall@3 | 0.9750 | [0.9375, 1.0000] |
| ndcg@3 | 0.9807 | [0.9516, 1.0000] |
| hit_rate@3 | 1.0000 | [1.0000, 1.0000] |
| precision@5 | 0.2600 | [0.2300, 0.2950] |
| recall@5 | 1.0000 | [1.0000, 1.0000] |
| ndcg@5 | 0.9939 | [0.9847, 1.0000] |
| hit_rate@5 | 1.0000 | [1.0000, 1.0000] |
| mrr | 1.0000 | [1.0000, 1.0000] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.2577 | [0.2247, 0.2924] |
| context_utilization | 0.0547 | [0.0513, 0.0583] |

## Pairwise comparisons

Each pair is evaluated on the same questions. The difference is config A minus config B; the p-value comes from a two-sided paired permutation test.

### `baseline` vs `reranked`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.8750 | 1.0000 | -0.1250 | [-0.2250, -0.0250] | 0.0618 | no significant difference (delta=-0.1250; p=0.0618) |
| recall@1 | 0.7583 | 0.8583 | -0.1000 | [-0.2000, -0.0250] | 0.0618 | no significant difference (delta=-0.1000; p=0.0618) |
| ndcg@1 | 0.8750 | 1.0000 | -0.1250 | [-0.2250, -0.0250] | 0.0618 | no significant difference (delta=-0.1250; p=0.0618) |
| hit_rate@1 | 0.8750 | 1.0000 | -0.1250 | [-0.2250, -0.0250] | 0.0618 | no significant difference (delta=-0.1250; p=0.0618) |
| precision@3 | 0.3833 | 0.4167 | -0.0333 | [-0.0667, -0.0083] | 0.1263 | no significant difference (delta=-0.0333; p=0.1263) |
| recall@3 | 0.9125 | 0.9750 | -0.0625 | [-0.1375, -0.0125] | 0.1263 | no significant difference (delta=-0.0625; p=0.1263) |
| ndcg@3 | 0.8896 | 0.9807 | -0.0911 | [-0.1628, -0.0347] | 0.0047 **\*** | reranked is significantly better (delta=-0.0911; p=0.0047) |
| hit_rate@3 | 0.9750 | 1.0000 | -0.0250 | [-0.0750, 0.0000] | 1.0000 | no significant difference (delta=-0.0250; p=1.0000) |
| precision@5 | 0.2450 | 0.2600 | -0.0150 | [-0.0350, 0.0000] | 0.2446 | no significant difference (delta=-0.0150; p=0.2446) |
| recall@5 | 0.9500 | 1.0000 | -0.0500 | [-0.1125, 0.0000] | 0.2446 | no significant difference (delta=-0.0500; p=0.2446) |
| ndcg@5 | 0.9074 | 0.9939 | -0.0865 | [-0.1555, -0.0343] | 0.0017 **\*** | reranked is significantly better (delta=-0.0865; p=0.0017) |
| hit_rate@5 | 0.9750 | 1.0000 | -0.0250 | [-0.0750, 0.0000] | 1.0000 | no significant difference (delta=-0.0250; p=1.0000) |
| mrr | 0.9250 | 1.0000 | -0.0750 | [-0.1458, -0.0167] | 0.0618 | no significant difference (delta=-0.0750; p=0.0618) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.2590 | 0.2577 | +0.0013 | [-0.0026, 0.0076] | 0.9686 | no significant difference (delta=+0.0013; p=0.9686) |
| context_utilization | 0.0525 | 0.0547 | -0.0022 | [-0.0044, -0.0003] | 0.0561 | no significant difference (delta=-0.0022; p=0.0561) |

**\*** marks a statistically significant difference at the 0.05 level.

## Statistical power and minimum detectable effects

For each requested configuration pair, the table reports a 80% power minimum detectable effect (MDE) using the observed standard deviation of paired per-question differences and a two-sided normal approximation at the configured alpha. Values are in each metric's native 0–1 scale. This is an approximation for interpretation, not a post-hoc claim that a non-significant result proves equivalence.

| Pair | Metric | n | Paired SD | MDE (80% power) |
| --- | --- | ---: | ---: | ---: |
| `baseline` vs `reranked` | precision@1 | 40 | 0.3349 | 0.1484 |
| `baseline` vs `reranked` | recall@1 | 40 | 0.2819 | 0.1249 |
| `baseline` vs `reranked` | ndcg@1 | 40 | 0.3349 | 0.1484 |
| `baseline` vs `reranked` | hit_rate@1 | 40 | 0.3349 | 0.1484 |
| `baseline` vs `reranked` | precision@3 | 40 | 0.1013 | 0.0449 |
| `baseline` vs `reranked` | recall@3 | 40 | 0.2022 | 0.0895 |
| `baseline` vs `reranked` | ndcg@3 | 40 | 0.2060 | 0.0913 |
| `baseline` vs `reranked` | hit_rate@3 | 40 | 0.1581 | 0.0700 |
| `baseline` vs `reranked` | precision@5 | 40 | 0.0533 | 0.0236 |
| `baseline` vs `reranked` | recall@5 | 40 | 0.1895 | 0.0839 |
| `baseline` vs `reranked` | ndcg@5 | 40 | 0.1971 | 0.0873 |
| `baseline` vs `reranked` | hit_rate@5 | 40 | 0.1581 | 0.0700 |
| `baseline` vs `reranked` | mrr | 40 | 0.2066 | 0.0915 |
| `baseline` vs `reranked` | faithfulness | 40 | 0.0000 | not estimable (zero SD) |
| `baseline` vs `reranked` | answer_relevance | 40 | 0.0180 | 0.0080 |
| `baseline` vs `reranked` | context_utilization | 40 | 0.0069 | 0.0031 |

## Interpreting context utilization

Context utilization is a diagnostic coverage ratio: it estimates the fraction of retrieved context sentences that are reflected in the answer. A higher value is not automatically better: an answer may use many retrieved sentences because retrieval returned redundant or overly broad material. A low value can indicate irrelevant context, but can also occur when a concise answer needs only a small part of a useful passage. Interpret it alongside Precision@k, Recall@k, MRR and nDCG, and alongside faithfulness; do not treat it as a standalone retrieval or answer-quality score.

## Positioning against existing RAG evaluation tools

RAGAS provides component-level metrics such as context precision/recall, faithfulness and answer relevance; ARES trains task-oriented LM judges and applies prediction-powered inference with a small human-labelled set; and TruLens provides composable feedback functions plus offline batch evaluation. These tools already cover substantial metric and judge functionality. The narrower contribution here is an integrated workflow that emphasizes paired configuration comparisons, bootstrap confidence intervals, permutation-based significance tests and a deterministic offline retrieval path. This is not a claim that RAGAS, ARES or TruLens cannot be combined with statistical tests or used on offline datasets; statistical significance and end-to-end offline reproducibility are simply not the central workflow demonstrated by this repository.

References: [RAGAS metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/); [ARES, NAACL 2024](https://aclanthology.org/2024.naacl-long.20/); [TruLens offline batch evaluation](https://www.trulens.org/getting_started/quickstarts/offline_batch_evaluation/).
