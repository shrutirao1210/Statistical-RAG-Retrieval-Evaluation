# Retrieval-augmented generation evaluation report

- Corpus: **5183** documents | Evaluation set: **300** questions
- Embedder: `tfidf` | Index: `numpy` | Judge: `local`
- Bootstrap resamples: 10,000 | Permutations: 20,000 | Significance level: 0.05

## Headline

- **ndcg@5**, `tfidf` vs `tfidf_rerank`: tfidf_rerank is significantly better (delta=-0.1050; p=0.0000)
- **ndcg@5**, `minilm` vs `minilm_rerank`: minilm_rerank is significantly better (delta=-0.0540; p=0.0004)

## Configurations

| Configuration | Chunk size | Overlap | Top-k | Embedder | Chunks indexed |
| --- | ---: | ---: | ---: | --- | ---: |
| `tfidf` | 180 | 30 | 10 | `tfidf(svd_dim=None)` | 8778 |
| `tfidf_rerank` | 180 | 30 | 10 | `tfidf(svd_dim=None) + rerank(cross-encoder/ms-marco-MiniLM-L-6-v2)` | 8778 |
| `minilm` | 180 | 30 | 10 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2)` | 8778 |
| `minilm_rerank` | 180 | 30 | 10 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2) + rerank(cross-encoder/ms-marco-MiniLM-L-6-v2)` | 8778 |

## Per-configuration metrics (mean with 95% bootstrap CI)

### `tfidf`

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

### `tfidf_rerank`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.5500 | [0.4933, 0.6067] |
| recall@1 | 0.5298 | [0.4743, 0.5853] |
| ndcg@1 | 0.5500 | [0.4933, 0.6067] |
| hit_rate@1 | 0.5500 | [0.4933, 0.6067] |
| precision@3 | 0.2467 | [0.2267, 0.2667] |
| recall@3 | 0.6820 | [0.6300, 0.7323] |
| ndcg@3 | 0.6286 | [0.5794, 0.6782] |
| hit_rate@3 | 0.7033 | [0.6500, 0.7533] |
| precision@5 | 0.1600 | [0.1473, 0.1720] |
| recall@5 | 0.7266 | [0.6767, 0.7750] |
| ndcg@5 | 0.6463 | [0.5983, 0.6935] |
| hit_rate@5 | 0.7500 | [0.7000, 0.7967] |
| mrr | 0.6343 | [0.5859, 0.6825] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.2192 | [0.2077, 0.2309] |
| context_utilization | 0.0327 | [0.0319, 0.0336] |

### `minilm`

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

### `minilm_rerank`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.5833 | [0.5267, 0.6367] |
| recall@1 | 0.5563 | [0.5005, 0.6113] |
| ndcg@1 | 0.5833 | [0.5267, 0.6367] |
| hit_rate@1 | 0.5833 | [0.5267, 0.6367] |
| precision@3 | 0.2522 | [0.2322, 0.2722] |
| recall@3 | 0.6911 | [0.6404, 0.7404] |
| ndcg@3 | 0.6478 | [0.5978, 0.6966] |
| hit_rate@3 | 0.7167 | [0.6667, 0.7667] |
| precision@5 | 0.1680 | [0.1553, 0.1807] |
| recall@5 | 0.7540 | [0.7061, 0.7998] |
| ndcg@5 | 0.6728 | [0.6260, 0.7177] |
| hit_rate@5 | 0.7733 | [0.7233, 0.8200] |
| mrr | 0.6639 | [0.6156, 0.7101] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1689 | [0.1571, 0.1809] |
| context_utilization | 0.0331 | [0.0322, 0.0340] |

## Pairwise comparisons

Each pair is evaluated on the same questions. The difference is config A minus config B; the p-value comes from a two-sided paired permutation test.

