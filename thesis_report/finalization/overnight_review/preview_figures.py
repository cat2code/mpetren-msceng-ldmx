"""Create two review-only figures from saved numbers. Never touches the manuscript.
Run from the outer root with Python, Matplotlib and NumPy. Pass a new output directory.
"""
import csv
import json
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

OUT = Path("ml_ldmx/outputs")
PROFILE = OUT / "plots_development/020_transformer_1m_best_test_performance_physical_axes"
TRACE = (OUT / "cosmos_contributor_set_slot/contributor_slot_1m_20260809_161449"
         / "contributor_slot_1m_h192_l3_heads8_b32_seed7")
NAVY = "#163551"
TEAL = "#006E76"
ORANGE = "#B3480C"


def save(fig, target):
    fig.savefig(target.with_suffix(".pdf"), facecolor="white", metadata={"CreationDate": None})
    fig.savefig(target.with_suffix(".png"), dpi=190, facecolor="white")
    plt.close(fig)


def profile_figure(dest):
    manifest = json.loads((PROFILE / "manifest.json").read_text())
    assert manifest["split"] == "test"
    fig, axes = plt.subplots(2, 1, figsize=(7, 4.65), sharex=True, sharey=True)
    fig.subplots_adjust(left=.095, right=.97, top=.86, bottom=.13, hspace=.23)
    for k, ax in zip((2, 3), axes):
        with (PROFILE / f"data/{k}e/layer_profiles.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        x = np.arange(1, 33)
        assert [int(r["layer"]) for r in rows] == list(x)

        def data(name):
            return 100 * np.array([float(r[name]) for r in rows])

        for key, name, colour, marker, style in (
                ("aligned_event_layer_accuracy", "Assignment accuracy", TEAL, "o", "-"),
                ("mean_confidence", "Confidence", ORANGE, "s", "--")):
            for r in rows:
                method = "event_bootstrap" if int(r["num_events"]) <= 20000 else "normal_approximation"
                assert r[key + "_ci_method"] == method
            y, lo, hi = [data(key + suffix) for suffix in ("_mean", "_ci_low", "_ci_high")]
            assert ((lo <= y) & (y <= hi)).all()
            ax.fill_between(x, lo, hi, color=colour, alpha=.16, lw=0)
            ax.plot(x, y, style, color=colour, lw=1.6, marker=marker, ms=3.1,
                    markeredgewidth=.4, markeredgecolor="white", label=name)
        ax.set_xlim(.7, 32.4)
        ax.set_ylim(40, 100)
        ax.set_yticks([40, 55, 70, 85, 100])
        ax.set_xticks([1, 4, 8, 12, 16, 20, 24, 28, 32])
        ax.set_ylabel("Event mean (%)")
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DCE4E9", lw=.65)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#A3B4BD")
        ax.tick_params(length=2.3, color="#A3B4BD")
        ax.text(.99, .89, f"{k} electrons", ha="right", va="center",
                transform=ax.transAxes, weight="bold", color=NAVY)
    axes[0].legend(loc="lower center", bbox_to_anchor=(.5, 1.05), ncol=2,
                   handlelength=3.2, frameon=False, columnspacing=2.5)
    axes[1].set_xlabel("ECal layer")
    save(fig, dest / "figure_25_final_test")


def matrix_figure(dest):
    metrics = json.loads((TRACE / "final_metrics.json").read_text())
    matrix = np.asarray(metrics["test_support_confusion"])
    assert matrix.shape == (8, 8) and matrix.sum() == 30079515
    assert np.isclose(matrix.trace() / matrix.sum(), metrics["test_support_accuracy"])
    order = [0, 1, 2, 4, 3, 5, 6, 7]
    labels = ["Noise", "1", "2", "3", "1+2", "1+3", "2+3", "1+2+3"]
    a = matrix[np.ix_(order, order)]
    totals = a.sum(axis=1)
    pct = 100 * a / totals[:, None]
    fig, ax = plt.subplots(figsize=(7, 4.85))
    fig.subplots_adjust(left=.149, right=.797, bottom=.159, top=.89)
    cmap = LinearSegmentedColormap.from_list("blue", ["#F3F7F9", "#A4D7D6", "#177A87", NAVY])
    ax.imshow(pct, cmap=cmap, vmin=0, vmax=100, aspect="auto")
    ax.set_xticks(np.arange(8), labels=labels)
    ax.set_yticks(np.arange(8), labels=labels)
    ax.set_xlabel("Predicted contributors", labelpad=8)
    ax.set_ylabel("True contributors", labelpad=8)
    ax.tick_params(length=0, pad=5, labelsize=9)
    ax.spines[:].set_visible(False)
    ax.text(-.5, -.8, "Share of each true class (%)", color=NAVY, weight="bold", ha="left")
    ax.text(9.43, -.8, "True hits", color=NAVY, weight="bold", ha="right")
    for i in range(8):
        ax.text(9.43, i, f"{totals[i]:,}", ha="right", va="center", color=NAVY, fontsize=9)
        for j in range(8):
            v = pct[i, j]
            label = "–" if a[i, j] == 0 else ("<0.1" if v < .1 else f"{v:.1f}")
            ax.text(j, i, label, ha="center", va="center", fontsize=9,
                    weight="bold" if i == j else "normal", color="white" if v >= 52 else NAVY)
    for offset in (.5, 3.5):
        ax.axhline(offset, lw=1.3, color="white")
        ax.axvline(offset, lw=1.3, color="white")
    save(fig, dest / "figure_26_contributors")


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    destination.mkdir(exist_ok=False)
    plt.rcParams.update({"font.size": 10, "text.color": NAVY, "axes.labelcolor": NAVY,
                         "xtick.color": NAVY, "ytick.color": NAVY, "pdf.fonttype": 42})
    profile_figure(destination)
    matrix_figure(destination)
