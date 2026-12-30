# Numerical methodology and limits

[English](METHODOLOGY.md) · [한국어](METHODOLOGY.ko.md) · [Home](README.md)

For each panel, the Tenconic score on a 0–100 scale is `100 × score_sum / question_count` using the six aggregates in `data/aggregates.json`. The six counts sum to 11,107. Binary judgment and multiple-choice panels have integer sums. BEAM sums retain the saved aggregate of rubric and ordering question scores. Their component records are withheld.

The question-count weighted composite is `100 × sum(all six panel score sums) / 11107`. The five-benchmark equal composite averages the LoCoMo, LongMemEval, PersonaMem, HaluMem, and BEAM scores, where BEAM is `(BEAM100K score sum + BEAM10M score sum) / 600` before multiplying by 100. Thus the BEAM panels carry weights of 2/15 and 1/15 in the equal composite.

Peer panel scores were transcribed from the [OmniMemEval Reproduced Results](https://github.com/MemTensor/OmniMemEval/blob/0b1ea8d28aa2d3e03ac4a6aee17b3006a131da7d/docs/user_memory/results.md) snapshot of 8 October 2026. Peers with missing panels appear only in the panels they have. The two composite boards include the 12 systems with all six panels. Scores are ranked before display rounding. Exact equal scores share competition rank. The verifier compares calculated scores to the public six-decimal board display values.

The package checks arithmetic relationships among published aggregates and peer scores. It does not establish the correctness of individual judgments, source question selection, retrieval, model answers, or run conditions. Metric families differ, so composite scores are descriptive indices. No system was rerun by this package.
