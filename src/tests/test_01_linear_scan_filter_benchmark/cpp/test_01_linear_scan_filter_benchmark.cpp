// test_01_linear_scan_filter_benchmark.cpp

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

    std::cout << "Press Enter to exit...";
    std::cin.get(); 

    return 0;
}

// g++ -O3 -std=c++17 test_01_linear_scan_filter_benchmark.cpp -o bench_cpp.exe && bench_cpp.exe

// C++    | Time: 2.293 ms | Matches: 166648 | Sum: 14573301.0

// C++    | Time: 2.571 ms | Matches: 166648 | Sum: 14573301.0

// C++    | Time: 1.846 ms | Matches: 166648 | Sum: 14573301.0

// C++    | Time: 2.166 ms | Matches: 166648 | Sum: 14573301.0

// C++    | Time: 1.992 ms | Matches: 166648 | Sum: 14573301.0

// ==== ==== ==== ==== //

// g++ test_01_linear_scan_filter_benchmark.cpp -std=c++23 -Wall -Wextra -Wpedantic -o our_test.exe

// TEST 001: 
// C++    | Time: 9.303 ms | Matches: 166648 | Sum: 14573301.0

// TEST 002:
// C++    | Time: 9.797 ms | Matches: 166648 | Sum: 14573301.0

// TEST 003:
// C++    | Time: 9.360 ms | Matches: 166648 | Sum: 14573301.0

// TEST 004:
// C++    | Time: 9.826 ms | Matches: 166648 | Sum: 14573301.0

// TEST 005:
// C++    | Time: 9.758 ms | Matches: 166648 | Sum: 14573301.0

//----//

// Dedicated to God the Father
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
// https://github.com/ChristopherAndrewTopalian
// https://github.com/ChristopherTopalian
// https://sites.google.com/view/CollegeOfScripting

