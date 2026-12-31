# Benchmark t001: Linear Scan & Conditional Filter (1,000,000 Records)

## Objective
Measure how fast each language can scan **1,000,000 structured records** in memory, evaluate two conditions per record, and accumulate a result. This mirrors real-world workloads in **Synthetic Intelligence (SI)** and **Genetics**, where engines must sweep through massive datasets looking for specific traits or sequences.

## Scientific Methodology (Anti-JIT-Cheat Design)
Modern compilers (C/C++ `-O3`) and JIT engines (JavaScript V8, C# .NET) are so smart that if you fill an array with identical numbers—or never use the loop's result—they will silently skip the work. To keep this test 100% honest:
1. **Deterministic Varied Data:** Every record gets a varied `score` (`0.0` to `99.9`) and `active` flag using identical math across all 7 languages.
2. **Timed Core Only:** Memory allocation and setup happen *before* the timer starts. We measure pure iteration and filtering speed.
3. **Verification Checksum:** Every script prints the exact number of `Matches` and the `Score Sum`. Every language **must** produce the exact same match count, proving they did identical work.

---

## 1. C (`bench.c`)
**Compile & Run:** `gcc -O3 bench.c -o bench_c && ./bench_c`

```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <time.h>

#define COUNT 1000000

typedef struct {
    int id;
    double score;
    bool active;
} Record;

int main(void) {
    Record *data = (Record *)malloc(COUNT * sizeof(Record));
    if (!data) return 1;

    for (int i = 0; i < COUNT; i++) {
        data[i].id = i;
        data[i].score = ((i * 37) % 1000) / 10.0;
        data[i].active = (i % 3 != 0);
    }

    struct timespec t1, t2;
    timespec_get(&t1, TIME_UTC);

    int matches = 0;
    double scoreSum = 0.0;

    for (int i = 0; i < COUNT; i++) {
        if (data[i].active && data[i].score >= 75.0) {
            matches++;
            scoreSum += data[i].score;
        }
    }

    timespec_get(&t2, TIME_UTC);
    double elapsedMs = (t2.tv_sec - t1.tv_sec) * 1000.0 + (t2.tv_nsec - t1.tv_nsec) / 1e6;

    printf("C      | Time: %.3f ms | Matches: %d | Sum: %.1f\n", elapsedMs, matches, scoreSum);

    free(data);
    return 0;
}
```

---

## 2. C++ (`bench.cpp`)
**Compile & Run:** `g++ -O3 bench.cpp -o bench_cpp && ./bench_cpp`

```cpp
#include <iostream>
#include <vector>
#include <chrono>
#include <iomanip>

struct Record {
    int id;
    double score;
    bool active;
};

int main() {
    constexpr int COUNT = 1000000;
    std::vector<Record> data;
    data.reserve(COUNT);

    for (int i = 0; i < COUNT; i++) {
        data.push_back({ i, ((i * 37) % 1000) / 10.0, (i % 3 != 0) });
    }

    auto t1 = std::chrono::high_resolution_clock::now();

    int matches = 0;
    double scoreSum = 0.0;

    for (int i = 0; i < COUNT; i++) {
        if (data[i].active && data[i].score >= 75.0) {
            matches++;
            scoreSum += data[i].score;
        }
    }

    auto t2 = std::chrono::high_resolution_clock::now();
    double elapsedMs = std::chrono::duration<double, std::milli>(t2 - t1).count();

    std::cout << std::fixed << std::setprecision(3)
              << "C++    | Time: " << elapsedMs << " ms"
              << " | Matches: " << matches
              << " | Sum: " << std::setprecision(1) << scoreSum << "\n";

    return 0;
}
```

---

## 3. C# (`Program.cs`)
**Run (Release Mode):** `dotnet run -c Release`

```csharp
using System;
using System.Diagnostics;

struct Record {
    public int Id;
    public double Score;
    public bool Active;
}

class Program {
    static void Main() {
        const int COUNT = 1_000_000;
        Record[] data = new Record[COUNT];

        for (int i = 0; i < COUNT; i++) {
            data[i] = new Record {
                Id = i,
                Score = ((i * 37) % 1000) / 10.0,
                Active = (i % 3 != 0)
            };
        }

        Stopwatch sw = Stopwatch.StartNew();

        int matches = 0;
        double scoreSum = 0.0;

        for (int i = 0; i < COUNT; i++) {
            if (data[i].Active && data[i].Score >= 75.0) {
                matches++;
                scoreSum += data[i].Score;
            }
        }

        sw.Stop();
        double elapsedMs = sw.Elapsed.TotalMilliseconds;

        Console.WriteLine($"C#     | Time: {elapsedMs:F3} ms | Matches: {matches} | Sum: {scoreSum:F1}");
    }
}
```

---

## 4. JavaScript (`bench.js`)
**Run:** `node bench.js`

```javascript
const COUNT = 1000000;
const data = new Array(COUNT);

for (let i = 0; i < COUNT; i++) {
    data[i] = {
        id: i,
        score: ((i * 37) % 1000) / 10.0,
        active: (i % 3 !== 0)
    };
}

const t1 = performance.now();

let matches = 0;
let scoreSum = 0.0;

for (let i = 0; i < COUNT; i++) {
    const rec = data[i];
    if (rec.active && rec.score >= 75.0) {
        matches++;
        scoreSum += rec.score;
    }
}

const t2 = performance.now();
const elapsedMs = t2 - t1;

console.log(`JS     | Time: ${elapsedMs.toFixed(3)} ms | Matches: ${matches} | Sum: ${scoreSum.toFixed(1)}`);
```

---

## 5. Lua (`bench.lua`)
**Run:** `lua bench.lua` (or `luajit bench.lua` if testing LuaJIT)

```lua
local COUNT = 1000000
local data = {}

for i = 0, COUNT - 1 do
    data[i + 1] = {
        id = i,
        score = ((i * 37) % 1000) / 10.0,
        active = (i % 3 ~= 0)
    }
end

local t1 = os.clock()

local matches = 0
local scoreSum = 0.0

for i = 1, COUNT do
    local rec = data[i]
    if rec.active and rec.score >= 75.0 then
        matches = matches + 1
        scoreSum = scoreSum + rec.score
    end
end

local t2 = os.clock()
local elapsedMs = (t2 - t1) * 1000.0

print(string.format("Lua    | Time: %.3f ms | Matches: %d | Sum: %.1f", elapsedMs, matches, scoreSum))
```

---

## 6. Python (`bench.py`)
**Run:** `python bench.py`

```python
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

if __name__ == "__main__":
    main()
```

---

## 7. Ruby (`bench.rb`)
**Run:** `ruby bench.rb`

```ruby
COUNT = 1_000_000
data = Array.new(COUNT) do |i|
  {
    id: i,
    score: ((i * 37) % 1000) / 10.0,
    active: (i % 3 != 0)
  }
end

t1 = Process.clock_gettime(Process::CLOCK_MONOTONIC)

matches = 0
score_sum = 0.0

data.each do |rec|
  if rec[:active] && rec[:score] >= 75.0
    matches += 1
    score_sum += rec[:score]
  end
end

t2 = Process.clock_gettime(Process::CLOCK_MONOTONIC)
elapsed_ms = (t2 - t1) * 1000.0

printf("Ruby   | Time: %.3f ms | Matches: %d | Sum: %.1f\n", elapsed_ms, matches, score_sum)
```

---

## Results Report (Fill In After Running)

| Rank | Language | Time (ms) | Matches (Verify: `166667`) | Relative Speed |
| :---: | :--- | :---: | :---: | :---: |
| 1 | **C** | `0.000` | `166667` | `1.0x` |
| 2 | **C++** | `0.000` | `166667` | `-` |
| 3 | **C#** | `0.000` | `166667` | `-` |
| 4 | **JavaScript (Node)** | `0.000` | `166667` | `-` |
| 5 | **Lua** | `0.000` | `166667` | `-` |
| 6 | **Python** | `0.000` | `166667` | `-` |
| 7 | **Ruby** | `0.000` | `166667` | `-` |

---

## Visual Graph (Native GitHub Mermaid Chart — Zero Libraries Needed!)
*(Replace the placeholder numbers in `bar [...]` with your real millisecond results, and GitHub will render the bar chart automatically!)*

```mermaid
xychart-beta
    title "1,000,000-Record Linear Scan & Filter (Lower is Faster)"
    x-axis ["C", "C++", "C#", "JS", "Lua", "Python", "Ruby"]
    y-axis "Time (ms)" 0 --> 150
    bar [1.5, 1.5, 2.5, 15.0, 45.0, 85.0, 95.0]
```

//----//

// Dedicated to God the Father  
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026  
// https://github.com/ChristopherTopalian  
// https://github.com/ChristopherAndrewTopalian  
// https://sites.google.com/view/CollegeOfScripting  
College of Scripting Music & Science

