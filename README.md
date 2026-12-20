
# Statistical RAG Retrieval Evaluation

A framework for evaluating and statistically comparing retrieval methods used in Retrieval-Augmented Generation (RAG) systems. The project investigates how retrieval techniques affect the quality of retrieved information, whether reranking improves retrieval performance, and whether observed improvements are statistically meaningful.

It combines information-retrieval metrics, statistical testing, confidence intervals, and human evaluation to provide a systematic approach to evaluating retrieval configurations.

---

## 1. Understanding the Project

### What is Retrieval-Augmented Generation (RAG)?

RAG retrieves relevant information from a document collection before using that information to answer a question. A typical pipeline has three stages:

1. **Retrieval:** Finds documents relevant to a user's question.
2. **Reranking (optional):** Reorders retrieved documents to place the most relevant ones higher.
3. **Answer extraction or generation:** Uses retrieved information to produce an answer.

This project focuses primarily on retrieval evaluation and statistical comparison. It investigates keyword-based versus dense retrieval, the impact of cross-encoder reranking, statistical significance of observed differences, and consistency between automated scores and human judgments.

The current framework uses an **extractive answerer** that selects up to two sentences from retrieved context. It does not generate novel answers using a large language model. Its primary contribution is systematic evaluation of retrieval configurations rather than a complete generative RAG chatbot.

## 2. Project Objectives

- Compare traditional keyword-based and dense retrieval methods.
- Evaluate the impact of cross-encoder reranking.
- Measure retrieval quality using standard information-retrieval metrics.
- Use paired statistical tests to compare retrieval configurations.
- Estimate uncertainty using bootstrap confidence intervals.
- Apply Holm–Bonferroni correction for multiple comparisons.
- Compare automated evaluation scores with human ratings.
- Support reproducible experiments through configuration files and saved results.

## 3. How the Framework Works

1. **Dataset preparation:** Loads a document corpus and an evaluation set containing questions and relevant document IDs.
2. **Document chunking:** Divides documents into smaller text chunks according to configured chunk size and overlap.
3. **Retrieval:** Creates an index and retrieves candidate chunks for each evaluation question.
4. **Optional reranking:** A cross-encoder scores and reorders retrieved candidates.
5. **Answer extraction:** Selects up to two sentences from retrieved context.
6. **Metric calculation:** Calculates retrieval metrics and generation-related diagnostic measures.
7. **Statistical analysis:** Calculates aggregate results, bootstrap confidence intervals, and paired permutation comparisons. Holm–Bonferroni correction is applied to metric comparisons within each configuration pair.
8. **Reporting:** Saves results as CSV files and a Markdown report.

## 4. Retrieval Methods

| Method | Description |
|---|---|
| TF-IDF | Traditional keyword-based retrieval using term importance. |
| MiniLM | Dense retrieval using sentence embeddings to represent semantic meaning. |
| Cross-encoder reranking | A second-stage model that evaluates query-document relevance and reorders candidate results. |

### Embedding backends

- **TF-IDF:** An offline backend that can optionally use Truncated SVD for dimensionality reduction. It does not require downloading a pretrained embedding model.
- **Sentence Transformers:** A dense embedding backend using pretrained models such as `sentence-transformers/all-MiniLM-L6-v2`.

The default backend is TF-IDF. Dense retrieval must be selected in the relevant experiment configuration.

## 5. Evaluation Metrics

### Retrieval metrics

| Metric | Meaning |
|---|---|
| Precision@k | Proportion of the top k retrieved documents that are relevant. |
| Recall@k | Proportion of all relevant documents retrieved within the top k results. |
| nDCG@k | Ranking quality, giving greater importance to relevant documents appearing higher in the ranking. |
| Hit Rate@k | Whether at least one relevant document appears in the top k results. |
| MRR | Mean Reciprocal Rank, measuring the position of the first relevant result across questions. |

The supplied experiment configurations calculate these metrics at k = 1, 3, and 5.

### Generation-related diagnostic metrics

- **Faithfulness:** Whether the answer is supported by the retrieved context.
- **Answer relevance:** Whether the answer addresses the evaluation question.
- **Context utilization:** How effectively the retrieved context supports the answer.

These are supporting diagnostic measures, not a comprehensive evaluation of generative RAG performance.

## 6. Statistical Analysis

Comparing average metric values alone does not establish whether one retrieval configuration performs significantly better. The framework includes:

- **Paired permutation tests:** Assess whether observed differences are statistically meaningful.
- **Paired bootstrap confidence intervals:** Estimate uncertainty around metric values and paired differences.
- **Holm–Bonferroni correction:** Controls the family-wise error rate when multiple metric hypotheses are tested.
- **Per-query comparisons:** Preserve individual question-level results for detailed analysis.

The significance threshold used in the supplied configurations is α = 0.05. Confidence intervals and permutation tests quantify uncertainty differently. A confidence interval excluding zero does not necessarily imply that the corresponding permutation test is statistically significant.

## 7. Experiments Included

