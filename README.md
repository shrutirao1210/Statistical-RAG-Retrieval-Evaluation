# Statistical RAG Retrieval Evaluation

A framework for evaluating and statistically comparing retrieval methods used in Retrieval-Augmented Generation (RAG) systems.

This project investigates how different retrieval techniques affect the quality of retrieved information, whether reranking improves retrieval performance, and whether observed improvements are statistically meaningful.

It combines information-retrieval metrics, statistical testing, confidence intervals, and human evaluation to provide a systematic approach to evaluating retrieval configurations.

---

## 1. Understanding the Project

### What is Retrieval-Augmented Generation (RAG)?

Retrieval-Augmented Generation (RAG) is an approach in which a system retrieves relevant information from a document collection before using that information to answer a question.

A typical RAG pipeline has three stages:

1. **Retrieval:** Finds documents relevant to a user's question.
2. **Reranking (optional):** Reorders retrieved documents to place the most relevant ones higher.
3. **Answer extraction or generation:** Uses information from the retrieved documents to produce an answer.

The quality of the final answer depends partly on whether the retrieval stage finds the right information.

### What does this project evaluate?

This project focuses primarily on retrieval evaluation and statistical comparison.

It investigates:

- How effectively different methods retrieve relevant documents.
- Whether dense retrieval performs differently from traditional keyword-based retrieval.
- Whether cross-encoder reranking improves retrieval quality.
- Whether observed performance differences are statistically significant.
- How consistent automated evaluation scores are with human judgments.

The current framework uses an **extractive answerer** that selects up to two sentences from retrieved context. It does not generate novel answers using a large language model.

Therefore, the primary contribution is the systematic evaluation of retrieval configurations rather than a complete evaluation of a generative RAG chatbot.

---

## 2. Project Objectives

The main objectives are:

- Compare traditional keyword-based and dense retrieval methods.
- Evaluate the impact of cross-encoder reranking.
- Measure retrieval quality using standard information-retrieval metrics.
- Use paired statistical tests to compare retrieval configurations.
- Estimate uncertainty using bootstrap confidence intervals.
- Apply Holm–Bonferroni correction for multiple comparisons.
- Compare automated evaluation scores with human ratings.
- Support reproducible experiments through configuration files and saved results.

---

## 3. How the Framework Works

The evaluation workflow follows these stages.

**Step 1 – Dataset preparation**

The framework loads a document corpus and an evaluation set containing questions and their relevant document IDs.

**Step 2 – Document chunking**

Documents are divided into smaller text chunks according to the chunk size and overlap specified in the experiment configuration.

**Step 3 – Retrieval**

The framework creates an index and retrieves candidate chunks for each evaluation question.

**Step 4 – Optional reranking**

When a cross-encoder is configured, it scores the retrieved candidates and reorders them. The framework then retains the required number of top results.

**Step 5 – Answer extraction**

The framework selects up to two sentences from the retrieved context to form an extractive answer.

**Step 6 – Metric calculation**

Retrieval metrics are calculated for each question. Generation-related diagnostic measures are also calculated using the configured evaluation judge.

**Step 7 – Statistical analysis**

The framework calculates aggregate results, bootstrap confidence intervals, and paired permutation comparisons. Holm–Bonferroni correction is applied to the metric comparisons within each configuration pair.

**Step 8 – Reporting**

The results are saved as CSV files and a Markdown report.

---

## 4. Retrieval Methods

The project supports the following retrieval approaches.

| Method | Description |
|---|---|
| TF-IDF | Traditional keyword-based retrieval using term importance. |
| MiniLM | Dense retrieval using sentence embeddings to represent semantic meaning. |
| Cross-encoder reranking | A second-stage model that evaluates query-document relevance and reorders candidate results. |

### Embedding backends

The framework supports two embedding backends:

- **TF-IDF:** An offline backend that can optionally use Truncated SVD for dimensionality reduction. It does not require downloading a pretrained embedding model.
- **Sentence Transformers:** A dense embedding backend that uses pretrained models such as `sentence-transformers/all-MiniLM-L6-v2`.

The default backend is TF-IDF. Dense retrieval must be selected in the relevant experiment configuration.

---

## 5. Evaluation Metrics

### Retrieval metrics

| Metric | Meaning |
|---|---|
| Precision@k | Proportion of the top k retrieved documents that are relevant. |
| Recall@k | Proportion of all relevant documents retrieved within the top k results. |
| nDCG@k | Measures ranking quality, giving greater importance to relevant documents appearing higher in the ranking. |
| Hit Rate@k | Indicates whether at least one relevant document appears in the top k results. |
| MRR | Mean Reciprocal Rank, measuring the position of the first relevant result across questions. |

The supplied experiment configurations calculate these metrics at k = 1, 3, and 5.

### Generation-related diagnostic metrics

The framework also calculates:

- **Faithfulness:** Whether the answer is supported by the retrieved context.
- **Answer relevance:** Whether the answer addresses the evaluation question.
- **Context utilization:** How effectively the retrieved context supports the answer.

