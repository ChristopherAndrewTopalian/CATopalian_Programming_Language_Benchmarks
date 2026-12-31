-- t001_linear_scan_filter.lua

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

print("Script finished!")
print("Press Enter to exit...")
io.read()

-- ".\rtc-2.1.0-x64\bin\rtc.exe" -s t001_linear_scan_filter.lua

-- Lua    | Time: 50.000 ms | Matches: 166648 | Sum: 14573301.0

-- Lua    | Time: 52.000 ms | Matches: 166648 | Sum: 14573301.0

-- Lua    | Time: 49.000 ms | Matches: 166648 | Sum: 14573301.0

-- Lua    | Time: 50.000 ms | Matches: 166648 | Sum: 14573301.0

-- Lua    | Time: 53.000 ms | Matches: 166648 | Sum: 14573301.0

----

-- Dedicated to God the Father
-- All Rights Reserved Christopher Andrew Topalian Copyright 2000-2026
-- https://github.com/ChristopherAndrewTopalian
-- https://github.com/ChristopherTopalian
-- https://sites.google.com/view/CollegeOfScripting

