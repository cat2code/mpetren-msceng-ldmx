"""Read-only TRACE consistency check. Run from outer root. Python 3.10+.
The midpoint is a post hoc diagnostic on filtered hits, not a deployment model.
"""
from collections import Counter
import csv
import json
from pathlib import Path

OUT = Path("ml_ldmx/outputs")
SLOTS = OUT / "cosmos_contributor_set_slot"
RUN = (SLOTS / "contributor_slot_1m_20260809_161449"
       / "contributor_slot_1m_h192_l3_heads8_b32_seed7")
OTHER = (SLOTS / "contributor_slot_ecal_only_1m_race_20260820_144055"
         / "ecal_only_contributor_slot_1m_h192_l3_heads8_b32_seed7_gpu")
CSV = OUT / "plots_development/019_contributor_slot_1m_best_test_origin_performance/data"


def predictions(run):
    with (run / "test_event_predictions.json").open() as stream:
        records = json.load(stream)
    result = {e["event_index"]: e for e in records}
    assert len(result) == len(records) == 100000
    return result


def main():
    native = predictions(RUN)
    errors = Counter()
    seen = set()
    for k in (2, 3):
        with (CSV / f"{k}e/event_metrics.csv").open(newline="") as stream:
            for row in csv.DictReader(stream):
                idx = int(row["event_idx"])
                assert idx not in seen
                seen.add(idx)
                rec = native[idx]
                assert rec["true_count"] == k == int(row["electron_count"])
                assert rec["predicted_count"] == 2 + (rec["slot_probability"][2] > 0.5)
                ecal = float(row["raw_reconstructed_energy"]) / 1000
                tpad = int(rec["num_tpad_tokens"])
                missed = rec["predicted_count"] != k
                energy_missed = 2 + (ecal >= 20) != k
                errors[k, "n"] += 1
                errors[k, "TRACE"] += missed
                errors[k, "20 GeV"] += energy_missed
                errors[k, "both"] += missed and energy_missed
                errors[k, "raw tracks"] += tpad != k
                errors[k, "tracks >= 3"] += 2 + (tpad >= 3) != k
    assert seen == native.keys()
    for metric in ("n", "TRACE", "20 GeV", "both", "raw tracks", "tracks >= 3"):
        print(metric, "2e, 3e, total", errors[2, metric], errors[3, metric],
              errors[2, metric] + errors[3, metric])
    if (OTHER / "test_event_predictions.json").exists():
        other = predictions(OTHER)
        paired = Counter()
        for idx, a in native.items():
            b = other[idx]
            assert all(a[q] == b[q] for q in ("true_count", "source_label", "source_file", "source_entry"))
            assert b["num_tpad_tokens"] == 0
            paired[a["predicted_count"] != a["true_count"], b["predicted_count"] != b["true_count"]] += 1
        print("Final epoch only. (TRACE wrong, ECal-only wrong)", paired)


if __name__ == "__main__":
    main()
