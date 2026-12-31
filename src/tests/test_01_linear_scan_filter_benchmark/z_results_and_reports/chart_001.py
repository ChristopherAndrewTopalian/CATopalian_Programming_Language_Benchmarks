import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Exact verified results from 5 trials each (1,000,000 records, Matches: 166648, Sum: 14573301.0)
languages = [
    "C# (.NET 10)",
    "C++ (-O3)",
    "C (-O3)",
    "JavaScript (Node.js)",
    "Lua",
    "Python",
    "Ruby"
]
medians = [1.512, 2.166, 2.222, 13.802, 50.000, 68.534, 103.341]
mins    = [1.448, 1.846, 1.469, 13.097, 49.000, 67.200, 100.501]
maxs    = [1.690, 2.571, 2.393, 15.064, 53.000, 77.059, 106.273]
ratios  = [m / medians[0] for m in medians]

# Tier colors (high contrast on rgb(30,30,30))
tier_colors = [
    "#00E5A0",  # Tier 1: C#
    "#00C4FF",  # Tier 1: C++
    "#38BDF8",  # Tier 1: C
    "#FACC15",  # Tier 2: Node.js
    "#FB923C",  # Tier 3: Lua
    "#F97316",  # Tier 3: Python
    "#F43F5E",  # Tier 3: Ruby
]

bg_color = "#1E1E1E"
panel_color = "#252526"
grid_color = "#3A3A3A"
text_color = "#FFFFFF"
muted_text = "#BDBDBD"

fig, ax = plt.subplots(figsize=(12, 6.8), dpi=200)
fig.patch.set_facecolor(bg_color)
ax.set_facecolor(panel_color)

y_pos = np.arange(len(languages))
bars = ax.barh(y_pos, medians, height=0.62, color=tier_colors, edgecolor="#111111", linewidth=0.8, zorder=3)

# Plot min-max range whiskers subtly on top
err_low = [m - mn for m, mn in zip(medians, mins)]
err_high = [mx - m for m, mx in zip(medians, maxs)]
ax.errorbar(medians, y_pos, xerr=[err_low, err_high], fmt='none', ecolor='#FFFFFF',
            elinewidth=1.4, capsize=4, capthick=1.4, alpha=0.85, zorder=4)

ax.invert_yaxis()
ax.set_yticks(y_pos)
ax.set_yticklabels(languages, fontsize=12, fontweight='bold', color=text_color)
ax.set_xlabel("Median Execution Time in Milliseconds (Lower is Faster)", fontsize=11.5, fontweight='bold', color=text_color, labelpad=10)
ax.set_xlim(0, 128)

ax.grid(axis='x', color=grid_color, linestyle='--', linewidth=0.8, zorder=0)
ax.tick_params(axis='x', colors=muted_text, labelsize=10.5)
ax.tick_params(axis='y', length=0, pad=10)

for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)
for spine in ['left', 'bottom']:
    ax.spines[spine].set_color('#555555')

# Value + ratio annotations
for i, (bar, med, ratio, mx) in enumerate(zip(bars, medians, ratios, maxs)):
    label_x = max(med, mx) + 1.8
    tag = "1.00x (Fastest)" if i == 0 else f"{ratio:.2f}x slower"
    ax.text(label_x, bar.get_y() + bar.get_height() / 2,
            f"{med:.3f} ms   [{tag}]",
            va='center', ha='left', fontsize=10.5, fontweight='bold', color=text_color)

# Subtle tier dividers
ax.axhline(2.5, color="#555555", linestyle=":", linewidth=1.1, zorder=2)
ax.axhline(3.5, color="#555555", linestyle=":", linewidth=1.1, zorder=2)

# Right-side tier badges
ax.text(126, 1.0, "TIER 1\nCompiled +\nFlat Structs", va='center', ha='right',
        fontsize=9.5, fontweight='bold', color="#00E5A0",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#1E1E1E", edgecolor="#00E5A0", linewidth=1))
ax.text(126, 3.0, "TIER 2\nDynamic JIT", va='center', ha='right',
        fontsize=9.5, fontweight='bold', color="#FACC15",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#1E1E1E", edgecolor="#FACC15", linewidth=1))
ax.text(126, 5.0, "TIER 3\nBytecode\nInterpreters", va='center', ha='right',
        fontsize=9.5, fontweight='bold', color="#FB923C",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#1E1E1E", edgecolor="#FB923C", linewidth=1))

ax.set_title("Test 01: 1,000,000-Record Linear Scan & Conditional Filter",
             fontsize=15.5, fontweight='bold', color=text_color, pad=26, loc='left')
fig.text(0.125, 0.905,
         "Median of 5 Trials (with Min–Max Range Whiskers)  |  Verified Matches: 166,648  |  Sum: 14,573,301.0",
         fontsize=10, color=muted_text)

plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig("chart_test_01_linear_scan_filter.png", facecolor=bg_color, dpi=200)
plt.close()

####

# Dedicated to God the Father
# All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
# https://github.com/ChristopherAndrewTopalian
# https://github.com/ChristopherTopalian
# https://sites.google.com/view/CollegeOfScripting

