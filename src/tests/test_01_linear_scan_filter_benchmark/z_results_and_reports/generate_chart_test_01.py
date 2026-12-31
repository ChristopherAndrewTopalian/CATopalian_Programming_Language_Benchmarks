"""
generate_chart_test_01.py
Generates a high-resolution dark-mode horizontal bar chart for Test 01
(1,000,000-Record Linear Scan & Conditional Filter across 7 languages).

Requires: pip install matplotlib numpy
"""

import matplotlib.pyplot as plt
import numpy as np

# 1. Verified Benchmark Data (5 Trials Each)
# Verification across all 35 runs: Matches = 166,648 | Sum = 14,573,301.0
data = [
    ("C# (.NET 10)",         [1.690, 1.512, 1.488, 1.448, 1.539], "#00E5A0"),
    ("C++ (-O3)",            [2.293, 2.571, 1.846, 2.166, 1.992], "#00C4FF"),
    ("C (-O3)",              [1.469, 2.222, 2.287, 2.220, 2.393], "#38BDF8"),
    ("JavaScript (Node.js)", [13.802, 13.677, 14.405, 13.097, 15.064], "#FACC15"),
    ("Lua",                  [50.000, 52.000, 49.000, 50.000, 53.000], "#FB923C"),
    ("Python",               [71.772, 67.557, 77.059, 67.200, 68.534], "#F97316"),
    ("Ruby",                 [101.898, 105.526, 103.341, 106.273, 100.501], "#F43F5E"),
]

languages = [row[0] for row in data]
medians   = [float(np.median(row[1])) for row in data]
mins      = [min(row[1]) for row in data]
maxs      = [max(row[1]) for row in data]
colors    = [row[2] for row in data]
ratios    = [m / medians[0] for m in medians]

# 2. Dark-Mode Styling (rgb(30, 30, 30) background)
bg_color    = "#1E1E1E"
panel_color = "#252526"
grid_color  = "#3A3A3A"
text_color  = "#FFFFFF"
muted_text  = "#BDBDBD"

fig, ax = plt.subplots(figsize=(13, 7.0), dpi=200)
fig.patch.set_facecolor(bg_color)
ax.set_facecolor(panel_color)

y_pos = np.arange(len(languages))
bars = ax.barh(y_pos, medians, height=0.62, color=colors, edgecolor="#111111", linewidth=0.8, zorder=3)

# Min-max trial range whiskers
err_low  = [m - mn for m, mn in zip(medians, mins)]
err_high = [mx - m for m, mx in zip(medians, maxs)]
ax.errorbar(
    medians, y_pos, xerr=[err_low, err_high],
    fmt="none", ecolor="#FFFFFF", elinewidth=1.4,
    capsize=4, capthick=1.4, alpha=0.85, zorder=4
)

ax.invert_yaxis()
ax.set_yticks(y_pos)
ax.set_yticklabels(languages, fontsize=12, fontweight="bold", color=text_color)
ax.set_xlabel("Median Execution Time in Milliseconds (Lower is Faster)",
              fontsize=11.5, fontweight="bold", color=text_color, labelpad=10)
ax.set_xlim(0, 148)

ax.grid(axis="x", color=grid_color, linestyle="--", linewidth=0.8, zorder=0)
ax.tick_params(axis="x", colors=muted_text, labelsize=10.5)
ax.tick_params(axis="y", length=0, pad=10)

for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
for spine in ["left", "bottom"]:
    ax.spines[spine].set_color("#555555")

for i, (bar, med, ratio, mx) in enumerate(zip(bars, medians, ratios, maxs)):
    label_x = max(med, mx) + 2.0
    tag = "1.00x (Fastest)" if i == 0 else f"{ratio:.2f}x slower"
    ax.text(
        label_x, bar.get_y() + bar.get_height() / 2,
        f"{med:.3f} ms  [{tag}]",
        va="center", ha="left", fontsize=10.5, fontweight="bold", color=text_color
    )

ax.axhline(2.5, color="#555555", linestyle=":", linewidth=1.1, zorder=2)
ax.axhline(3.5, color="#555555", linestyle=":", linewidth=1.1, zorder=2)

ax.text(145.5, 1.0, "TIER 1\nCompiled +\nFlat Structs", va="center", ha="right",
        fontsize=9.5, fontweight="bold", color="#00E5A0",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#1E1E1E", edgecolor="#00E5A0", linewidth=1.1))
ax.text(145.5, 3.0, "TIER 2\nDynamic JIT", va="center", ha="right",
        fontsize=9.5, fontweight="bold", color="#FACC15",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#1E1E1E", edgecolor="#FACC15", linewidth=1.1))
ax.text(145.5, 5.0, "TIER 3\nBytecode\nInterpreters", va="center", ha="right",
        fontsize=9.5, fontweight="bold", color="#FB923C",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#1E1E1E", edgecolor="#FB923C", linewidth=1.1))

fig.suptitle("Test 01: 1,000,000-Record Linear Scan & Conditional Filter",
             x=0.04, y=0.96, ha="left", fontsize=16, fontweight="bold", color=text_color)
fig.text(
    0.04, 0.905,
    "Median of 5 Trials (with Min-Max Range Whiskers)  |  Verified Matches: 166,648  |  Sum: 14,573,301.0",
    fontsize=10.5, color=muted_text
)

plt.tight_layout(rect=[0.01, 0.01, 0.99, 0.88])
plt.savefig("chart_test_01_linear_scan_filter.png", facecolor=bg_color, dpi=200)
print("Saved: chart_test_01_linear_scan_filter.png")

####

# Dedicated to God the Father
# All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
# https://github.com/ChristopherAndrewTopalian
# https://github.com/ChristopherTopalian
# https://sites.google.com/view/CollegeOfScripting

