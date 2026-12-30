"""Offline arithmetic check of the public aggregate memory evaluation."""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IDS = ("locomo", "lme", "beam100k", "beam10m", "personamem", "halumem")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_data():
    return json.loads((ROOT / "data" / "aggregates.json").read_text(encoding="utf-8"))


def panel_scores(data):
    require(data.get("schema_version") == 1, "schema version")
    panels = data.get("panels", [])
    require([p.get("id") for p in panels] == list(IDS), "panel IDs or order")
    require(sum(p["n"] for p in panels) == 11107, "total questions")
    scores = {}
    for panel in panels:
        n, total = panel["n"], panel["sum"]
        require(type(n) is int and n > 0, "panel count")
        require(isinstance(total, (int, float)) and math.isfinite(total) and 0 <= total <= n, "panel sum")
        scores[panel["id"]] = total / n
    return scores


def composites(scores, counts):
    questions = sum(scores[k] * counts[k] for k in IDS) / sum(counts.values())
    beam = (scores["beam100k"] * counts["beam100k"] + scores["beam10m"] * counts["beam10m"]) / (counts["beam100k"] + counts["beam10m"])
    equal = (scores["locomo"] + scores["lme"] + beam + scores["personamem"] + scores["halumem"]) / 5
    return questions, equal


def ranked(entries):
    ordered = sorted(entries, key=lambda e: (-e[1], e[0].casefold()))
    output = []
    previous = None
    rank = 0
    for position, (name, value) in enumerate(ordered, 1):
        if previous is None or value != previous:
            rank = position
        output.append([name, rank, 100 * value])
        previous = value
    return output


def build_boards(data):
    tenconic = panel_scores(data)
    counts = {p["id"]: p["n"] for p in data["panels"]}
    systems = {data["system"]: tenconic}
    for peer in data["peers"]:
        name = peer["system"]
        require(name not in systems, "duplicate system")
        scores = peer["scores"]
        require(set(scores) == set(IDS), "peer panel coverage keys")
        for value in scores.values():
            require(value is None or (isinstance(value, (int, float)) and math.isfinite(value) and 0 <= value <= 1), "peer score")
        systems[name] = scores
    boards = {}
    for key in IDS:
        boards[key] = ranked([(name, scores[key]) for name, scores in systems.items() if scores[key] is not None])
    complete = {name: scores for name, scores in systems.items() if all(scores[key] is not None for key in IDS)}
    require(len(complete) == 12, "full-coverage system count")
    boards["questions"] = ranked([(name, composites(scores, counts)[0]) for name, scores in complete.items()])
    boards["equal"] = ranked([(name, composites(scores, counts)[1]) for name, scores in complete.items()])
    return boards


def check_published(boards, published):
    require(set(boards) == set(published), "published board names")
    for key, expected in published.items():
        actual = boards[key]
        require(len(actual) == len(expected), f"{key}: number of systems")
        for observed, saved in zip(actual, expected):
            require(observed[:2] == saved[:2], f"{key}: system or rank")
            require(abs(observed[2] - saved[2]) <= 0.00000051, f"{key}: displayed score")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print recalculated eight boards")
    args = parser.parse_args()
    boards = build_boards(load_data())
    published = json.loads((ROOT / "results" / "published-standings.json").read_text(encoding="utf-8"))["boards"]
    check_published(boards, published)
    if args.json:
        print(json.dumps(boards, ensure_ascii=False, indent=2))
    else:
        print("PASS: eight boards match the published six-decimal scores and ranks.")
        for key in ("questions", "equal", *IDS):
            row = next(x for x in boards[key] if x[0] == "Tenconic")
            print(f"{key}: rank {row[1]}, {row[2]:.6f}/100")


if __name__ == "__main__":
    main()
