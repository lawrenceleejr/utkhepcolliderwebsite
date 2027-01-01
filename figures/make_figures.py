#!/usr/bin/env python3
"""Draw the site's figures, one panel per file, in Tufte's style.

    pip install matplotlib && python3 figures/make_figures.py

Each figure is written twice: a PDF for talks (static/figures/) and an SVG that
the {{< datafigure >}} shortcode inlines (assets/figures/). In the SVG, text
stays text and black becomes `currentColor`, so figures follow the page's font
and its light or dark appearance.
"""
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
plt.style.use(ROOT / "figures" / "tufte.mplstyle")
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "utk-collider",
    "axes.edgecolor": "black", "xtick.color": "black", "ytick.color": "black",
})
INK, ACCENT = "black", "#e87500"


def save(fig, name):
    for d in ("static/figures", "assets/figures"):
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    fig.savefig(ROOT / f"static/figures/{name}.pdf", metadata={"CreationDate": None})
    out = ROOT / f"assets/figures/{name}.svg"
    fig.savefig(out, format="svg", transparent=True, metadata={"Date": None})
    plt.close(fig)
    svg = out.read_text()
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    svg = re.sub(r'(<svg[^>]*?) width="[^"]*"', r"\1", svg, count=1)
    svg = re.sub(r'(<svg[^>]*?) height="[^"]*"', r"\1", svg, count=1)
    svg = re.sub(r"font: ([\d.]+)px [^;\"]*", r"font-size: \1px", svg)
    svg = re.sub(r"font-family: [^;\"]*;? ?", "", svg)
    svg = svg.replace("#000000", "currentColor")
    # Matplotlib leaves black text unstyled, which SVG paints black.
    svg = svg.replace("<svg ", '<svg fill="currentColor" aria-hidden="true" ', 1)
    out.write_text("\n".join(l.rstrip() for l in svg.splitlines()) + "\n")


def where_llps_decay():
    """Fraction of particles decaying in each part of CMS, versus lifetime."""
    beta_gamma = 1.0
    regions = [  # name, inner and outer radius in metres at eta = 0 (rounded)
        ("beam pipe", 0, 0.022), ("tracker", 0.022, 1.2),
        ("calorimeters\nand magnet", 1.2, 4.0), ("muon system", 4.0, 7.4),
        ("leaves\nthe detector", 7.4, np.inf),
    ]
    labels = {  # text position, alignment, and where a leader line points, if any
        "beam pipe": (1.1e-3, 0.86, "left", None),
        "tracker": (0.3, 0.98, "center", None),
        "calorimeters\nand magnet": (4.2, 0.85, "center", ((3.6, 0.76), (2.5, 0.435))),
        "muon system": (26, 0.27, "left", ((23, 0.265), (8, 0.22))),
        "leaves\nthe detector": (45, 0.66, "left", None),
    }
    ctau = np.logspace(-3, 3, 400)
    fig, ax = plt.subplots(figsize=(4.9, 3.1))
    for name, lo, hi in regions:
        frac = np.exp(-lo / (beta_gamma * ctau)) - np.exp(-hi / (beta_gamma * ctau))
        hot = name == "tracker"
        ax.plot(ctau, frac, color=ACCENT if hot else INK, lw=1.8 if hot else 0.9)
        x, y, ha, leader = labels[name]
        if leader:
            ax.plot(*zip(*leader), color=INK, lw=0.35)
        ax.text(x, y, name.replace("beam pipe", "beam\npipe"), ha=ha, va="center", linespacing=1.15, color=ACCENT if hot else INK)
    ax.set_xscale("log")
    ax.set_xlim(7e-4, 1e3)
    ax.set_ylim(-0.03, 1.1)
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 100, 1000],
                  ["1 mm", "1 cm", "10 cm", "1 m", "10 m", "100 m", "1 km"])
    ax.minorticks_off()
    ax.set_yticks([0, 0.5, 1], ["0", "50%", "100%"])
    ax.spines["left"].set_bounds(0, 1)
    ax.spines["bottom"].set_bounds(1e-3, 1e3)
    ax.set_xlabel("average decay distance", labelpad=6)
    ax.set_ylabel("particles decaying there")
    save(fig, "where-llps-decay")


def rings_to_scale():
    """Collider rings drawn to one scale, sharing a tangent point."""
    rings = [("FCC", "90.7 km", "protons, 85 TeV (proposed)", 90.7),
             ("LHC", "26.7 km", "protons, 13.6 TeV", 26.7),
             ("Muon collider", "10 km", "muons, 10 TeV (proposed)", 10.0)]
    fig, ax = plt.subplots(figsize=(4.9, 3.5))
    t = np.linspace(0, 2 * np.pi, 500)
    label_x, label_y = 32.5, [25.2, 8.1, 1.9]
    for (name, size, what, circ), y in zip(rings, label_y):
        r = circ / (2 * np.pi)
        hot = name.startswith("Muon")
        c = ACCENT if hot else INK
        ax.plot(14.45 + r * np.cos(t), r + r * np.sin(t), color=c, lw=2.0 if hot else 0.9)
        a = np.arcsin(np.clip((y - r) / r, -1, 1))
        ax.plot([14.45 + r * np.cos(a) + 0.5, label_x - 0.6], [y, y], color=c, lw=0.35)
        ax.text(label_x, y, f"{name}, {size}", va="center", color=c)
        ax.text(label_x, y - 1.75, what, va="center", color=c, fontsize=8.5)
    ax.set_aspect("equal")
    ax.set_xlim(-0.3, 52)
    ax.set_ylim(-0.8, 29.3)
    ax.axis("off")
    save(fig, "rings-to-scale")


if __name__ == "__main__":
    where_llps_decay()
    rings_to_scale()
