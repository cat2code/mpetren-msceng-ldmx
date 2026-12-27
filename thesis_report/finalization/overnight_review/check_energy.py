"""Reconcile the published 3e Transformer results using the local CSV exports.
From the outer repository root, run python3 <path-to-this-file>. No model loads.
"""
from pathlib import Path
import csv
from math import isclose
from statistics import median

OUTPUT = Path("ml_ldmx/outputs")
BASE = (OUTPUT / "plots_development/020_transformer_1m_best_test_performance_physical_axes"
        / "data/3e/event_metrics.csv")
ABLATION = (OUTPUT / "cosmos_baselines/report_preln_transformer_1m_20260809_032654"
            / "transformer_3e_1m_h128_l3_preln_b64_seed7/tpad_ablation/best/test")


def read(path, columns):
    with path.open(newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        index = [header.index(c) for c in columns]
        for row in reader:
            yield tuple(row[i] for i in index)


def main():
    base = read(BASE, ["event_idx", "num_hits", "aligned_correct_hits", "raw_reconstructed_energy",
                       "aligned_energy_weighted_accuracy", "optimal_prediction_label_mapping"])
    cols = ["event_idx", "num_hits", "permutation_invariant_correct_hits", "total_energy_weight",
            "permutation_invariant_energy_weighted_accuracy", "optimal_prediction_label_mapping",
            "optimal_energy_weighted_prediction_label_mapping", "energy_weighted_accuracy"]
    arms = [read(ABLATION / (label + "_event_accuracy.csv"), cols)
            for label in ("reference", "tpad_ablated")]
    hit, energy, macro, macro_e = ([0.0] * 3 for _ in range(4))
    different, unresolved = [0, 0], [0, 0]
    changes, seen = [], set()
    n_hits = total_e = 0
    event_gain_contribution = 0.0
    for b, r, a in zip(base, *arms, strict=True):
        assert b[:3] == r[:3] and r[:2] == a[:2] and b[5] == r[5]
        assert b[0] not in seen
        seen.add(b[0])
        n, e = int(b[1]), float(b[3])
        assert isclose(e, float(r[3]), rel_tol=1e-5) and r[3] == a[3]
        n_hits += n
        total_e += e
        for i, row in enumerate((b, r, a)):
            hit[i] += int(row[2])
            energy[i] += float(row[4]) * e
            macro[i] += int(row[2]) / n
            macro_e[i] += float(row[4])
        changes.append((int(r[2]) - int(a[2])) / n)
        for i, row in enumerate((r, a)):
            if row[5] != row[6]:
                different[i] += 1
                unresolved[i] += row[5] != "[0, 1, 2]"
        if r[5] != r[6]:
            event_gain_contribution += e * (float(r[4]) - float(b[4]))
    assert len(seen) == 100000
    print(len(seen), "paired events,", n_hits, "hits")
    print("Scores in % for baseline, intact ablation, removed. Last column is intact minus removed in pp.")
    for label, totals, denom in (("hit", hit, n_hits), ("event", macro, len(seen)),
                                 ("energy", energy, total_e), ("event energy", macro_e, len(seen))):
        print(label, *(f"{v * 100 / denom:.7f}" for v in totals + [totals[1] - totals[2]]))
    print("Events with different mappings, intact and removed", different)
    print("Of which neither identical to the hit mapping nor recoverable via identity score", unresolved)
    print("Intact energy gain from events with different mappings, pp", event_gain_contribution * 100 / total_e)
    print("Median paired hit change, pp", 100 * median(changes))


if __name__ == "__main__":
    main()