| Configuration | Purpose |
|---|---|
| `configs/default.yaml` | Controlled demonstration comparing baseline retrieval, larger chunks, and reduced embedding dimensionality. |
| `configs/docmind.yaml` | Case study comparing TF-IDF, MiniLM, and MiniLM with cross-encoder reranking. |
| `configs/hard.yaml` | Hard retrieval benchmark comparing chunk-size and embedding-dimensionality settings. |
| `configs/hard_minilm.yaml` | Hard benchmark comparing TF-IDF, MiniLM, and reranked MiniLM. |
| `configs/hard_minilm_revised.yaml` | Revised hard MiniLM experiment. |
| `configs/hard_rerank.yaml` | Hard benchmark comparing baseline retrieval with reranking. |
| `configs/scifact.yaml` | SciFact experiment comparing TF-IDF and MiniLM. |
| `scifact_rerank_experiment/configs/scifact_rerank.yaml` | Four-configuration SciFact experiment including reranking. |

### 7.1 Controlled Demonstration Experiment

Uses a small demonstration corpus to compare baseline retrieval, larger document chunks, and reduced embedding dimensionality. It demonstrates how configuration choices affect retrieval and answer-related diagnostic metrics.

### 7.2 DocMind Case Study

Compares TF-IDF baseline, MiniLM dense retrieval, and MiniLM with cross-encoder reranking. This is a case study using the repository's demonstration corpus, not an evaluation on an actual production DocMind dataset.

### 7.3 Hard Retrieval Benchmark

Uses a corpus with overlapping topics and more ambiguous queries. It examines chunk size, embedding dimensionality, dense retrieval, and cross-encoder reranking.

### 7.4 SciFact Benchmark

SciFact is a public scientific fact-verification benchmark from the BEIR collection. The four-configuration experiment compares:

1. TF-IDF.
2. TF-IDF with cross-encoder reranking.
3. MiniLM dense retrieval.
4. MiniLM dense retrieval with cross-encoder reranking.

Experiment settings:

- 300 evaluation queries.
- 5,183 corpus documents.
- 8,778 text chunks.
- Random seed `20261205`.
- Dense model: `sentence-transformers/all-MiniLM-L6-v2`.
- Reranking model: `cross-encoder/ms-marco-MiniLM-L-6-v2`.
- Top-30 reranking candidate set and final top-10 results.
- 10,000 bootstrap samples and 20,000 permutation samples.
- Significance threshold α = 0.05.

#### SciFact nDCG@5 Results

| Retrieval configuration | nDCG@5 |
|---|---:|
| TF-IDF | 0.5413 |
| TF-IDF + reranking | 0.6463 |
| MiniLM | 0.6188 |
| MiniLM + reranking | 0.6728 |

Reranking improved nDCG@5 for both retrieval approaches in this experiment. Paired permutation comparisons showed statistically significant improvements:

- TF-IDF versus TF-IDF with reranking: p < 0.0001.
- MiniLM versus MiniLM with reranking: p = 0.0004.

Additional retrieval results:

| Retrieval configuration | Recall@5 | MRR |
|---|---:|---:|
| TF-IDF | 0.6372 | 0.5307 |
| TF-IDF + reranking | 0.7266 | 0.6343 |

For the raw TF-IDF experiment, the answer-relevance difference was not statistically significant, faithfulness remained unchanged, and the original TF-IDF configuration had better context utilization. Retrieval and answer-related metrics should therefore be examined separately.

Saved results are in:

`scifact_rerank_experiment/results/scifact_rerank_rawtfidf_seed20261205/`

The folder contains:

- `summary.csv`
- `per_query_metrics.csv`
- `comparisons.csv`
- `report.md`

These findings apply to this SciFact setup and should not be assumed to generalize to every dataset.

## 8. Human Evaluation

Human evaluation compared automated evaluation scores with human judgments. It involved:

- Three independent human raters.
- 30 evaluation questions.
- Two anonymized systems, A and B.
- 60 system responses in total.
- A five-point rating scale for relevance and faithfulness.

The raters independently assessed the responses. Their ratings were used to examine inter-rater agreement and compare human assessments with automated evaluation scores from Qwen2.5-3B-Instruct.

Anonymized human ratings are provided in:

`human_evaluation/anonymized_human_ratings.csv`

This is a separate two-system comparison, not a direct human comparison of all four SciFact retrieval configurations.

## 9. Installation and Setup

### Requirements

- Python 3.10 or newer.
- pip.
- Git.
- Internet access for installing packages and downloading pretrained models when dense retrieval or cross-encoder reranking is used.

### Step 1 – Clone the repository

```bash
git clone https://github.com/shrutirao1210/Statistical-RAG-Retrieval-Evaluation.git
cd Statistical-RAG-Retrieval-Evaluation
```

### Step 2 – Create a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux or macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 – Install dependencies

For standard dependencies and test tools:

```bash
pip install -e ".[dev]"
```

For Sentence Transformers and cross-encoder reranking:

