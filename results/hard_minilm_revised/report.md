# Retrieval-augmented generation evaluation report

- Corpus: **15** documents | Evaluation set: **40** questions
- Embedder: `tfidf` | Index: `numpy` | Judge: `local`
- Bootstrap resamples: 10,000 | Permutations: 20,000 | Significance level: 0.05

## Headline

- **ndcg@5**, `tfidf_baseline` vs `minilm_dense`: no significant difference after Holm correction (delta=-0.0175; raw p=0.686566; Holm p=1.000000)
- **ndcg@5**, `minilm_dense` vs `minilm_reranked`: minilm_reranked is significantly better (delta=+0.1040; raw p=0.000500; Holm p=0.008000)
- **ndcg@5**, `tfidf_baseline` vs `minilm_reranked`: minilm_reranked is significantly better (delta=+0.0865; raw p=0.001750; Holm p=0.026249)

## Configurations

| Configuration | Chunk size | Overlap | Top-k | Embedder | Chunks indexed |
| --- | ---: | ---: | ---: | --- | ---: |
| `tfidf_baseline` | 55 | 12 | 12 | `tfidf(svd_dim=None)` | 30 |
| `minilm_dense` | 55 | 12 | 12 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2)` | 30 |
| `minilm_reranked` | 55 | 12 | 12 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2) + rerank(cross-encoder/ms-marco-MiniLM-L-6-v2)` | 30 |

## Per-configuration metrics (mean with 95% bootstrap CI)

### `tfidf_baseline`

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

### `minilm_dense`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.7750 | [0.6500, 0.9000] |
| recall@1 | 0.6833 | [0.5500, 0.8083] |
| ndcg@1 | 0.7750 | [0.6500, 0.9000] |
| hit_rate@1 | 0.7750 | [0.6500, 0.9000] |
| precision@3 | 0.3750 | [0.3333, 0.4250] |
| recall@3 | 0.9125 | [0.8375, 0.9750] |
| ndcg@3 | 0.8530 | [0.7675, 0.9264] |
| hit_rate@3 | 0.9750 | [0.9250, 1.0000] |
| precision@5 | 0.2550 | [0.2250, 0.2900] |
| recall@5 | 0.9875 | [0.9625, 1.0000] |
| ndcg@5 | 0.8899 | [0.8262, 0.9463] |
| hit_rate@5 | 1.0000 | [1.0000, 1.0000] |
| mrr | 0.8675 | [0.7866, 0.9417] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1951 | [0.1591, 0.2331] |
| context_utilization | 0.0562 | [0.0523, 0.0604] |

### `minilm_reranked`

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
| answer_relevance | 0.1942 | [0.1582, 0.2321] |
| context_utilization | 0.0560 | [0.0521, 0.0602] |

## Pairwise comparisons

Each pair is evaluated on the same questions. The difference is config B minus config A; the p-value comes from a two-sided paired permutation test.

### `tfidf_baseline` vs `minilm_dense`

