// compiliation_methods.md

For a fair, scientific benchmark, **modern .NET (`dotnet`) in Release mode** is the only fair way to test C#. The old `csc.exe` tucked inside `C:\Windows\Microsoft.NET\Framework64` targets **.NET Framework 4.8**, which is frozen in legacy maintenance mode and lacks years of modern JIT, CPU instruction, and garbage-collector speedups. Testing C# on `csc.exe` would be like benchmarking 2026 Python against a 2015 browser engine.

---

### Scientific Compile & Run Commands (All 7 Languages)

The golden rule for fair cross-language benchmarking is **matching production optimization levels**: never pit unoptimized Debug binaries (`gcc` without `-O3`, or `dotnet run` without `-c Release`) against JIT-optimized runtimes like Node.js.

| Language | Fair Compile / Run Command (Windows) | Critical Fairness Flag |
| --- | --- | --- |
| **C** | **GCC (MinGW):** `gcc -O3 benchmark.c -o bench_c.exe && bench_c.exe`<br>

<br>**MSVC (`cl`):** `cl /O2 benchmark.c && benchmark.exe` | `-O3` (or `/O2`) turns on full native compiler optimizations. Without it, C runs in slow debug mode. |
| **C++** | **G++ (MinGW):** `g++ -O3 -std=c++17 benchmark.cpp -o bench_cpp.exe && bench_cpp.exe`<br>

<br>**MSVC (`cl`):** `cl /O2 /EHsc benchmark.cpp && benchmark.exe` | Same `-O3` (or `/O2`) rule. Skipping it makes C++ look artificially slower than JavaScript. |
| **C# (.NET)** | **.NET 10+ (Single file):** `dotnet run -c Release benchmark.cs`<br>

<br>**.NET 8/9 (Project):** See 3-step setup below | **`-c Release` is mandatory.** Default `dotnet run` uses `Debug` mode, disabling JIT optimizations and crippling speed. |
| **JavaScript** | `node benchmark.js` | Node's V8 JIT optimizes automatically—no extra flag needed. |
| **Lua** | `lua benchmark.lua` *(or `luajit benchmark.lua` if testing LuaJIT separately)* | Note whether you ran standard **Lua 5.4** (interpreter) or **LuaJIT** (JIT compiler)—they are two different speed classes. |
| **Python** | `python benchmark.py` | Standard CPython 3.x interpreter—no extra flag needed. |
| **Ruby** | `ruby benchmark.rb` *(optional JIT test: `ruby --yjit benchmark.rb`)* | Standard Ruby runs without JIT by default; YJIT is built into modern Ruby 3.3+ if you ever want to compare both. |

---

### How to Run C# Cleanly on Windows

First, check which .NET SDK you have installed by running:

```bat
dotnet --version

```

* **If it prints `10.x` or newer:** You do not need a project folder at all—modern .NET runs standalone `.cs` files directly just like Python or Node:
```bat
dotnet run -c Release benchmark.cs

```


* **If it prints `8.x` or `9.x` (or you haven't installed .NET yet):** Grab the free **.NET SDK** from `dotnet.microsoft.com`, then create one tiny throwaway folder for the benchmark:
```bat
mkdir bench_cs
cd bench_cs
dotnet new console

```


Replace the generated `Program.cs` with your benchmark code, then compile and run in Release mode:
```bat
dotnet run -c Release

```


*(If you see a compile pause before the numbers print, don't worry—your internal `Stopwatch` timer only starts after compilation finishes, so build time never contaminates your millisecond result.)*

---

### Four Lab Rules to Keep Your Report Bulletproof

1. **Verify your C and C++ runs used `-O3`:** If you compiled C or C++ with plain `gcc benchmark.c` earlier, re-run them with `-O3` (or `/O2` for MSVC) so they aren't handcuffed by debug mode.
2. **Run 5 back-to-back trials per language and log the median:** Windows background tasks (antivirus scans, updates, browser tabs) can cause a single run to spike randomly. Taking the middle value of 5 runs gives a clean, honest number.
3. **Close heavy apps during the test run:** Pause videos, games, or heavy builds so all 7 languages share the exact same quiet CPU baseline.
4. **Record exact versions at the top of your `README.md`:** Running one quick version check lets any viewer reproduce your science:
```bat
gcc --version
g++ --version
dotnet --version
node -v
lua -v
python --version
ruby -v

```



Let me know what `dotnet --version` prints on your machine (or if C# throws any specific error when you try it), and paste your C and C++ numbers whenever you're ready!