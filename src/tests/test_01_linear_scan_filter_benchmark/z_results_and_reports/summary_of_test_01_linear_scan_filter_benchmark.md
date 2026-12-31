# Summary of Test 01: Linear Scan & Conditional Filter (1,000,000 Records)

## What This Test Accomplishes

**Test 01** measures how fast seven major programming languages—**C#, C++, C, JavaScript (Node.js), Lua, Python, and Ruby**—can sweep through **1,000,000 structured records** in memory, evaluate two conditions on every record, and accumulate a running total.

This linear scan-and-filter pattern is the core heartbeat of real-world computing, from **Super Intelligence (SI)** and **genetics sequence analysis** to **game engines** and **large-scale simulations**.

To guarantee a fair, scientific comparison:
* Every language processed the exact same deterministic dataset of **1,000,000 records**.
* Setup and memory allocation happened before the timer started, measuring pure loop and filtering speed.
* Each language was executed **5 times** (35 total runs), and the **median** time was recorded to filter out background OS noise.
* Every single one of the 35 runs produced the exact same mathematical checksum: **166,648 Matches** and a **Score Sum of 14,573,301.0**, proving all seven languages performed identical work.

---

## Visual Results

![Test 01 7-Language Linear Scan Benchmark Chart](chart_test_01_linear_scan_filter.png)

---

## 7-Language Scoreboard (Median of 5 Trials)

| Rank | Language | Median (ms) | Best (ms) | Worst (ms) | Relative Speed | Architectural Tier |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **C# (.NET 10)** | **1.512** | 1.448 | 1.690 | **1.00x (Fastest)** | Tier 1: Compiled + Flat Structs |
| **2** | **C++ (-O3)** | **2.166** | 1.846 | 2.571 | **1.43x slower** | Tier 1: Compiled + Flat Structs |
| **3** | **C (-O3)** | **2.222** | 1.469 | 2.393 | **1.47x slower** | Tier 1: Compiled + Flat Structs |
| **4** | **JavaScript (Node.js)** | **13.802** | 13.097 | 15.064 | **9.13x slower** | Tier 2: Dynamic JIT |
| **5** | **Lua** | **50.000** | 49.000 | 53.000 | **33.07x slower** | Tier 3: Bytecode Interpreter |
| **6** | **Python** | **68.534** | 67.200 | 77.059 | **45.33x slower** | Tier 3: Bytecode Interpreter |
| **7** | **Ruby** | **103.341** | 100.501 | 106.273 | **68.35x slower** | Tier 3: Bytecode Interpreter |

---

## Key Takeaways: The Three Speed Tiers

Rather than a smooth slope, the seven languages separated cleanly into **three distinct hardware tiers** based on how they store data in RAM and execute instructions:

### Tier 1 (1.5 ms – 2.2 ms): Compiled Native Code + Flat Structs
**C# (.NET 10), C++, and C** operated in a league of their own, scanning a million records in roughly two thousandths of a second. By storing records shoulder-to-shoulder as flat structs in contiguous RAM, the CPU prefetcher pulls data into cache with minimal memory stalls. Modern .NET 10's JIT compiler took first place overall by optimizing directly for the local CPU architecture while removing unnecessary array bounds checks.

### Tier 2 (13.8 ms): Dynamic JIT Compilation
**JavaScript (Node.js)** easily outran every pure interpreter—beating Lua by 3.6x, Python by 5.0x, and Ruby by 7.5x—thanks to V8's just-in-time native compiler. However, because standard JavaScript arrays of objects store pointers to scattered heap objects rather than flat structs, the CPU spends extra time chasing memory addresses across RAM.

### Tier 3 (50.0 ms – 103.3 ms): Bytecode Interpreters
**Lua, Python, and Ruby** (running in standard interpreted mode) execute instructions inside a virtual machine loop and check data types dynamically on every pass. **Lua** led the interpreter tier with its lean register-based VM, **Python** landed in the middle (relying on C/C++ extensions like NumPy in production for heavy math), and **Ruby** carried the highest per-iteration overhead due to dynamic object method dispatch.

---

## The Bottom Line

Every language in this test processed a million records in roughly **a tenth of a second or less**—faster than a human eye blink. The real lesson is choosing the right tool for the job:

* **Use Tier 1 (C#, C++, C)** when building high-throughput engines, real-time simulations, SI networks, or massive genetics scans where every millisecond counts.
* **Use Tier 2 (JavaScript)** for universal browser reach and fast interactive applications paired with smart data structures.
* **Use Tier 3 (Lua, Python, Ruby)** for embedded scripting, rapid prototyping, research pipelines, and clean developer ergonomics.

//----//

// Dedicated to God the Father  
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026  
// https://github.com/ChristopherTopalian  
// https://github.com/ChristopherAndrewTopalian  
// https://sites.google.com/view/CollegeOfScripting  
College of Scripting Music & Science