### `tfidf` vs `tfidf_rerank`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.4367 | 0.5500 | -0.1133 | [-0.1667, -0.0600] | 0.0001 **\*** | tfidf_rerank is significantly better (delta=-0.1133; p=0.0001) |
| recall@1 | 0.4118 | 0.5298 | -0.1181 | [-0.1711, -0.0661] | 0.0001 **\*** | tfidf_rerank is significantly better (delta=-0.1181; p=0.0001) |
| ndcg@1 | 0.4367 | 0.5500 | -0.1133 | [-0.1667, -0.0600] | 0.0001 **\*** | tfidf_rerank is significantly better (delta=-0.1133; p=0.0001) |
| hit_rate@1 | 0.4367 | 0.5500 | -0.1133 | [-0.1667, -0.0600] | 0.0001 **\*** | tfidf_rerank is significantly better (delta=-0.1133; p=0.0001) |
| precision@3 | 0.2078 | 0.2467 | -0.0389 | [-0.0567, -0.0211] | 0.0001 **\*** | tfidf_rerank is significantly better (delta=-0.0389; p=0.0001) |
| recall@3 | 0.5772 | 0.6820 | -0.1048 | [-0.1517, -0.0572] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1048; p=0.0000) |
| ndcg@3 | 0.5173 | 0.6286 | -0.1113 | [-0.1544, -0.0684] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1113; p=0.0000) |
| hit_rate@3 | 0.5967 | 0.7033 | -0.1067 | [-0.1533, -0.0600] | 0.0001 **\*** | tfidf_rerank is significantly better (delta=-0.1067; p=0.0001) |
| precision@5 | 0.1380 | 0.1600 | -0.0220 | [-0.0320, -0.0127] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.0220; p=0.0000) |
| recall@5 | 0.6372 | 0.7266 | -0.0894 | [-0.1297, -0.0512] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.0894; p=0.0000) |
| ndcg@5 | 0.5413 | 0.6463 | -0.1050 | [-0.1416, -0.0688] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1050; p=0.0000) |
| hit_rate@5 | 0.6600 | 0.7500 | -0.0900 | [-0.1300, -0.0500] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.0900; p=0.0000) |
| mrr | 0.5307 | 0.6343 | -0.1037 | [-0.1427, -0.0657] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1037; p=0.0000) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.2155 | 0.2192 | -0.0037 | [-0.0084, 0.0011] | 0.1300 | no significant difference (delta=-0.0037; p=0.1300) |
| context_utilization | 0.0347 | 0.0327 | +0.0020 | [0.0011, 0.0029] | 0.0000 **\*** | tfidf is significantly better (delta=+0.0020; p=0.0000) |

### `minilm` vs `minilm_rerank`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.4933 | 0.5833 | -0.0900 | [-0.1400, -0.0400] | 0.0009 **\*** | minilm_rerank is significantly better (delta=-0.0900; p=0.0009) |
| recall@1 | 0.4757 | 0.5563 | -0.0807 | [-0.1279, -0.0334] | 0.0013 **\*** | minilm_rerank is significantly better (delta=-0.0807; p=0.0013) |
| ndcg@1 | 0.4933 | 0.5833 | -0.0900 | [-0.1400, -0.0400] | 0.0009 **\*** | minilm_rerank is significantly better (delta=-0.0900; p=0.0009) |
| hit_rate@1 | 0.4933 | 0.5833 | -0.0900 | [-0.1400, -0.0400] | 0.0009 **\*** | minilm_rerank is significantly better (delta=-0.0900; p=0.0009) |
| precision@3 | 0.2322 | 0.2522 | -0.0200 | [-0.0344, -0.0056] | 0.0129 **\*** | minilm_rerank is significantly better (delta=-0.0200; p=0.0129) |
| recall@3 | 0.6431 | 0.6911 | -0.0480 | [-0.0877, -0.0097] | 0.0178 **\*** | minilm_rerank is significantly better (delta=-0.0480; p=0.0178) |
| ndcg@3 | 0.5827 | 0.6478 | -0.0651 | [-0.1012, -0.0286] | 0.0005 **\*** | minilm_rerank is significantly better (delta=-0.0651; p=0.0005) |
| hit_rate@3 | 0.6667 | 0.7167 | -0.0500 | [-0.0900, -0.0100] | 0.0275 **\*** | minilm_rerank is significantly better (delta=-0.0500; p=0.0275) |
| precision@5 | 0.1613 | 0.1680 | -0.0067 | [-0.0147, 0.0013] | 0.1242 | no significant difference (delta=-0.0067; p=0.1242) |
| recall@5 | 0.7311 | 0.7540 | -0.0229 | [-0.0534, 0.0072] | 0.1433 | no significant difference (delta=-0.0229; p=0.1433) |
| ndcg@5 | 0.6188 | 0.6728 | -0.0540 | [-0.0832, -0.0240] | 0.0004 **\*** | minilm_rerank is significantly better (delta=-0.0540; p=0.0004) |
| hit_rate@5 | 0.7467 | 0.7733 | -0.0267 | [-0.0600, 0.0033] | 0.1522 | no significant difference (delta=-0.0267; p=0.1522) |
| mrr | 0.5962 | 0.6639 | -0.0677 | [-0.1020, -0.0334] | 0.0001 **\*** | minilm_rerank is significantly better (delta=-0.0677; p=0.0001) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.1621 | 0.1689 | -0.0068 | [-0.0110, -0.0029] | 0.0014 **\*** | minilm_rerank is significantly better (delta=-0.0068; p=0.0014) |
| context_utilization | 0.0360 | 0.0331 | +0.0030 | [0.0020, 0.0039] | 0.0000 **\*** | minilm is significantly better (delta=+0.0030; p=0.0000) |

**\*** marks a statistically significant difference at the 0.05 level.
