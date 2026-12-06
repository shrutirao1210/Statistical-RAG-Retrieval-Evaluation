"""Multi-configuration validation of LocalJudge against a reference LLM judge.

Example (Qwen is downloaded on first use):
python -m rag_eval.judge_validation --config configs/hard.yaml \
    --sample-size 30 --judge-backend transformers

The command scores the same questions under every retrieval configuration,
then reports per-configuration judge correlations with bootstrap confidence
intervals and paired direction-of-difference checks across configurations.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from statistics import mean
from typing import Sequence

import numpy as np

from rag_eval.config import load_config
from rag_eval.dataset import load_corpus, load_eval_set
from rag_eval.embeddings import build_embedder
from rag_eval.judges import build_judge
from rag_eval.pipeline import Retriever, chunk_document, extractive_answer

METRICS = ("faithfulness", "answer_relevance", "context_utilization")


def _rank(values: Sequence[float]) -> np.ndarray:
    """Average ranks for ties, implemented without a SciPy dependency."""
    values = np.asarray(values, dtype=float)
    order = np.argsort(values, kind="stable")
    ranks = np.empty(len(values), dtype=float)
    i = 0
    while i < len(order):
        j = i + 1
        while j < len(order) and values[order[j]] == values[order[i]]:
            j += 1
        ranks[order[i:j]] = (i + 1 + j) / 2.0
        i = j
    return ranks


def _correlation(a: Sequence[float], b: Sequence[float]) -> float:
    x, y = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("correlation requires at least two paired scores")
    if np.std(x) == 0 or np.std(y) == 0:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1])


def _spearman(a: Sequence[float], b: Sequence[float]) -> float:
    return _correlation(_rank(a), _rank(b))


def _bootstrap_correlation_ci(
    a: Sequence[float], b: Sequence[float], *, method: str,
    n_boot: int = 5000, confidence: float = 0.95, seed: int = 20261205,
) -> dict[str, float | int | str]:
    """Paired percentile bootstrap CI for Pearson or Spearman correlation."""
    x, y = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("bootstrap correlation requires >=3 paired observations")
    fn = _spearman if method == "spearman" else _correlation
    point = fn(x, y)
    rng = np.random.default_rng(seed)
    samples = np.empty(n_boot, dtype=float)
    for i in range(n_boot):
        idx = rng.integers(0, len(x), size=len(x))
        samples[i] = fn(x[idx], y[idx])
    finite = samples[np.isfinite(samples)]
    if len(finite) == 0:
        low = high = float("nan")
    else:
        alpha = 1.0 - confidence
        low, high = np.percentile(finite, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return {"estimate": point, "ci_low": float(low), "ci_high": float(high),
            "confidence": confidence, "n_boot": n_boot,
            "valid_bootstrap_replicates": int(len(finite))}


def _bootstrap_mean_ci(values: Sequence[float], *, n_boot: int = 5000,
                        confidence: float = 0.95, seed: int = 20261205) -> tuple[float, float]:
    x = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    means = x[rng.integers(0, len(x), size=(n_boot, len(x)))].mean(axis=1)
    alpha = 1.0 - confidence
    low, high = np.percentile(means, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(low), float(high)


def _make_retrieval(cfg, retrieval_config, corpus):
    chunks = []
    for doc in corpus:
        chunks.extend(chunk_document(doc.doc_id, doc.text,
                                     retrieval_config.chunk_size,
                                     retrieval_config.overlap))
    if retrieval_config.embedder_name is not None:
        embedder = build_embedder(retrieval_config.embedder_name,
                                  **retrieval_config.embedder_kwargs)
    else:
        embedder = build_embedder(cfg.embedder_name, **cfg.embedder_kwargs)
    retriever = Retriever(embedder, cfg.index_kind)
    retriever.index(chunks)
    return embedder, retriever


def compare_judges(config_path: str | Path, *, sample_size: int = 30,
                   output_dir: str | Path | None = None,
                   model: str = "Qwen/Qwen2.5-3B-Instruct",
                   base_url: str = "https://api.openai.com/v1",
                   judge_backend: str = "transformers", n_boot: int = 5000,
                   seed: int = 20261205) -> dict:
    cfg = load_config(config_path)
    corpus = load_corpus(cfg.corpus_path)
    examples = load_eval_set(cfg.eval_path)[:sample_size]
    if len(examples) < 3:
        raise ValueError("judge validation requires at least three evaluation examples")

    local = build_judge("local", **cfg.judge_kwargs)
    if judge_backend == "llm":
        reference_judge = build_judge("llm", model=model, base_url=base_url)
    else:
        reference_judge = build_judge(judge_backend, model=model)

    records: list[dict] = []
    config_order = [c.name for c in cfg.configs]
    for retrieval_config in cfg.configs:
        embedder, retriever = _make_retrieval(cfg, retrieval_config, corpus)
        reranker = None
        if retrieval_config.rerank_model:
            # Load once per configuration, not once per evaluation question.
            from rag_eval.pipeline import CrossEncoderReranker
            reranker = CrossEncoderReranker(retrieval_config.rerank_model)
        for example in examples:
            if reranker is not None:
                candidates = retriever.retrieve(example.question,
                                                retrieval_config.rerank_candidates)
                retrieved = reranker.rerank(example.question, candidates)[:retrieval_config.top_k]
            else:
                retrieved = retriever.retrieve(example.question, retrieval_config.top_k)
            answer = extractive_answer(example.question, retrieved, embedder,
                                       max_sentences=cfg.answer_sentences)
            contexts = [item.chunk.text for item in retrieved]
            local_scores = local.score(example.question, answer, contexts).as_dict()
            reference_scores = reference_judge.score(example.question, answer, contexts).as_dict()
            row = {"config": retrieval_config.name, "id": example.example_id}
            for metric in METRICS:
                row[f"local_{metric}"] = float(local_scores[metric])
                row[f"reference_{metric}"] = float(reference_scores[metric])
            records.append(row)

    by_config_metric: dict[str, dict] = {}
    for config_name in config_order:
        subset = [r for r in records if r["config"] == config_name]
        by_config_metric[config_name] = {}
        for metric in METRICS:
            lv = [r[f"local_{metric}"] for r in subset]
            rv = [r[f"reference_{metric}"] for r in subset]
            by_config_metric[config_name][metric] = {
                "spearman": _bootstrap_correlation_ci(lv, rv, method="spearman",
                    n_boot=n_boot, seed=seed),
                "pearson": _bootstrap_correlation_ci(lv, rv, method="pearson",
                    n_boot=n_boot, seed=seed + 1),
                "local_mean": mean(lv), "reference_mean": mean(rv),
                "mean_absolute_error": mean(abs(a-b) for a,b in zip(lv, rv)),
                "n": len(subset),
            }

    # Direction check: compare each pair of retrieval configurations on the
    # same questions. A positive delta means config_a scores higher than config_b.
    direction_rows: list[dict] = []
    for i, config_a in enumerate(config_order):
        for config_b in config_order[i + 1:]:
            a_rows = {r["id"]: r for r in records if r["config"] == config_a}
            b_rows = {r["id"]: r for r in records if r["config"] == config_b}
            shared = sorted(set(a_rows) & set(b_rows))
            for metric in METRICS:
                local_delta = [a_rows[q][f"local_{metric}"] - b_rows[q][f"local_{metric}"] for q in shared]
                ref_delta = [a_rows[q][f"reference_{metric}"] - b_rows[q][f"reference_{metric}"] for q in shared]
                local_mean, ref_mean = mean(local_delta), mean(ref_delta)
                local_ci = _bootstrap_mean_ci(local_delta, n_boot=n_boot, seed=seed)
                ref_ci = _bootstrap_mean_ci(ref_delta, n_boot=n_boot, seed=seed + 1)
                local_dir = int(np.sign(local_mean))
                ref_dir = int(np.sign(ref_mean))
                direction_rows.append({
                    "config_a": config_a, "config_b": config_b, "metric": metric,
                    "n": len(shared), "local_delta_a_minus_b": local_mean,
                    "local_delta_ci_low": local_ci[0], "local_delta_ci_high": local_ci[1],
                    "reference_delta_a_minus_b": ref_mean,
                    "reference_delta_ci_low": ref_ci[0], "reference_delta_ci_high": ref_ci[1],
                    "local_direction": local_dir, "reference_direction": ref_dir,
                    "same_direction": bool(local_dir == ref_dir),
                    "both_nonzero_same_direction": bool(local_dir == ref_dir and local_dir != 0),
                    "ci_direction_agreement": bool(
                        (local_ci[0] > 0 and ref_ci[0] > 0) or
                        (local_ci[1] < 0 and ref_ci[1] < 0)
                    ),
                })

    summary = {
        "sample_size": len(examples), "configurations": config_order,
        "model": model, "judge_backend": judge_backend,
        "bootstrap": {"method": "paired percentile bootstrap", "n_boot": n_boot,
                      "confidence": 0.95, "seed": seed},
        "correlations_by_configuration": by_config_metric,
        "direction_of_difference": direction_rows,
        "interpretation_note": (
            "Reference judge is not human ground truth. Bootstrap intervals quantify "
            "sampling uncertainty on this fixed evaluation sample. Constant score "
            "vectors yield undefined correlations. Direction checks compare paired "
            "configuration deltas and are descriptive, not a substitute for human validation."
        ),
    }
    out = Path(output_dir) if output_dir else cfg.output_dir / "judge_validation_multi"
    out.mkdir(parents=True, exist_ok=True)
    csv_path = out / "judge_validation.csv"
    json_path = out / "judge_validation.json"
    direction_path = out / "judge_direction_checks.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader(); writer.writerows(records)
    with direction_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(direction_rows[0]))
        writer.writeheader(); writer.writerows(direction_rows)
    json_path.write_text(json.dumps(summary, indent=2, allow_nan=True) + "\n", encoding="utf-8")
    summary["csv_path"] = str(csv_path)
    summary["json_path"] = str(json_path)
    summary["direction_csv_path"] = str(direction_path)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate LocalJudge against a reference LLM judge across retrieval configurations.")
    parser.add_argument("--config", required=True)
    parser.add_argument("--sample-size", type=int, default=30)
    parser.add_argument("--output", default=None)
    parser.add_argument("--model", default="Qwen/Qwen2.5-3B-Instruct")
    parser.add_argument("--base-url", default="https://api.openai.com/v1")
    parser.add_argument("--judge-backend", choices=["transformers", "llm"], default="transformers")
    parser.add_argument("--n-boot", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=20261205)
    args = parser.parse_args()
    result = compare_judges(args.config, sample_size=args.sample_size,
        output_dir=args.output, model=args.model, base_url=args.base_url,
        judge_backend=args.judge_backend, n_boot=args.n_boot, seed=args.seed)
    print(json.dumps(result, indent=2, allow_nan=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