```bash
pip install -e ".[dense,dev]"
```

Dense models are downloaded the first time they are used if they are not already available locally.

## 10. Running the Experiments

Run commands from the repository root, with the virtual environment activated.

The command-line interface uses:

```bash
python -m rag_eval run --config PATH_TO_CONFIG
```

The `--config` argument specifies the YAML configuration file. An optional `--output` argument can override the configured output directory:

```bash
python -m rag_eval run --config configs/default.yaml --output results/my_experiment
```

### 10.1 Default demonstration experiment

```bash
python -m rag_eval run --config configs/default.yaml
```

Output directory: `results/`

### 10.2 DocMind case study

```bash
python -m rag_eval run --config configs/docmind.yaml
```

Output directory: `results/docmind/`

### 10.3 Hard retrieval benchmark

```bash
python -m rag_eval run --config configs/hard.yaml
```

Output directory: `results/hard/`

### 10.4 Hard MiniLM experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/hard_minilm.yaml
```

Output directory: `results/hard_minilm/`

### 10.5 Revised hard MiniLM experiment

```bash
python -m rag_eval run --config configs/hard_minilm_revised.yaml
```

Output directory: `results/hard_minilm_revised/`

### 10.6 Hard reranking experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/hard_rerank.yaml
```

Output directory: `results/hard_rerank/`

### 10.7 SciFact two-configuration experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/scifact.yaml
```

Output directory: `results/scifact_test/`

### 10.8 Four-configuration SciFact reranking experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run the experiment using the updated configuration:

```bash
python -m rag_eval run --config scifact_rerank_experiment/configs/scifact_rerank.yaml
```

The experiment configuration specifies the dataset inputs and output location.

## 11. Running Tests

The repository includes automated tests for dataset loading and validation, retrieval metrics, generation-related metrics, statistical calculations, pipeline functionality, judge implementations and validation, and end-to-end experiment execution.

Install development dependencies:

```bash
pip install -e ".[dev]"
```

Run the complete test suite from the repository root:

```bash
pytest
```

For more detailed test output:

```bash
pytest -v
```

## 12. Understanding the Results

Each experiment writes results to the output directory specified in its YAML configuration.

| File | Purpose |
|---|---|
| `summary.csv` | Aggregate metric results for each retrieval configuration, including means and confidence intervals. |
| `per_query_metrics.csv` | Metric values for individual evaluation questions and configurations. |
| `comparisons.csv` | Paired statistical comparisons between configurations, including differences and p-values. |
| `report.md` | Human-readable summary of experiment results. |
| `mde.csv` | Minimum detectable effect analysis, where produced by the experiment. |

The SciFact reranking experiment's saved results include `summary.csv`, `per_query_metrics.csv`, `comparisons.csv`, and `report.md`.

### How to interpret the results

- Use `summary.csv` to compare average performance across retrieval configurations.
- Use `per_query_metrics.csv` to investigate individual questions.
- Use `comparisons.csv` to examine paired differences and statistical significance.
- Use `report.md` for a readable summary of the experiment.
- Use `mde.csv`, when available, to examine minimum detectable effects.

A higher retrieval score is not automatically evidence of a statistically significant improvement. Consider the paired comparison, p-value, and confidence interval together.

## 13. Reproducibility

The project supports reproducibility through configuration files, saved experiment outputs, and automated tests.

For consistent experiments:

- Run commands from the repository root.
- Use the supplied YAML configurations or record any modifications.
- Keep dataset preparation and preprocessing settings consistent.
- Use the specified model identifiers.
- Record software and dependency versions.
- Preserve per-query results when performing additional statistical analysis.
- Distinguish original experiment outputs from post-processing outputs.

Configuration files specify parameters such as chunk size, overlap, top-k, embedding backend, reranking model, number of bootstrap samples, number of permutation samples, significance threshold, and random seed.

## 14. Limitations and Future Work

- Retrieval performance depends on dataset characteristics, preprocessing, and configuration choices.
- Results from controlled demonstration datasets may not generalize to larger or domain-specific datasets.
- Human evaluation covers a limited number of questions and two anonymized systems.
- Automated evaluation scores may differ from human judgments.
- The current framework uses an extractive answerer that selects two sentences from retrieved context rather than generating novel responses using a large language model.

The primary focus is the evaluation and statistical comparison of retrieval configurations. Future work can extend the framework to locally hosted generative language models and evaluate the complete RAG pipeline, including answer generation.

## 15. Summary

This project provides a statistical evaluation framework for comparing retrieval methods used in RAG systems.

By combining retrieval metrics, paired statistical testing, confidence intervals, multiple-comparison correction, and human evaluation, it goes beyond simple average-score comparisons.

The latest SciFact experiment demonstrates statistically significant improvements in retrieval ranking after cross-encoder reranking for both TF-IDF and MiniLM configurations.

Overall, the project aims to make RAG retrieval evaluation more systematic, statistically grounded, and reproducible.
