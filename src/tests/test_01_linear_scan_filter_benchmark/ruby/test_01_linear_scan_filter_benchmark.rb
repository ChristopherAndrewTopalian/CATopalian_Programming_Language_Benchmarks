# test_01_linear_scan_filter_benchmark.rb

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

# Place at the very bottom, AFTER your benchmark line prints:
unless defined?(Ocran)
  puts "Press Enter to exit..."
  gets
end

# ocran test_01_linear_scan_filter_benchmark.rb

# Ruby   | Time: 101.898 ms | Matches: 166648 | Sum: 14573301.0

# Ruby   | Time: 105.526 ms | Matches: 166648 | Sum: 14573301.0

# Ruby   | Time: 103.341 ms | Matches: 166648 | Sum: 14573301.0

# Ruby   | Time: 106.273 ms | Matches: 166648 | Sum: 14573301.0

# Ruby   | Time: 100.501 ms | Matches: 166648 | Sum: 14573301.0

####

# Dedicated to God the Father
# All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
# https://github.com/ChristopherAndrewTopalian
# https://github.com/ChristopherTopalian
# https://sites.google.com/view/CollegeOfScripting

