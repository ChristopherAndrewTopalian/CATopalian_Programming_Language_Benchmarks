// test_01_linear_scan_filter_benchmark.c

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

    getchar();

    return 0;
}

//-------------------------------------------//

// gcc -O3 test_01_linear_scan_filter_benchmark.c -o bench_c.exe && bench_c.exe

// C      | Time: 1.469 ms | Matches: 166648 | Sum: 14573301.0

// C      | Time: 2.222 ms | Matches: 166648 | Sum: 14573301.0

// C      | Time: 2.287 ms | Matches: 166648 | Sum: 14573301.0

// C      | Time: 2.220 ms | Matches: 166648 | Sum: 14573301.0

// C      | Time: 2.393 ms | Matches: 166648 | Sum: 14573301.0

//==== ==== ==== ====//

// gcc -std=c11 test_01_linear_scan_filter_benchmark.c -o our_test.exe -lm

// TEST 001: 
// C      | Time: 3.011 ms | Matches: 166648 | Sum: 14573301.0

// TEST 002:
// C      | Time: 2.860 ms | Matches: 166648 | Sum: 14573301.0

// TEST 003:
// C      | Time: 4.703 ms | Matches: 166648 | Sum: 14573301.0

// TEST 004:
// C      | Time: 2.832 ms | Matches: 166648 | Sum: 14573301.0

// TEST 005:
// C      | Time: 3.628 ms | Matches: 166648 | Sum: 14573301.0

//----//

// Dedicated to God the Father
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
// https://github.com/ChristopherAndrewTopalian
// https://github.com/ChristopherTopalian
// https://sites.google.com/view/CollegeOfScripting

