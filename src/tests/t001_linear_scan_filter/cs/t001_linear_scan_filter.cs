// t001_linear_scan_filter.cs

#:property PublishAot=false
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

        // Keeps the window open until a key is pressed
        Console.WriteLine("Press any key to exit...");
        Console.ReadKey();
    }
}

// single file exe

// dotnet publish t001_linear_scan_filter.cs -c Release -r win-x64 --self-contained true -p:PublishAot=false -p:PublishSingleFile=true -p:PublishTrimmed=true -o .

//----//

// or

// artifacts folder generated

// dotnet publish -c Release t001_linear_scan_filter.cs

//----//

// C#     | Time: 1.690 ms | Matches: 166648 | Sum: 14573301.0

// C#     | Time: 1.512 ms | Matches: 166648 | Sum: 14573301.0

// C#     | Time: 1.488 ms | Matches: 166648 | Sum: 14573301.0

// C#     | Time: 1.448 ms | Matches: 166648 | Sum: 14573301.0

// C#     | Time: 1.539 ms | Matches: 166648 | Sum: 14573301.0

//----//

// Dedicated to God the Father
// All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
// https://github.com/ChristopherAndrewTopalian
// https://github.com/ChristopherTopalian
// https://sites.google.com/view/CollegeOfScripting

