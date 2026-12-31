// test_01_linear_scan_filter_benchmark.js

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

// Resumes the standard input stream so Node waits for user input
process.stdin.resume();

console.log('Script is running. Press Ctrl+C to exit.');

// node --build-sea sea-config.json

// JS     | Time: 13.802 ms | Matches: 166648 | Sum: 14573301.0

// JS     | Time: 13.677 ms | Matches: 166648 | Sum: 14573301.0

// JS     | Time: 14.405 ms | Matches: 166648 | Sum: 14573301.0

// JS     | Time: 13.097 ms | Matches: 166648 | Sum: 14573301.0

// JS     | Time: 15.064 ms | Matches: 166648 | Sum: 14573301.0

//----//

// Dedicated to God the Father
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
// https://github.com/ChristopherAndrewTopalian
// https://github.com/ChristopherTopalian
// https://sites.google.com/view/CollegeOfScripting

