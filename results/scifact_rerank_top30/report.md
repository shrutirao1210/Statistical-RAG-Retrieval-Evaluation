# Retrieval-augmented generation evaluation report

- Corpus: **5183** documents | Evaluation set: **300** questions
- Embedder: `tfidf` | Index: `faiss` | Judge: `local`
- Bootstrap resamples: 10,000 | Permutations: 20,000 | Significance level: 0.05

## Headline

- **ndcg@5**, `tfidf` vs `tfidf_rerank`: tfidf_rerank is significantly better (delta=-0.2118; p=0.0000)
- **ndcg@5**, `minilm` vs `minilm_rerank`: minilm_rerank is significantly better (delta=-0.0540; p=0.0005)

## Configurations

| Configuration | Chunk size | Overlap | Top-k | Embedder | Chunks indexed |
| --- | ---: | ---: | ---: | --- | ---: |
| `tfidf` | 180 | 30 | 10 | `tfidf(svd_dim=128)` | 8778 |
| `tfidf_rerank` | 180 | 30 | 10 | `tfidf(svd_dim=128) + rerank(cross-encoder/ms-marco-MiniLM-L-6-v2)` | 8778 |
| `minilm` | 180 | 30 | 10 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2)` | 8778 |
| `minilm_rerank` | 180 | 30 | 10 | `sentence-transformers(model_name=sentence-transformers/all-MiniLM-L6-v2) + rerank(cross-encoder/ms-marco-MiniLM-L-6-v2)` | 8778 |

## Per-configuration metrics (mean with 95% bootstrap CI)

### `tfidf`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.1567 | [0.1167, 0.2000] |
| recall@1 | 0.1442 | [0.1058, 0.1850] |
| ndcg@1 | 0.1567 | [0.1167, 0.2000] |
| hit_rate@1 | 0.1567 | [0.1167, 0.2000] |
| precision@3 | 0.1122 | [0.0933, 0.1300] |
| recall@3 | 0.3086 | [0.2578, 0.3603] |
| ndcg@3 | 0.2431 | [0.2016, 0.2856] |
| hit_rate@3 | 0.3300 | [0.2767, 0.3833] |
| precision@5 | 0.0793 | [0.0673, 0.0913] |
| recall@5 | 0.3562 | [0.3034, 0.4099] |
| ndcg@5 | 0.2634 | [0.2214, 0.3061] |
| hit_rate@5 | 0.3767 | [0.3233, 0.4300] |
| mrr | 0.2507 | [0.2098, 0.2924] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1303 | [0.1194, 0.1417] |
| context_utilization | 0.0338 | [0.0327, 0.0349] |

### `tfidf_rerank`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.4267 | [0.3700, 0.4833] |
| recall@1 | 0.4023 | [0.3486, 0.4558] |
| ndcg@1 | 0.4267 | [0.3700, 0.4833] |
| hit_rate@1 | 0.4267 | [0.3700, 0.4833] |
| precision@3 | 0.1800 | [0.1589, 0.2011] |
| recall@3 | 0.4851 | [0.4300, 0.5393] |
| ndcg@3 | 0.4608 | [0.4082, 0.5133] |
| hit_rate@3 | 0.5100 | [0.4533, 0.5667] |
| precision@5 | 0.1187 | [0.1047, 0.1327] |
| recall@5 | 0.5197 | [0.4649, 0.5752] |
| ndcg@5 | 0.4753 | [0.4233, 0.5274] |
| hit_rate@5 | 0.5400 | [0.4833, 0.5967] |
| mrr | 0.4745 | [0.4215, 0.5267] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1427 | [0.1315, 0.1544] |
| context_utilization | 0.0339 | [0.0327, 0.0351] |

### `minilm`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.4933 | [0.4367, 0.5500] |
| recall@1 | 0.4757 | [0.4213, 0.5307] |
| ndcg@1 | 0.4933 | [0.4367, 0.5500] |
| hit_rate@1 | 0.4933 | [0.4367, 0.5500] |
| precision@3 | 0.2322 | [0.2122, 0.2522] |
| recall@3 | 0.6431 | [0.5894, 0.6943] |
| ndcg@3 | 0.5827 | [0.5322, 0.6317] |
| hit_rate@3 | 0.6667 | [0.6133, 0.7200] |
| precision@5 | 0.1613 | [0.1487, 0.1740] |
| recall@5 | 0.7311 | [0.6810, 0.7797] |
| ndcg@5 | 0.6188 | [0.5722, 0.6645] |
| hit_rate@5 | 0.7467 | [0.6967, 0.7967] |
| mrr | 0.5962 | [0.5484, 0.6429] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1621 | [0.1505, 0.1739] |
| context_utilization | 0.0360 | [0.0349, 0.0372] |

### `minilm_rerank`

| Metric | Mean | 95% CI |
| --- | ---: | :---: |
| precision@1 | 0.5833 | [0.5267, 0.6367] |
| recall@1 | 0.5563 | [0.5006, 0.6106] |
| ndcg@1 | 0.5833 | [0.5267, 0.6367] |
| hit_rate@1 | 0.5833 | [0.5267, 0.6367] |
| precision@3 | 0.2522 | [0.2322, 0.2722] |
| recall@3 | 0.6911 | [0.6395, 0.7397] |
| ndcg@3 | 0.6478 | [0.5983, 0.6953] |
| hit_rate@3 | 0.7167 | [0.6666, 0.7667] |
| precision@5 | 0.1680 | [0.1553, 0.1807] |
| recall@5 | 0.7540 | [0.7063, 0.8001] |
| ndcg@5 | 0.6728 | [0.6254, 0.7178] |
| hit_rate@5 | 0.7733 | [0.7267, 0.8200] |
| mrr | 0.6639 | [0.6154, 0.7099] |
| faithfulness | 1.0000 | [1.0000, 1.0000] |
| answer_relevance | 0.1689 | [0.1575, 0.1806] |
| context_utilization | 0.0331 | [0.0322, 0.0340] |

## Pairwise comparisons

Each pair is evaluated on the same questions. The difference is config A minus config B; the p-value comes from a two-sided paired permutation test.

### `tfidf` vs `tfidf_rerank`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.1567 | 0.4267 | -0.2700 | [-0.3233, -0.2167] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2700; p=0.0000) |
| recall@1 | 0.1442 | 0.4023 | -0.2582 | [-0.3104, -0.2062] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2582; p=0.0000) |
| ndcg@1 | 0.1567 | 0.4267 | -0.2700 | [-0.3233, -0.2167] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2700; p=0.0000) |
| hit_rate@1 | 0.1567 | 0.4267 | -0.2700 | [-0.3233, -0.2167] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2700; p=0.0000) |
| precision@3 | 0.1122 | 0.1800 | -0.0678 | [-0.0844, -0.0511] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.0678; p=0.0000) |
| recall@3 | 0.3086 | 0.4851 | -0.1765 | [-0.2229, -0.1308] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1765; p=0.0000) |
| ndcg@3 | 0.2431 | 0.4608 | -0.2177 | [-0.2613, -0.1742] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2177; p=0.0000) |
| hit_rate@3 | 0.3300 | 0.5100 | -0.1800 | [-0.2300, -0.1333] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1800; p=0.0000) |
| precision@5 | 0.0793 | 0.1187 | -0.0393 | [-0.0513, -0.0280] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.0393; p=0.0000) |
| recall@5 | 0.3562 | 0.5197 | -0.1634 | [-0.2109, -0.1181] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1634; p=0.0000) |
| ndcg@5 | 0.2634 | 0.4753 | -0.2118 | [-0.2541, -0.1706] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2118; p=0.0000) |
| hit_rate@5 | 0.3767 | 0.5400 | -0.1633 | [-0.2101, -0.1167] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.1633; p=0.0000) |
| mrr | 0.2507 | 0.4745 | -0.2238 | [-0.2674, -0.1817] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.2238; p=0.0000) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.1303 | 0.1427 | -0.0123 | [-0.0175, -0.0073] | 0.0000 **\*** | tfidf_rerank is significantly better (delta=-0.0123; p=0.0000) |
| context_utilization | 0.0338 | 0.0339 | -0.0001 | [-0.0013, 0.0011] | 0.9135 | no significant difference (delta=-0.0001; p=0.9135) |

### `minilm` vs `minilm_rerank`

| Metric | Mean A | Mean B | Δ (A−B) | 95% CI of Δ | p-value | Verdict |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| precision@1 | 0.4933 | 0.5833 | -0.0900 | [-0.1400, -0.0400] | 0.0007 **\*** | minilm_rerank is significantly better (delta=-0.0900; p=0.0007) |
| recall@1 | 0.4757 | 0.5563 | -0.0807 | [-0.1268, -0.0338] | 0.0011 **\*** | minilm_rerank is significantly better (delta=-0.0807; p=0.0011) |
| ndcg@1 | 0.4933 | 0.5833 | -0.0900 | [-0.1400, -0.0400] | 0.0007 **\*** | minilm_rerank is significantly better (delta=-0.0900; p=0.0007) |
| hit_rate@1 | 0.4933 | 0.5833 | -0.0900 | [-0.1400, -0.0400] | 0.0007 **\*** | minilm_rerank is significantly better (delta=-0.0900; p=0.0007) |
| precision@3 | 0.2322 | 0.2522 | -0.0200 | [-0.0344, -0.0056] | 0.0131 **\*** | minilm_rerank is significantly better (delta=-0.0200; p=0.0131) |
| recall@3 | 0.6431 | 0.6911 | -0.0480 | [-0.0880, -0.0087] | 0.0190 **\*** | minilm_rerank is significantly better (delta=-0.0480; p=0.0190) |
| ndcg@3 | 0.5827 | 0.6478 | -0.0651 | [-0.1012, -0.0288] | 0.0008 **\*** | minilm_rerank is significantly better (delta=-0.0651; p=0.0008) |
| hit_rate@3 | 0.6667 | 0.7167 | -0.0500 | [-0.0900, -0.0100] | 0.0273 **\*** | minilm_rerank is significantly better (delta=-0.0500; p=0.0273) |
| precision@5 | 0.1613 | 0.1680 | -0.0067 | [-0.0147, 0.0013] | 0.1255 | no significant difference (delta=-0.0067; p=0.1255) |
| recall@5 | 0.7311 | 0.7540 | -0.0229 | [-0.0539, 0.0075] | 0.1493 | no significant difference (delta=-0.0229; p=0.1493) |
| ndcg@5 | 0.6188 | 0.6728 | -0.0540 | [-0.0840, -0.0242] | 0.0005 **\*** | minilm_rerank is significantly better (delta=-0.0540; p=0.0005) |
| hit_rate@5 | 0.7467 | 0.7733 | -0.0267 | [-0.0600, 0.0033] | 0.1550 | no significant difference (delta=-0.0267; p=0.1550) |
| mrr | 0.5962 | 0.6639 | -0.0677 | [-0.1012, -0.0338] | 0.0002 **\*** | minilm_rerank is significantly better (delta=-0.0677; p=0.0002) |
| faithfulness | 1.0000 | 1.0000 | +0.0000 | [0.0000, 0.0000] | 1.0000 | no significant difference (delta=+0.0000; p=1.0000) |
| answer_relevance | 0.1621 | 0.1689 | -0.0068 | [-0.0109, -0.0029] | 0.0007 **\*** | minilm_rerank is significantly better (delta=-0.0068; p=0.0007) |
| context_utilization | 0.0360 | 0.0331 | +0.0030 | [0.0020, 0.0039] | 0.0000 **\*** | minilm is significantly better (delta=+0.0030; p=0.0000) |

**\*** marks a statistically significant difference at the 0.05 level.
