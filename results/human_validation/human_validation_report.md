# Human Validation Report

## Evaluation design

Three independent human raters evaluated 60 answers from two systems
across 30 questions. Raters were blinded to Qwen scores.

## Inter-rater agreement

Ordinal Krippendorff's alpha:

| Dimension | Alpha |
|---|---:|
| Relevance | 0.9183 |
| Faithfulness | 0.8660 |

## Qwen 3B agreement with human ratings

Spearman correlations with the mean of the three human ratings.
Confidence intervals use 5,000 question-cluster bootstrap resamples.

| Dimension | Spearman rho | 95% bootstrap CI |
|---|---:|---:|
| Relevance | 0.6450 | [0.4474, 0.7911] |
| Faithfulness | 0.2401 | [-0.0465, 0.4563] |

## Paired human-rated system comparison

System B minus System A, paired by question.
Confidence intervals use 10,000 paired bootstrap resamples.
P-values use 20,000 paired sign-flipping permutations.

| Dimension | System A | System B | Difference | 95% CI | p-value |
|---|---:|---:|---:|---:|---:|
| Relevance | 3.5111 | 3.0444 | -0.4667 | [-0.8333, -0.1111] | 0.01835 |
| Faithfulness | 4.8667 | 4.7556 | -0.1111 | [-0.3778, 0.1111] | 0.50607 |

## Interpretation

The raters showed strong agreement on both dimensions. Qwen 3B
showed a positive association with human relevance ratings, but its
association with faithfulness ratings was weak and inconclusive.
Therefore, Qwen scores should be treated as supplementary automated
judgments rather than substitutes for human evaluation.

System A received significantly higher relevance ratings than System B.
The human faithfulness comparison did not detect a statistically
significant difference.

## Limitations

The human evaluation covers 60 answers from 30 questions and two
systems. These findings should not be generalized beyond this sample
without further evaluation.
