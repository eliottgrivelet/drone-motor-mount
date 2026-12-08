# /// script
# dependencies = ["matplotlib"]
# ///
"""Chart of the plate thickness sweep. Run from the repo root: uv run fea/sweep/chart.py"""
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, MUTED, RULE, PAPER, BLUE = "#1C2B39", "#52667A", "#D3DCE4", "#F5F8FA", "#3E6FB0"

rows = list(csv.DictReader(open("fea/sweep/results.csv")))
t = [float(r["t_mm"]) for r in rows]
mass = [float(r["mass_g"]) for r in rows]
sf = [float(r["safety_factor"]) for r in rows]
defl = [float(r["max_deflection_mm"]) for r in rows]

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 11,
    "axes.edgecolor": RULE, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
})
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), dpi=150, facecolor=PAPER)


def panel(ax, y, title, ylabel, fmt, offset):
    ax.set_facecolor(PAPER)
    ax.grid(axis="y", color=RULE, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.plot(mass, y, color=BLUE, linewidth=2, marker="o", markersize=8,
            markeredgecolor=PAPER, markeredgewidth=2, zorder=3)
    for x_, y_, t_ in zip(mass, y, t):
        label = f"{t_:g} mm" + ("  (v3)" if t_ == 3.0 else "")
        ax.annotate(label, (x_, y_), textcoords="offset points", xytext=offset, fontsize=9.5,
                    color=INK if t_ == 3.0 else MUTED, fontweight="bold" if t_ == 3.0 else "normal")
    ax.set_title(title, loc="left", color=INK, fontsize=13, fontweight="bold", pad=10)
    ax.set_xlabel("Mass of the mount (g)")
    ax.set_ylabel(ylabel)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter(fmt))
    ax.set_xlim(43, 66)


panel(axes[0], sf, "Safety factor", "Safety factor against yield", "%g", (9, -14))
axes[0].axhline(2, color=INK, linewidth=1.2, linestyle=(0, (4, 3)))
axes[0].text(65.6, 2.6, "Required: 2", ha="right", color=INK, fontsize=9.5)
axes[0].set_ylim(0, 27)

panel(axes[1], defl, "How far the motor end moves", "Largest deflection (mm)", "%.1f", (6, 7))
axes[1].set_ylim(0, 0.65)

fig.text(0.01, 0.015, "Plate thickness swept from 1.5 to 4 mm on version 3, everything else unchanged. "
         "Full-thrust load case (35.3 N). Stress peaks at the sharp plate-to-block corner, so the "
         "safety factors are on the safe side.", color=MUTED, fontsize=8.5)
fig.tight_layout(rect=(0, 0.05, 1, 1), w_pad=3)
fig.savefig("images/plate-sweep.png", facecolor=PAPER)
print("wrote images/plate-sweep.png")