These are supporting diagnostic measures. They should not be interpreted as a comprehensive evaluation of generative RAG performance.

---

## 6. Statistical Analysis

Comparing average metric values alone does not establish whether one retrieval configuration performs significantly better than another.

The framework therefore includes:

- **Paired permutation tests:** Assess whether observed differences between configurations are statistically meaningful.
- **Paired bootstrap confidence intervals:** Estimate uncertainty around metric values and paired differences.
- **Holm–Bonferroni correction:** Controls the family-wise error rate when multiple metric hypotheses are tested.
- **Per-query comparisons:** Preserve individual question-level results for more detailed analysis.

The significance threshold used in the supplied configurations is α = 0.05.

Confidence intervals and permutation tests quantify uncertainty differently. A confidence interval excluding zero does not necessarily imply that the corresponding permutation test is statistically significant.

The experiment runner applies Holm–Bonferroni correction to the metrics within each requested configuration-pair comparison.

---

## 7. Experiments Included

The repository contains the following experiment configurations.

| Configuration | Purpose |
|---|---|
| `configs/default.yaml` | Controlled demonstration experiment comparing baseline retrieval, larger chunks, and reduced embedding dimensionality. |
| `configs/docmind.yaml` | Case study comparing TF-IDF, MiniLM, and MiniLM with cross-encoder reranking. |
| `configs/hard.yaml` | Hard retrieval benchmark comparing chunk-size and embedding-dimensionality settings. |
| `configs/hard_minilm.yaml` | Hard benchmark comparing TF-IDF, MiniLM, and reranked MiniLM. |
| `configs/hard_minilm_revised.yaml` | Revised hard MiniLM experiment. |
| `configs/hard_rerank.yaml` | Hard benchmark comparing baseline retrieval with reranking. |
| `configs/scifact.yaml` | SciFact experiment comparing TF-IDF and MiniLM. |
| `configs/scifact_rerank.yaml` | Four-configuration SciFact experiment including reranking. |

### 7.1 Controlled Demonstration Experiment

The default experiment uses a small demonstration corpus to compare:

- Baseline retrieval.
- Larger document chunks.
- Reduced embedding dimensionality.

It helps demonstrate how configuration choices affect retrieval and answer-related diagnostic metrics.

### 7.2 DocMind Case Study

The DocMind configuration compares:

1. TF-IDF baseline.
2. MiniLM dense retrieval.
3. MiniLM with cross-encoder reranking.

This is a case study using the repository's demonstration corpus. It is not an evaluation on an actual production DocMind dataset.

### 7.3 Hard Retrieval Benchmark

The hard benchmark uses a corpus with overlapping topics and more ambiguous queries.

It examines the effects of:

- Chunk size.
- Embedding dimensionality.
- Dense retrieval.
- Cross-encoder reranking.

### 7.4 SciFact Benchmark

SciFact is a public scientific fact-verification benchmark from the BEIR collection.

The repository includes the original SciFact dataset files and an adapted corpus/evaluation format.

The four-configuration SciFact experiment compares:

1. TF-IDF.
2. TF-IDF with cross-encoder reranking.
3. MiniLM dense retrieval.
4. MiniLM dense retrieval with cross-encoder reranking.

The experiment uses:

- 300 evaluation queries.
- 5,183 corpus documents.
- 339 relevance links.
- `sentence-transformers/all-MiniLM-L6-v2` for dense retrieval.
- `cross-encoder/ms-marco-MiniLM-L-6-v2` for reranking.
- A top-30 reranking candidate set and final top-10 results.

#### SciFact nDCG@5 Results

| Retrieval configuration | nDCG@5 |
|---|---:|
| TF-IDF | 0.2634 |
| TF-IDF + reranking | 0.4753 |
| MiniLM | 0.6188 |
| MiniLM + reranking | 0.6728 |

The results show improved nDCG@5 after reranking for both TF-IDF and MiniLM retrieval.

The paired comparisons show statistically significant improvements after Holm correction:

- TF-IDF versus TF-IDF with reranking: adjusted p = 0.0008.
- MiniLM versus MiniLM with reranking: adjusted p = 0.0077.

These findings apply to this SciFact experiment and should not be assumed to generalize to every dataset.

---

## 8. Human Evaluation

Human evaluation was conducted to compare automated evaluation scores with human judgments.

The evaluation involved:

- Three independent human raters.
- 30 evaluation questions.
- Two anonymized systems, A and B.
- 60 system responses in total.
- A five-point rating scale for relevance and faithfulness.

The raters independently assessed the responses. Their ratings were used to examine inter-rater agreement and compare human assessments with automated evaluation scores from Qwen2.5-3B-Instruct.

The anonymized human ratings are provided in:

`human_evaluation/anonymized_human_ratings.csv`

This human evaluation is a separate two-system comparison. It is not a direct human comparison of all four SciFact retrieval configurations.

---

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

For the standard dependencies and test tools:

```bash
pip install -e ".[dev]"
```

For experiments that use Sentence Transformers and cross-encoder reranking:

```bash
pip install -e ".[dense,dev]"
```

The dense models are downloaded the first time they are used if they are not already available locally.

---

## 10. Running the Experiments

Run commands from the repository root, with the virtual environment activated.

The command-line interface uses this format:

```bash
python -m rag_eval run --config PATH_TO_CONFIG
```

The `--config` argument specifies the YAML configuration file to load.

An optional `--output` argument can override the output directory defined in the configuration:

```bash
python -m rag_eval run --config configs/default.yaml --output results/my_experiment
```

### 10.1 Run the default demonstration experiment

```bash
python -m rag_eval run --config configs/default.yaml
```

Output directory: `results/`

### 10.2 Run the DocMind case study

```bash
python -m rag_eval run --config configs/docmind.yaml
```

Output directory: `results/docmind/`

### 10.3 Run the hard retrieval benchmark

```bash
python -m rag_eval run --config configs/hard.yaml
```

Output directory: `results/hard/`

### 10.4 Run the hard MiniLM experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/hard_minilm.yaml
```

Output directory: `results/hard_minilm/`

### 10.5 Run the revised hard MiniLM experiment

```bash
python -m rag_eval run --config configs/hard_minilm_revised.yaml
```

Output directory: `results/hard_minilm_revised/`

### 10.6 Run the hard reranking experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/hard_rerank.yaml
```

Output directory: `results/hard_rerank/`

### 10.7 Run the SciFact two-configuration experiment

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/scifact.yaml
```

Output directory: `results/scifact_test/`

### 10.8 Run the four-configuration SciFact reranking experiment

For this experiment, use the adapted SciFact dataset included in the repository.

Set the dataset paths in `configs/scifact_rerank.yaml` as follows:

```yaml
corpus_path: datasets/scifact_adapted/corpus
eval_path: datasets/scifact_adapted/eval_set.json
```

Install dense dependencies:

```bash
pip install -e ".[dense,dev]"
```

Run:

```bash
python -m rag_eval run --config configs/scifact_rerank.yaml
```

Output directory: `results/scifact_rerank_top30/`

The first run may take longer because the embedding and reranking models may need to be downloaded.

---

## 11. Running Tests

The repository includes automated tests for:

- Dataset loading and validation.
- Retrieval metrics.
- Generation-related metrics.
- Statistical calculations.
- Pipeline functionality.
- Judge implementations and validation.
- End-to-end experiment execution.

Install the development dependencies:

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

---

## 12. Understanding the Results

Each experiment writes its results to the output directory specified in its YAML configuration.

The main output files are:

| File | Purpose |
|---|---|
| `summary.csv` | Aggregate metric results for each retrieval configuration, including means and confidence intervals. |
| `per_query_metrics.csv` | Metric values for individual evaluation questions and configurations. |
| `comparisons.csv` | Paired statistical comparisons between configurations, including differences, p-values, and Holm-adjusted p-values. |
| `report.md` | Human-readable summary of experiment results. |
| `mde.csv` | Minimum detectable effect analysis, where produced by the experiment. |

The saved SciFact reranking results also include:

| File | Purpose |
|---|---|
| `comparisons_holm.csv` | Separately saved Holm-adjusted comparison results for the SciFact reranking experiment. |

### How to interpret the results

- Use `summary.csv` to compare average performance across retrieval configurations.
- Use `per_query_metrics.csv` to investigate individual questions.
- Use `comparisons.csv` to examine paired differences and statistical significance.
- Use `report.md` for a readable summary of the experiment.
- Use `mde.csv`, when available, to examine minimum detectable effects.

A higher retrieval score is not automatically evidence of a statistically significant improvement. Consider the paired comparison, adjusted p-value, and confidence interval together.

---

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

The configuration files specify parameters such as chunk size, overlap, top-k, embedding backend, reranking model, number of bootstrap samples, number of permutation samples, significance threshold, and random seed.

---

## 14. Limitations and Future Work

The project has several limitations:

- Retrieval performance depends on dataset characteristics, preprocessing, and configuration choices.
- Results from controlled demonstration datasets may not generalize to larger or domain-specific datasets.
- Human evaluation covers a limited number of questions and two anonymized systems.
- Automated evaluation scores may differ from human judgments.
- The current framework uses an extractive answerer that selects two sentences from retrieved context rather than generating novel responses using a large language model.

The primary focus is therefore the evaluation and statistical comparison of retrieval configurations.

Future work can extend the framework to locally hosted generative language models and evaluate the complete RAG pipeline, including answer generation.

---

## 15. Summary

This project provides a statistical evaluation framework for comparing retrieval methods used in RAG systems.

By combining retrieval metrics, paired statistical testing, confidence intervals, multiple-comparison correction, and human evaluation, it goes beyond simple average-score comparisons.

The SciFact experiment demonstrates improvements in retrieval ranking after cross-encoder reranking for both TF-IDF and MiniLM configurations.

Overall, the project aims to make RAG retrieval evaluation more systematic, statistically grounded, and reproducible.
