#!/usr/bin/env python3
"""Draw chart.png: companies naming each AI vendor as a subprocessor. Needs matplotlib:
    uv run --with matplotlib python3 chart.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from analysis import AI_VENDORS, counts

c = counts()
top = sorted(((v, c[v]) for v in AI_VENDORS if v in c), key=lambda kv: -kv[1])[:12][::-1]
fig, ax = plt.subplots(figsize=(9, 5.4), dpi=160)
fig.patch.set_facecolor("#ffffff")
bars = ax.barh([k for k, _ in top], [v for _, v in top], height=0.56, color="#257de0")
for b, (_, v) in zip(bars, top):
    ax.text(b.get_width() + 18, b.get_y() + b.get_height() / 2, f"{v:,}", va="center", fontsize=9, color="#191919")
ax.set_title("SaaS companies that name each AI vendor as a subprocessor", loc="left", fontsize=12, color="#191919", pad=14)
ax.text(0, 1.015, "6,692 public trust centers read by SpecStream, November 11 to December 3, 2026",
        transform=ax.transAxes, fontsize=8.5, color="#666666")
ax.xaxis.grid(True, color="#e6e6e6", linewidth=0.8)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#cccccc")
ax.tick_params(colors="#666666", labelsize=9, length=0)
ax.set_xlim(0, max(v for _, v in top) * 1.12)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("chart.png"))
print("wrote chart.png")
