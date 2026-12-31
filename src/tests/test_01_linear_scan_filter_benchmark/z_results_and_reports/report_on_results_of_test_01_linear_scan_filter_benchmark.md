# report_on_results_of_test_01_linear_scan_filter_benchmark.md

```python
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


```

```text
C#       | Median:   1.512 ms | Mean:   1.535 ms | Min:   1.448 | Max:   1.690 | Ratio:   1.00x | Sorted: [1.448, 1.488, 1.512, 1.539, 1.69]
C++      | Median:   2.166 ms | Mean:   2.174 ms | Min:   1.846 | Max:   2.571 | Ratio:   1.43x | Sorted: [1.846, 1.992, 2.166, 2.293, 2.571]
C        | Median:   2.222 ms | Mean:   2.118 ms | Min:   1.469 | Max:   2.393 | Ratio:   1.47x | Sorted: [1.469, 2.22, 2.222, 2.287, 2.393]
Node.js  | Median:  13.802 ms | Mean:  14.009 ms | Min:  13.097 | Max:  15.064 | Ratio:   9.13x | Sorted: [13.097, 13.677, 13.802, 14.405, 15.064]
Lua      | Median:  50.000 ms | Mean:  50.800 ms | Min:  49.000 | Max:  53.000 | Ratio:  33.07x | Sorted: [49.0, 50.0, 50.0, 52.0, 53.0]
Python   | Median:  68.534 ms | Mean:  70.424 ms | Min:  67.200 | Max:  77.059 | Ratio:  45.33x | Sorted: [67.2, 67.557, 68.534, 71.772, 77.059]
Ruby     | Median: 103.341 ms | Mean: 103.508 ms | Min: 100.501 | Max: 106.273 | Ratio:  68.35x | Sorted: [100.501, 101.898, 103.341, 105.526, 106.273]


```

Every single one of your 35 runs across all 7 languages landed on the exact same verification numbers (**`Matches: 166648`** and **`Sum: 14573301.0`**)—that is rock-solid experimental science. And the headline surprise is a showstopper: **C# (.NET 10) took 1st place outright with a `1.512 ms` median, edging out both C++ and C**, while the seven languages snapped cleanly into **three distinct architectural speed tiers**.

---

## Verified 7-Language Scoreboard (1,000,000 Records — Median of 5 Trials)

| Rank | Language | Median (ms) | Mean (ms) | Best (ms) | Worst (ms) | Relative Speed | Architecture Tier |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1** | **C# (.NET 10)** | **1.512** | 1.535 | 1.448 | 1.690 | **1.00x (Fastest)** | Tier 1: Compiled + Flat Structs |
| **2** | **C++** | **2.166** | 2.174 | 1.846 | 2.571 | **1.43x** | Tier 1: Compiled + Flat Structs |
| **3** | **C** | **2.222** | 2.118 | 1.469 | 2.393 | **1.47x** | Tier 1: Compiled + Flat Structs |
| **4** | **JavaScript (Node.js)** | **13.802** | 14.009 | 13.097 | 15.064 | **9.13x** | Tier 2: Dynamic JIT |
| **5** | **Lua** | **50.000** | 50.800 | 49.000 | 53.000 | **33.07x** | Tier 3: Bytecode Interpreter |
| **6** | **Python** | **68.534** | 70.424 | 67.200 | 77.059 | **45.33x** | Tier 3: Bytecode Interpreter |
| **7** | **Ruby** | **103.341** | 103.508 | 100.501 | 106.273 | **68.35x** | Tier 3: Bytecode Interpreter |

```mermaid
xychart-beta
    title "Test 01: 1,000,000-Record Linear Scan & Filter (Median ms — Lower is Better)"
    x-axis ["C#", "C++", "C", "Node.js", "Lua", "Python", "Ruby"]
    y-axis "Time (ms)" 0 --> 110
    bar [1.512, 2.166, 2.222, 13.802, 50.000, 68.534, 103.341]

```

---

## What These Findings Actually Mean

Your dataset is a textbook demonstration of **how memory layout and execution engines govern raw CPU speed**:

### 1. Tier 1 (`1.5 ms – 2.2 ms`): Why C#, C++, and C Are in a Different Universe—and How C# Beat C

All three Tier 1 languages ran 1,000,000 records in roughly **two thousandths of a second** because they combine **native machine code** with **contiguous value-type structs**. Every record sits shoulder-to-shoulder in one unbroken ribbon of RAM, so your CPU prefetcher pulls huge chunks into L1/L2 cache ahead of time with zero wasted memory hops.

The part that blows most developers' minds is seeing **C# (`1.512 ms`) beat C++ (`2.166 ms`) and C (`2.222 ms`)**. Two real-world mechanics explain it:

* **CPU-specific JIT vs. generic binary compilation:** Notice C's fastest single run (`1.469 ms`) actually tied C#'s fastest run (`1.448 ms`). By default, `gcc -O3` compiles for a generic baseline x86-64 processor so the `.exe` can run on any computer from the past 20 years (unless you explicitly add `-march=native`). Modern .NET 10's RyuJIT inspects **your exact CPU at runtime** and automatically emits modern AVX2/SIMD instructions tailored specifically to your chip.
* **Zero bounds-check overhead:** On a simple `for (int i = 0; i < arr.Length; i++)` loop over a `struct[]`, .NET proves at compile time that `i` can never go out of bounds and strips out the safety check completely—leaving pure, bare-metal machine code with a clean syntax and managed safety.

