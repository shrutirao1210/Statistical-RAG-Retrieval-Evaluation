import math

import numpy as np

from rag_eval.judge_validation import (
    _bootstrap_correlation_ci,
    _correlation,
    _rank,
    _spearman,
)


def test_rank_uses_average_ranks_for_ties():
    assert np.allclose(_rank([4, 1, 1, 3]), [4, 1.5, 1.5, 3])


def test_spearman_detects_monotonic_association():
    assert _spearman([1, 2, 3, 4], [10, 20, 30, 40]) == 1.0
    assert _spearman([1, 2, 3, 4], [40, 30, 20, 10]) == -1.0


def test_constant_vector_correlation_is_undefined():
    assert math.isnan(_correlation([1, 1, 1], [1, 2, 3]))


def test_bootstrap_correlation_ci_contains_perfect_correlation():
    result = _bootstrap_correlation_ci(
        [1, 2, 3, 4, 5], [2, 4, 6, 8, 10],
        method="spearman", n_boot=300, seed=7,
    )
    assert np.isclose(result["estimate"], 1.0)
    assert result["ci_low"] <= 1.0 <= result["ci_high"]
    assert result["valid_bootstrap_replicates"] > 0


def test_bootstrap_correlation_ci_handles_constant_scores():
    result = _bootstrap_correlation_ci(
        [1, 1, 1, 1], [1, 2, 3, 4],
        method="spearman", n_boot=50, seed=7,
    )
    assert math.isnan(result["estimate"])
    assert math.isnan(result["ci_low"])
    assert math.isnan(result["ci_high"])
