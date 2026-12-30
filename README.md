# Tenconic Memory Evaluation

**English** | [한국어](README.ko.md)

Tenconic placed **second among 12 systems** with complete results across 11,107 questions. It scored **63.1416/100** by question count and **72.5138/100** with equal weight for each of five benchmark families.

Release `v9-20261230` publishes six panel totals, question counts and public peer panel scores. It provides the [leaderboard](LEADERBOARD.md), [methodology](METHODOLOGY.md), [license information](LICENSE.md), and [third-party attribution](THIRD_PARTY_NOTICES.md). The [web presentation](https://tenconic-ai.github.io/benchmark-results/memory-evaluation/) summarizes this study.

[Download the offline ZIP](https://github.com/tenconic-ai/tenconic-memory-evaluation/releases/download/v9-20261230/tenconic-memory-evaluation-aggregate-v9-20261230.zip) and extract it. Run these commands from the extracted folder using Python 3.10 or later.

```text
python -B verify.py
python -B verify.py --json
python -B -m unittest discover -s tests -v
```

The verifier uses only the Python standard library and works offline. It recalculates all six panel scores, the question-count weighted and five-benchmark equal composites, and the eight published boards. It checks their displayed scores and ranks against `results/published-standings.json`. Peer data and its source are in `data/aggregates.json`.

## Verification limit

The release contains no question, category sequence, individual score, judgment, rubric item, event position, model answer, prompt, retrieval trace, or product implementation. It permits arithmetic checks of the published aggregates and standings. It cannot independently establish that the panel totals came from valid question judgments or reproduce a model evaluation. Peer values come from a separate public evaluation and use its published rounding. Earlier configuration selection prevents a blind holdout claim.
