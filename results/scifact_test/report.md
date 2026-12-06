# Retrieval-augmented generation evaluation report

- Corpus: **5183** documents | Evaluation set: **300** questions
- Embedder: `tfidf` | Index: `numpy` | Judge: `local`
- Bootstrap resamples: 10,000 | Permutations: 20,000 | Significance level: 0.05

## Headline

- **ndcg@5**, `tfidf_baseline` vs `minilm_dense`: minilm_dense is significantly better (delta=+0.0775; raw p=0.000450; Holm p=0.006300)

## Configurations

| Configuration | Chunk size | Overlap | Top-k | Embedder | Chunks indexed |
| --- | ---: | ---: | ---: | --- | ---: |
| `tfidf_baseline` | 180 | 30 | 10 | `tfidf(svd_dim=None)` | 8778 |
| `minilm_dense` | 180 | 30 | 10 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2)` | 8778 |

## Per-configuration metrics (mean with 95% bootstrap CI)

### `tfidf_baseline`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.4367 | [0.3800, 0.4933] |
| recall@1 | 0.4118 | [0.3578, 0.4667] |
| ndcg@1 | 0.4367 | [0.3800, 0.4933] |
| hit_rate@1 | 0.4367 | [0.3800, 0.4933] |
| precision@3 | 0.2078 | [0.1878, 0.2278] |
| recall@3 | 0.5772 | [0.5222, 0.6307] |
| ndcg@3 | 0.5173 | [0.4661, 0.5678] |
| hit_rate@3 | 0.5967 | [0.5400, 0.6500] |
| precision@5 | 0.1380 | [0.1260, 0.1500] |
| recall@5 | 0.6372 | [0.5822, 0.6894] |
| ndcg@5 | 0.5413 | [0.4915, 0.5900] |
| hit_rate@5 | 0.6600 | [0.6033, 0.7133] |
| mrr | 0.5307 | [0.4802, 0.5800] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.2155 | [0.2038, 0.2275] |
| context_utilization | 0.0347 | [0.0337, 0.0358] |

### `minilm_dense`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.4933 | [0.4367, 0.5500] |
| recall@1 | 0.4757 | [0.4200, 0.5311] |
| ndcg@1 | 0.4933 | [0.4367, 0.5500] |
| hit_rate@1 | 0.4933 | [0.4367, 0.5500] |
| precision@3 | 0.2322 | [0.2122, 0.2511] |
| recall@3 | 0.6431 | [0.5890, 0.6946] |
| ndcg@3 | 0.5827 | [0.5312, 0.6321] |
| hit_rate@3 | 0.6667 | [0.6100, 0.7200] |
| precision@5 | 0.1613 | [0.1487, 0.1740] |
| recall@5 | 0.7311 | [0.6816, 0.7799] |
| ndcg@5 | 0.6188 | [0.5708, 0.6650] |
| hit_rate@5 | 0.7467 | [0.6967, 0.7933] |
| mrr | 0.5962 | [0.5469, 0.6435] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1621 | [0.1501, 0.1742] |
| context_utilization | 0.0360 | [0.0349, 0.0372] |

## Pairwise comparisons

Each pair is evaluated on the same questions. The difference is config B minus config A; the p-value comes from a two-sided paired permutation test.

### `tfidf_baseline` vs `minilm_dense`

| Metric | Mean A | Mean B | Δ (B−A) | 95% CI of Δ | Raw p | Holm-adjusted p | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | ---: | --- |
| precision@1 | 0.4367 | 0.4933 | +0.0567 | [0.0033, 0.1133] | 0.056147 | 0.277236 | no significant difference after Holm correction (delta=+0.0567; raw p=0.056147; Holm p=0.277236) |
| recall@1 | 0.4118 | 0.4757 | +0.0639 | [0.0114, 0.1175] | 0.020199 | 0.147593 | no significant difference after Holm correction (delta=+0.0639; raw p=0.020199; Holm p=0.147593) |
| ndcg@1 | 0.4367 | 0.4933 | +0.0567 | [0.0033, 0.1133] | 0.056147 | 0.277236 | no significant difference after Holm correction (delta=+0.0567; raw p=0.056147; Holm p=0.277236) |
| hit_rate@1 | 0.4367 | 0.4933 | +0.0567 | [0.0033, 0.1133] | 0.056147 | 0.277236 | no significant difference after Holm correction (delta=+0.0567; raw p=0.056147; Holm p=0.277236) |
| precision@3 | 0.2078 | 0.2322 | +0.0244 | [0.0056, 0.0433] | 0.016399 | 0.147593 | no significant difference after Holm correction (delta=+0.0244; raw p=0.016399; Holm p=0.147593) |
| recall@3 | 0.5772 | 0.6431 | +0.0659 | [0.0126, 0.1188] | 0.017849 | 0.147593 | no significant difference after Holm correction (delta=+0.0659; raw p=0.017849; Holm p=0.147593) |
| ndcg@3 | 0.5173 | 0.5827 | +0.0654 | [0.0197, 0.1113] | 0.005800 | 0.057997 | no significant difference after Holm correction (delta=+0.0654; raw p=0.005800; Holm p=0.057997) |
| hit_rate@3 | 0.5967 | 0.6667 | +0.0700 | [0.0167, 0.1233] | 0.018199 | 0.147593 | no significant difference after Holm correction (delta=+0.0700; raw p=0.018199; Holm p=0.147593) |
| precision@5 | 0.1380 | 0.1613 | +0.0233 | [0.0113, 0.0360] | 0.000150 | 0.002250 | minilm_dense is significantly better (delta=+0.0233; raw p=0.000150; Holm p=0.002250) |
| recall@5 | 0.6372 | 0.7311 | +0.0939 | [0.0401, 0.1496] | 0.000600 | 0.007800 | minilm_dense is significantly better (delta=+0.0939; raw p=0.000600; Holm p=0.007800) |
| ndcg@5 | 0.5413 | 0.6188 | +0.0775 | [0.0358, 0.1204] | 0.000450 | 0.006300 | minilm_dense is significantly better (delta=+0.0775; raw p=0.000450; Holm p=0.006300) |
| hit_rate@5 | 0.6600 | 0.7467 | +0.0867 | [0.0333, 0.1433] | 0.002800 | 0.033598 | minilm_dense is significantly better (delta=+0.0867; raw p=0.002800; Holm p=0.033598) |
| mrr | 0.5307 | 0.5962 | +0.0656 | [0.0236, 0.1083] | 0.003150 | 0.034648 | minilm_dense is significantly better (delta=+0.0656; raw p=0.003150; Holm p=0.034648) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.000000 | 1.000000 | no significant difference after Holm correction (delta=+0.0000; raw p=1.000000; Holm p=1.000000) |
| answer_relevance | 0.2155 | 0.1621 | -0.0534 | [-0.0624, -0.0448] | 0.000050 | 0.000800 | tfidf_baseline is significantly better (delta=-0.0534; raw p=0.000050; Holm p=0.000800) |
| context_utilization | 0.0347 | 0.0360 | +0.0013 | [0.0000, 0.0027] | 0.055447 | 0.277236 | no significant difference after Holm correction (delta=+0.0013; raw p=0.055447; Holm p=0.277236) |

**\*** marks a statistically significant difference at the 0.05 level after Holm correction within each configuration-pair family.
