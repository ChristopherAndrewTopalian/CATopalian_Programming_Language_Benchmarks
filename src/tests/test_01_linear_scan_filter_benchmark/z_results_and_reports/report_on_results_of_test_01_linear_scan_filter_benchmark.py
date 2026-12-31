# report_on_results_of_test_01_linear_scan_filter_benchmark.py

import statistics

data = {
    "C#":      [1.690, 1.512, 1.488, 1.448, 1.539],
    "C++":     [2.293, 2.571, 1.846, 2.166, 1.992],
    "C":       [1.469, 2.222, 2.287, 2.220, 2.393],
    "Node.js": [13.802, 13.677, 14.405, 13.097, 15.064],
    "Lua":     [50.000, 52.000, 49.000, 50.000, 53.000],
    "Python":  [71.772, 67.557, 77.059, 67.200, 68.534],
    "Ruby":    [101.898, 105.526, 103.341, 106.273, 100.501],
}

rows = []
for lang, vals in data.items():
    med = statistics.median(vals)
    mean = statistics.mean(vals)
    mn = min(vals)
    mx = max(vals)
    rows.append((lang, med, mean, mn, mx, sorted(vals)))

rows.sort(key=lambda x: x[1])
fastest_med = rows[0][1]

for lang, med, mean, mn, mx, svals in rows:
    ratio = med / fastest_med
    print(f"{lang:8s} | Median: {med:7.3f} ms | Mean: {mean:7.3f} ms | Min: {mn:7.3f} | Max: {mx:7.3f} | Ratio: {ratio:6.2f}x | Sorted: {svals}")

####

# Dedicated to God the Father
# All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
# https://github.com/ChristopherAndrewTopalian
# https://github.com/ChristopherTopalian
# https://sites.google.com/view/CollegeOfScripting

