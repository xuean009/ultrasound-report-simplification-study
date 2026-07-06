#!/usr/bin/env python
"""Generate the CONSORT participant flow diagram."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


COUNTS = {
    "assessed": 658,
    "excluded": 17,
    "randomized": 641,
    "ai_allocated": 356,
    "standard_allocated": 285,
    "ai_received": 356,
    "standard_received": 285,
    "ai_unavailable": 21,
    "standard_unavailable": 0,
    "ai_analysed": 335,
    "standard_analysed": 285,
    "total_analysed": 620,
}


def box(ax, x, y, w, h, title, body, edge="#5E788F", fill="#F4F7FA"):
    patch = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.015,rounding_size=0.018", linewidth=1.4, edgecolor=edge, facecolor=fill)
    ax.add_patch(patch)
    ax.text(x, y + h * 0.13, title, ha="center", va="center", fontsize=8, weight="bold")
    ax.text(x, y - h * 0.24, body, ha="center", va="center", fontsize=7.4, weight="bold", color=edge)


def arrow(ax, start, end):
    ax.annotate("", xy=end, xytext=start, arrowprops=dict(arrowstyle="-|>", lw=1.2, color="#7F95A8", shrinkA=0, shrinkB=0))


def generate(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7.2, 9.0), dpi=160)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0.02, 0.98, "CONSORT participant flow diagram", ha="left", va="top", fontsize=12, weight="bold")
    ax.text(0.02, 0.955, "Eligibility, allocation, follow-up and primary-outcome analysis", ha="left", va="top", fontsize=8, color="#566573")

    x_mid, x_ai, x_std = 0.5, 0.30, 0.70
    w, h = 0.34, 0.064
    box(ax, x_mid, 0.86, w, h, "Participants assessed\nfor eligibility", f"n = {COUNTS['assessed']}")
    box(ax, 0.82, 0.775, 0.25, 0.078, "Excluded before\nrandomization", f"n = {COUNTS['excluded']}\nMissing or incomplete\nallocation record", edge="#C9473C", fill="#FFF3F3")
    box(ax, x_mid, 0.70, w, h, "Randomized", f"n = {COUNTS['randomized']}")
    arrow(ax, (x_mid, 0.828), (x_mid, 0.732))
    arrow(ax, (x_mid, 0.775), (0.695, 0.775))

    ax.plot([x_ai, x_std], [0.635, 0.635], color="#7F95A8", lw=1.2)
    arrow(ax, (x_mid, 0.668), (x_mid, 0.635))
    arrow(ax, (x_ai, 0.635), (x_ai, 0.575))
    arrow(ax, (x_std, 0.635), (x_std, 0.575))
    ax.text(x_ai, 0.650, "AI-SIMPLIFIED", ha="center", fontsize=7.5, weight="bold", color="#008B84")
    ax.text(x_std, 0.650, "STANDARD", ha="center", fontsize=7.5, weight="bold", color="#2E658E")

    box(ax, x_ai, 0.535, 0.34, h, "Allocated to AI-simplified\nreport arm", f"n = {COUNTS['ai_allocated']}", edge="#008B84", fill="#EDF8F7")
    box(ax, x_std, 0.535, 0.34, h, "Allocated to\nstandard-report arm", f"n = {COUNTS['standard_allocated']}", edge="#2E658E", fill="#EEF3FA")
    box(ax, x_ai, 0.405, 0.34, h, "Received allocated\nreport", f"n = {COUNTS['ai_received']}", edge="#008B84", fill="#EDF8F7")
    box(ax, x_std, 0.405, 0.34, h, "Received allocated\nreport", f"n = {COUNTS['standard_received']}", edge="#2E658E", fill="#EEF3FA")
    box(ax, x_ai, 0.275, 0.34, h, "Primary outcome\nunavailable", f"n = {COUNTS['ai_unavailable']}\nDid not complete patient\nquestionnaire", edge="#C9473C", fill="#FFF3F3")
    box(ax, x_std, 0.275, 0.34, h, "Primary outcome\nunavailable", f"n = {COUNTS['standard_unavailable']}", edge="#2E658E", fill="#EEF3FA")
    box(ax, x_ai, 0.145, 0.34, h, "Analysed for\nprimary outcome", f"n = {COUNTS['ai_analysed']}", edge="#008B84", fill="#EDF8F7")
    box(ax, x_std, 0.145, 0.34, h, "Analysed for\nprimary outcome", f"n = {COUNTS['standard_analysed']}", edge="#2E658E", fill="#EEF3FA")
    box(ax, x_mid, 0.055, w, h, "Total analysed", f"n = {COUNTS['total_analysed']}")

    for x in [x_ai, x_std]:
        arrow(ax, (x, 0.503), (x, 0.437))
        arrow(ax, (x, 0.373), (x, 0.307))
        arrow(ax, (x, 0.243), (x, 0.177))
        ax.plot([x, x], [0.113, 0.088], color="#7F95A8", lw=1.2)
    ax.plot([x_ai, x_std], [0.088, 0.088], color="#7F95A8", lw=1.2)
    arrow(ax, (x_mid, 0.088), (x_mid, 0.087))

    fig.savefig(output_dir / "figure1_consort_flow.png", bbox_inches="tight", dpi=600)
    fig.savefig(output_dir / "figure1_consort_flow.svg", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    generate(args.output_dir)


if __name__ == "__main__":
    main()