| Metric | Mean A | Mean B | Δ (B−A) | 95% CI of Δ | Raw p | Holm-adjusted p | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | ---: | --- |
| precision@1 | 0.8750 | 0.7750 | -0.1000 | [-0.2750, 0.0750] | 0.385981 | 1.000000 | no significant difference after Holm correction (delta=-0.1000; raw p=0.385981; Holm p=1.000000) |
| recall@1 | 0.7583 | 0.6833 | -0.0750 | [-0.2125, 0.0500] | 0.365982 | 1.000000 | no significant difference after Holm correction (delta=-0.0750; raw p=0.365982; Holm p=1.000000) |
| ndcg@1 | 0.8750 | 0.7750 | -0.1000 | [-0.2750, 0.0750] | 0.385981 | 1.000000 | no significant difference after Holm correction (delta=-0.1000; raw p=0.385981; Holm p=1.000000) |
| hit_rate@1 | 0.8750 | 0.7750 | -0.1000 | [-0.2750, 0.0750] | 0.385981 | 1.000000 | no significant difference after Holm correction (delta=-0.1000; raw p=0.385981; Holm p=1.000000) |
| precision@3 | 0.3833 | 0.3750 | -0.0083 | [-0.0500, 0.0333] | 0.983651 | 1.000000 | no significant difference after Holm correction (delta=-0.0083; raw p=0.983651; Holm p=1.000000) |
| recall@3 | 0.9125 | 0.9125 | +0.0000 | [-0.0750, 0.0875] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| ndcg@3 | 0.8896 | 0.8530 | -0.0366 | [-0.1293, 0.0594] | 0.465677 | 1.000000 | no significant difference after Holm correction (delta=-0.0366; raw p=0.465677; Holm p=1.000000) |
| hit_rate@3 | 0.9750 | 0.9750 | +0.0000 | [-0.0750, 0.0750] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| precision@5 | 0.2450 | 0.2550 | +0.0100 | [0.0000, 0.0250] | 0.505975 | 1.000000 | no significant difference after Holm correction (delta=+0.0100; raw p=0.505975; Holm p=1.000000) |
| recall@5 | 0.9500 | 0.9875 | +0.0375 | [0.0000, 0.1000] | 0.505975 | 1.000000 | no significant difference after Holm correction (delta=+0.0375; raw p=0.505975; Holm p=1.000000) |
| ndcg@5 | 0.9074 | 0.8899 | -0.0175 | [-0.0939, 0.0660] | 0.686566 | 1.000000 | no significant difference after Holm correction (delta=-0.0175; raw p=0.686566; Holm p=1.000000) |
| hit_rate@5 | 0.9750 | 1.0000 | +0.0250 | [0.0000, 0.0750] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0250; raw p=1.000000; Holm p=1.000000) |
| mrr | 0.9250 | 0.8675 | -0.0575 | [-0.1575, 0.0417] | 0.281186 | 1.000000 | no significant difference after Holm correction (delta=-0.0575; raw p=0.281186; Holm p=1.000000) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| answer_relevance | 0.2590 | 0.1951 | -0.0639 | [-0.0847, -0.0445] | 0.000050 | 0.000800 | tfidf_baseline is significantly better (delta=-0.0639; raw p=0.000050; Holm p=0.000800) |
| context_utilization | 0.0525 | 0.0562 | +0.0037 | [-0.0008, 0.0081] | 0.115844 | 1.000000 | no significant difference after Holm correction (delta=+0.0037; raw p=0.115844; Holm p=1.000000) |

### `minilm_dense` vs `minilm_reranked`

| Metric | Mean A | Mean B | Δ (B−A) | 95% CI of Δ | Raw p | Holm-adjusted p | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | ---: | --- |
| precision@1 | 0.7750 | 1.0000 | +0.2250 | [0.1000, 0.3500] | 0.003800 | 0.053197 | no significant difference after Holm correction (delta=+0.2250; raw p=0.003800; Holm p=0.053197) |
| recall@1 | 0.6833 | 0.8583 | +0.1750 | [0.0750, 0.2875] | 0.003800 | 0.053197 | no significant difference after Holm correction (delta=+0.1750; raw p=0.003800; Holm p=0.053197) |
| ndcg@1 | 0.7750 | 1.0000 | +0.2250 | [0.1000, 0.3500] | 0.003800 | 0.053197 | no significant difference after Holm correction (delta=+0.2250; raw p=0.003800; Holm p=0.053197) |
| hit_rate@1 | 0.7750 | 1.0000 | +0.2250 | [0.1000, 0.3500] | 0.003800 | 0.053197 | no significant difference after Holm correction (delta=+0.2250; raw p=0.003800; Holm p=0.053197) |
| precision@3 | 0.3750 | 0.4167 | +0.0417 | [0.0083, 0.0750] | 0.060997 | 0.548973 | no significant difference after Holm correction (delta=+0.0417; raw p=0.060997; Holm p=0.548973) |
| recall@3 | 0.9125 | 0.9750 | +0.0625 | [0.0125, 0.1125] | 0.060997 | 0.548973 | no significant difference after Holm correction (delta=+0.0625; raw p=0.060997; Holm p=0.548973) |
| ndcg@3 | 0.8530 | 0.9807 | +0.1277 | [0.0612, 0.2019] | 0.000700 | 0.010499 | minilm_reranked is significantly better (delta=+0.1277; raw p=0.000700; Holm p=0.010499) |
| hit_rate@3 | 0.9750 | 1.0000 | +0.0250 | [0.0000, 0.0750] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0250; raw p=1.000000; Holm p=1.000000) |
| precision@5 | 0.2550 | 0.2600 | +0.0050 | [0.0000, 0.0150] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0050; raw p=1.000000; Holm p=1.000000) |
| recall@5 | 0.9875 | 1.0000 | +0.0125 | [0.0000, 0.0375] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0125; raw p=1.000000; Holm p=1.000000) |
| ndcg@5 | 0.8899 | 0.9939 | +0.1040 | [0.0496, 0.1640] | 0.000500 | 0.008000 | minilm_reranked is significantly better (delta=+0.1040; raw p=0.000500; Holm p=0.008000) |
| hit_rate@5 | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| mrr | 0.8675 | 1.0000 | +0.1325 | [0.0583, 0.2134] | 0.003800 | 0.053197 | no significant difference after Holm correction (delta=+0.1325; raw p=0.003800; Holm p=0.053197) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| answer_relevance | 0.1951 | 0.1942 | -0.0009 | [-0.0035, 0.0019] | 0.536323 | 1.000000 | no significant difference after Holm correction (delta=-0.0009; raw p=0.536323; Holm p=1.000000) |
| context_utilization | 0.0562 | 0.0560 | -0.0003 | [-0.0014, 0.0012] | 0.787811 | 1.000000 | no significant difference after Holm correction (delta=-0.0003; raw p=0.787811; Holm p=1.000000) |