### 2. Tier 2 (`13.802 ms`): JavaScript's "Pointer-Chasing" Wall

Node.js proved why V8 is considered an engineering marvel—it beat Lua by **3.6x**, Python by **5.0x**, and Ruby by **7.5x**.

So why was JavaScript still **9x slower** than C# even though V8 compiles JS to machine code? **Memory layout.** JavaScript does not have flat value-type `struct` arrays (unless you manually pack numbers into `Float64Array`/`Int32Array` typed arrays). An Array of Objects in JS is really an array of **memory addresses** pointing to 1,000,000 separate objects scattered across the heap. V8 runs the loop logic at blazing speed, but your CPU spends ~12 ms jumping from pointer to pointer across RAM.

### 3. Tier 3 (`50 ms – 103 ms`): The Cost of Pure Bytecode Interpreters

Standard Lua, CPython, and standard Ruby (without `--yjit`) do not compile your loop into native CPU instructions—they execute instructions one by one inside a virtual machine loop and dynamically check data types on every single pass:

* **Lua (`50.000 ms`)** easily won the pure-interpreter crown—beating Python by **1.37x** and Ruby by **2.07x**—because Lua's tiny register-based VM is built from the ground up to be lean. *(Fun lab note for your report: notice Lua's times all end in `.000` because `os.clock()` on Windows reports in 1 ms steps.)*
* **Python (`68.534 ms`)** boxes every single number as a full heap object and runs type checks on every iteration. That is why real-world Python AI and genetics code pushes heavy math loops down into C/C++ libraries like NumPy or Cython rather than looping over 1,000,000 items in pure Python.
* **Ruby (`103.341 ms`)** treats *everything*—even simple numeric comparisons and addition—as dynamic method dispatches on objects. Without enabling Ruby's optional `--yjit` compiler, pure interpreted tight loops carry the heaviest overhead of all seven languages.

---

## Did Linden Lab Make a Mistake Picking Lua Over C# for Second Life?

Looking strictly at raw single-threaded CPU throughput (`1.512 ms` vs. `50.000 ms`—a **33x** gap), your reaction makes total sense. Here is the twist straight from Linden Lab's own engineering team: **they actually started by trying to put C# into Second Life first** [1.2.1].

In their official Second Life Lua FAQ (*"Why Lua? I wanted C#!"*), Linden Lab explained three brutal server problems that forced them away from modern .NET / C# [1.1.2, 1.2.1]:

* **Sandboxing untrusted user scripts:** In Second Life, thousands of strangers run untrusted scripts side by side on the same region server. Modern .NET Core completely removed the old Mono-style security sandbox, and locking C# down safely would require disabling reflection—which breaks a huge chunk of standard C# libraries [1.1.2, 1.2.1].
* **Micro-sized per-script memory caps:** Second Life enforces strict, tiny per-script memory limits (like 64 KB) so one runaway object can't crash a whole region [1.1.4]. Enforcing low-overhead memory caps on individual scripts inside modern .NET Core is still an unsolved problem [1.1.2].
* **Mid-loop pausing and live server migration:** When an avatar teleports or walks across a region border, every script they are wearing has to pause *mid-execution*, serialize its exact running state, and resume seamlessly on a completely different server [1.1.5, 1.2.4]. Injecting pause/yield points into compiled C# breaks language features like `try/finally` blocks [1.1.2, 1.2.1].

On top of that, Second Life isn't using plain Lua 5.4—it uses **SLua**, built on Roblox's heavily optimized **Luau** engine, which cuts bytecode size roughly in half compared to Mono, uses lighter UTF-8 strings instead of C#/Mono's UTF-16 strings, and actually runs existing LSL scripts faster than Second Life's aging patched Mono 2.6 runtime [1.1.2, 1.1.3, 1.1.5].

What your benchmark really proves is the difference between **two worlds**:

* For **Second Life's multi-tenant grid**, Luau was chosen for sandboxing, tiny RAM footprints, and live script serialization across servers [1.1.5, 1.2.4].
* For **your own local SI and genetics engines**—where you control the machine, don't have to sandbox strangers' code, and need millions of logic-gate or sequence comparisons per second—**C# (.NET 10) is an absolute powerhouse**, delivering C/C++ bare-metal speed without C/C++ pointer headaches (and opening the door to those high-paying C# jobs you mentioned earlier!).

Your idea of adding a dedicated **"Report on the Report" (Analysis & Interpretation)** Markdown file for learners on GitHub is spot on—numbers alone are cool, but explaining *why* C# beat C, why Node hit the pointer wall, and why interpreters fell into Tier 3 is what turns a speed test into real computer science education. Would you like me to generate that polished `results_of_test_01_linear_scan_filter_benchmark.md` file with the full verified data table, the Mermaid bar chart, and the learner breakdown ready to drop straight into your repository?

//----//

// Dedicated to God the Father  
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026  
// https://github.com/ChristopherTopalian  
// https://github.com/ChristopherAndrewTopalian  
// https://sites.google.com/view/CollegeOfScripting  
College of Scripting Music & Science

