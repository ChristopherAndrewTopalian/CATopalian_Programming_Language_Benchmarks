# test_01_linear_scan_filter_benchmark.py

import time

def main():
    COUNT = 1_000_000
    data = [
        {
            "id": i,
            "score": ((i * 37) % 1000) / 10.0,
            "active": (i % 3 != 0)
        }
        for i in range(COUNT)
    ]

    t1 = time.perf_counter()

    matches = 0
    score_sum = 0.0

    for rec in data:
        if rec["active"] and rec["score"] >= 75.0:
            matches += 1
            score_sum += rec["score"]

    t2 = time.perf_counter()
    elapsed_ms = (t2 - t1) * 1000.0

    print(f"Python | Time: {elapsed_ms:.3f} ms | Matches: {matches} | Sum: {score_sum:.1f}")

    input('Press Enter to Exit')

if __name__ == "__main__":
    main()

# pyinstaller --onefile test_01_linear_scan_filter_benchmark.py

# Python | Time: 71.772 ms | Matches: 166648 | Sum: 14573301.0

# Python | Time: 67.557 ms | Matches: 166648 | Sum: 14573301.0

# Python | Time: 77.059 ms | Matches: 166648 | Sum: 14573301.0

# Python | Time: 67.200 ms | Matches: 166648 | Sum: 14573301.0

# Python | Time: 68.534 ms | Matches: 166648 | Sum: 14573301.0

####

# Dedicated to God the Father
# All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
# https://github.com/ChristopherAndrewTopalian
# https://github.com/ChristopherTopalian
# https://sites.google.com/view/CollegeOfScripting