### `tfidf_baseline` vs `minilm_reranked`

| Metric | Mean A | Mean B | Δ (B−A) | 95% CI of Δ | Raw p | Holm-adjusted p | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | ---: | --- |
| precision@1 | 0.8750 | 1.0000 | +0.1250 | [0.0250, 0.2250] | 0.061797 | 0.803360 | no significant difference after Holm correction (delta=+0.1250; raw p=0.061797; Holm p=0.803360) |
| recall@1 | 0.7583 | 0.8583 | +0.1000 | [0.0250, 0.2000] | 0.061797 | 0.803360 | no significant difference after Holm correction (delta=+0.1000; raw p=0.061797; Holm p=0.803360) |
| ndcg@1 | 0.8750 | 1.0000 | +0.1250 | [0.0250, 0.2250] | 0.061797 | 0.803360 | no significant difference after Holm correction (delta=+0.1250; raw p=0.061797; Holm p=0.803360) |
| hit_rate@1 | 0.8750 | 1.0000 | +0.1250 | [0.0250, 0.2250] | 0.061797 | 0.803360 | no significant difference after Holm correction (delta=+0.1250; raw p=0.061797; Holm p=0.803360) |
| precision@3 | 0.3833 | 0.4167 | +0.0333 | [0.0083, 0.0667] | 0.126294 | 1.000000 | no significant difference after Holm correction (delta=+0.0333; raw p=0.126294; Holm p=1.000000) |
| recall@3 | 0.9125 | 0.9750 | +0.0625 | [0.0125, 0.1375] | 0.126294 | 1.000000 | no significant difference after Holm correction (delta=+0.0625; raw p=0.126294; Holm p=1.000000) |
| ndcg@3 | 0.8896 | 0.9807 | +0.0911 | [0.0347, 0.1628] | 0.004700 | 0.065797 | no significant difference after Holm correction (delta=+0.0911; raw p=0.004700; Holm p=0.065797) |
| hit_rate@3 | 0.9750 | 1.0000 | +0.0250 | [0.0000, 0.0750] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0250; raw p=1.000000; Holm p=1.000000) |
| precision@5 | 0.2450 | 0.2600 | +0.0150 | [0.0000, 0.0350] | 0.244638 | 1.000000 | no significant difference after Holm correction (delta=+0.0150; raw p=0.244638; Holm p=1.000000) |
| recall@5 | 0.9500 | 1.0000 | +0.0500 | [0.0000, 0.1125] | 0.244638 | 1.000000 | no significant difference after Holm correction (delta=+0.0500; raw p=0.244638; Holm p=1.000000) |
| ndcg@5 | 0.9074 | 0.9939 | +0.0865 | [0.0343, 0.1555] | 0.001750 | 0.026249 | minilm_reranked is significantly better (delta=+0.0865; raw p=0.001750; Holm p=0.026249) |
| hit_rate@5 | 0.9750 | 1.0000 | +0.0250 | [0.0000, 0.0750] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0250; raw p=1.000000; Holm p=1.000000) |
| mrr | 0.9250 | 1.0000 | +0.0750 | [0.0167, 0.1458] | 0.061797 | 0.803360 | no significant difference after Holm correction (delta=+0.0750; raw p=0.061797; Holm p=0.803360) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| answer_relevance | 0.2590 | 0.1942 | -0.0648 | [-0.0855, -0.0458] | 0.000050 | 0.000800 | tfidf_baseline is significantly better (delta=-0.0648; raw p=0.000050; Holm p=0.000800) |
| context_utilization | 0.0525 | 0.0560 | +0.0034 | [-0.0011, 0.0080] | 0.156542 | 1.000000 | no significant difference after Holm correction (delta=+0.0034; raw p=0.156542; Holm p=1.000000) |

**\*** marks a statistically significant difference at the 0.05 level after Holm correction within each configuration-pair family.
