"""
60-Day C++ DSA Deep Mastery Curriculum — Part 1 (Days 1 to 30).
Tailored for JPMC, Morgan Stanley, Nomura, Goldman Sachs, DE Shaw & Top Tech OAs.
"""

from __future__ import annotations

DAYS_1_TO_30: list[dict] = [
    # ==================== PHASE 1: ARRAYS, HASHING & SLIDING WINDOW (DAYS 1-6) ====================
    {
        "day": 1,
        "phase": "Phase 1 · Arrays, Hashing & Sliding Window",
        "title": "Arrays, Hashing & Prefix-Sum Invariants",
        "overview": "Turn O(N^2) subarray searches into O(N) single-pass lookups by storing prefix invariants (running sum, modulo residue, or existence) in an unordered_map.",
        "cpp_template": """// Prefix Sum + HashMap: count subarrays with sum == k in O(N)
long long subarraySumK(const vector<int>& nums, int k) {
    unordered_map<long long, int> freq;
    freq.reserve(nums.size() * 2);
    freq[0] = 1; // empty prefix
    long long pref = 0, ans = 0;
    for (int x : nums) {
        pref += x;
        if (auto it = freq.find(pref - k); it != freq.end())
            ans += it->second;
        freq[pref]++;
    }
    return ans;
}""",
        "pitfalls": [
            "Always seed freq[0] = 1 (or idx[-1] for length problems) before starting the loop.",
            "In C++, negative modulo `(pref % k + k) % k` is mandatory because `-5 % 3 == -2`.",
            "Call `mp.reserve(2 * n)` on large OA inputs to prevent adversarial hash collisions (TLE).",
        ],
        "problems": [
            {"title": "Two Sum", "slug": "two-sum", "diff": "Easy", "mins": 10, "pattern": "Complement Hash", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(N) time · O(N) space", "hint": "Query `target - nums[i]` in an `unordered_map` before inserting `nums[i]` so an element never pairs with itself."},
            {"title": "Best Time to Buy and Sell Stock", "slug": "best-time-to-buy-and-sell-stock", "diff": "Easy", "mins": 10, "pattern": "Running Minimum", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Track the lowest price seen so far (`min_price`) and maximize `price - min_price` at each step."},
            {"title": "Product of Array Except Self", "slug": "product-of-array-except-self", "diff": "Medium", "mins": 20, "pattern": "Prefix & Suffix Sweep", "companies": ["Morgan Stanley", "JPMC", "Amazon"], "complexity": "O(N) time · O(1) aux space", "hint": "Store running prefix products into `ans[i]` left-to-right, then multiply by a running `suffix` scalar right-to-left."},
            {"title": "Subarray Sum Equals K", "slug": "subarray-sum-equals-k", "diff": "Medium", "mins": 20, "pattern": "Prefix Sum + HashMap", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N) time · O(N) space", "hint": "Sliding window fails with negative numbers; count prior prefixes equal to `curr_sum - k`."},
            {"title": "Continuous Subarray Sum", "slug": "continuous-subarray-sum", "diff": "Medium", "mins": 25, "pattern": "Prefix Modulo Residue", "companies": ["JPMC", "Meta", "DE Shaw"], "complexity": "O(N) time · O(min(N, K)) space", "hint": "Store only the *earliest* index of each `pref % k` residue (seed `{0: -1}`) and check `i - first_idx >= 2`."},
            {"title": "Longest Consecutive Sequence", "slug": "longest-consecutive-sequence", "diff": "Medium", "mins": 20, "pattern": "HashSet Sequence Start", "companies": ["Morgan Stanley", "Google", "JPMC"], "complexity": "O(N) time · O(N) space", "hint": "Only expand `x, x+1, x+2...` when `x - 1` is NOT in the `unordered_set` — guarantees each element is visited at most twice."},
        ],
    },
    {
        "day": 2,
        "phase": "Phase 1 · Arrays, Hashing & Sliding Window",
        "title": "Frequency Maps, Bucketing & In-Place Matrix Tricks",
        "overview": "Master O(N) bucket-sort alternatives to sorting, canonical frequency keys, and O(1)-space in-place array/matrix marking.",
        "cpp_template": """// Index-as-Hash (Cyclic Placement) for [1..N] missing element in O(N) time, O(1) space
int firstMissingPositive(vector<int>& a) {
    int n = (int)a.size();
    for (int i = 0; i < n; ++i)
        while (a[i] >= 1 && a[i] <= n && a[a[i] - 1] != a[i])
            swap(a[i], a[a[i] - 1]);
    for (int i = 0; i < n; ++i)
        if (a[i] != i + 1) return i + 1;
    return n + 1;
}""",
        "pitfalls": [
            "Check `a[a[i] - 1] != a[i]` in cyclic swap loops or duplicates like `[1, 1]` cause an infinite loop.",
            "When using row 0 and col 0 as markers in Set Matrix Zeroes, track `firstColZero` in a separate bool.",
        ],
        "problems": [
            {"title": "Group Anagrams", "slug": "group-anagrams", "diff": "Medium", "mins": 15, "pattern": "Canonical Key Hashing", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(N * L) time · O(N * L) space", "hint": "Build a 26-char count signature (or sorted copy for short strings) as the hash map key."},
            {"title": "Top K Frequent Elements", "slug": "top-k-frequent-elements", "diff": "Medium", "mins": 20, "pattern": "Frequency Bucket Sort", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Create `vector<vector<int>> buckets(n + 1)` indexed by frequency and sweep from `n` down to `1`."},
            {"title": "Valid Sudoku", "slug": "valid-sudoku", "diff": "Medium", "mins": 20, "pattern": "Bitmask Row/Col/Box State", "companies": ["Morgan Stanley", "Apple"], "complexity": "O(1) (81 cells) time · O(1) space", "hint": "Use three `int mask[9]` arrays and bit `1 << d`; box index is `(r / 3) * 3 + (c / 3)`."},
            {"title": "Set Matrix Zeroes", "slug": "set-matrix-zeroes", "diff": "Medium", "mins": 20, "pattern": "In-Place Matrix Header Flags", "companies": ["Morgan Stanley", "Microsoft"], "complexity": "O(R * C) time · O(1) space", "hint": "Store zero markers in `mat[r][0]` and `mat[0][c]`, then zero inner cells bottom-up so markers aren't overwritten early."},
            {"title": "Spiral Matrix", "slug": "spiral-matrix", "diff": "Medium", "mins": 20, "pattern": "4-Boundary Simulation", "companies": ["JPMC", "Nomura", "Microsoft"], "complexity": "O(R * C) time · O(1) aux space", "hint": "Maintain `top, bottom, left, right`; re-check `top <= bottom` and `left <= right` before the bottom and left sweeps."},
            {"title": "First Missing Positive", "slug": "first-missing-positive", "diff": "Hard", "mins": 30, "pattern": "Cyclic Index Placement", "companies": ["Morgan Stanley", "DE Shaw", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Place every value `v` in `[1..n]` into slot `v - 1` via swaps; the first index where `nums[i] != i + 1` gives `i + 1`."},
        ],
    },
    {
        "day": 3,
        "phase": "Phase 1 · Arrays, Hashing & Sliding Window",
        "title": "Two Pointers — Converging, Deduping & Partitioning",
        "overview": "Eliminate nested loops on sorted or monotonic structures by proving which pointer move can safely discard O(N) suboptimal pairs at once.",
        "cpp_template": """// 3Sum with clean duplicate skipping in O(N^2)
sort(a.begin(), a.end());
for (int i = 0; i < n; ++i) {
    if (i > 0 && a[i] == a[i - 1]) continue;
    if (a[i] > 0) break;
    int l = i + 1, r = n - 1;
    while (l < r) {
        long long s = 1LL * a[i] + a[l] + a[r];
        if (s < 0) ++l;
        else if (s > 0) --r;
        else {
            res.push_back({a[i], a[l++], a[r--]});
            while (l < r && a[l] == a[l - 1]) ++l;
            while (l < r && a[r] == a[r + 1]) --r;
        }
    }
}""",
        "pitfalls": [
            "Cast sums (`1LL * a[i] + a[l] + a[r]`) in 4Sum/3Sum variants so `INT_MAX` inputs never overflow.",
            "In Dutch National Flag (`Sort Colors`), do NOT increment `mid` when swapping `nums[mid]` with `nums[high]`.",
        ],
        "problems": [
            {"title": "Valid Palindrome", "slug": "valid-palindrome", "diff": "Easy", "mins": 10, "pattern": "Opposite-End Pointers", "companies": ["JPMC", "Meta"], "complexity": "O(N) time · O(1) space", "hint": "Use `isalnum((unsigned char)s[l])` and `tolower` while converging `l` and `r`."},
            {"title": "Two Sum II - Input Array Is Sorted", "slug": "two-sum-ii-input-array-is-sorted", "diff": "Medium", "mins": 12, "pattern": "Converging Pointers", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "If `a[l] + a[r] > target`, decrement `r`; if smaller, increment `l`."},
            {"title": "3Sum", "slug": "3sum", "diff": "Medium", "mins": 20, "pattern": "Sort + Converging Two Pointers", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N^2) time · O(1) aux space", "hint": "Sort first, fix `a[i]`, run two pointers on `[i+1..n-1]`, and skip duplicate values on `i`, `l`, and `r`."},
            {"title": "Container With Most Water", "slug": "container-with-most-water", "diff": "Medium", "mins": 15, "pattern": "Greedy Bottleneck Pointer", "companies": ["Goldman Sachs", "JPMC", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Always advance the shorter wall — moving the taller wall can only shrink width without raising height."},
            {"title": "Sort Colors", "slug": "sort-colors", "diff": "Medium", "mins": 15, "pattern": "3-Way Dutch National Flag", "companies": ["Morgan Stanley", "Microsoft"], "complexity": "O(N) time · O(1) space", "hint": "Maintain `[0..low-1]=0`, `[low..mid-1]=1`, `[high+1..n-1]=2`; inspect `a[mid]` until `mid > high`."},
            {"title": "Trapping Rain Water", "slug": "trapping-rain-water", "diff": "Hard", "mins": 25, "pattern": "Two-Pointer Prefix/Suffix Max", "companies": ["Goldman Sachs", "Morgan Stanley", "JPMC", "Nomura"], "complexity": "O(N) time · O(1) space", "hint": "Process whichever side has smaller `max_so_far`: if `leftMax <= rightMax`, water at `l` is determined strictly by `leftMax - h[l]`."},
        ],
    },
    {
        "day": 4,
        "phase": "Phase 1 · Arrays, Hashing & Sliding Window",
        "title": "Fixed & Variable Sliding Window",
        "overview": "Maintain a valid or invalid window `[L..R]` incrementally as `R` advances one step at a time and `L` shrinks monotonically.",
        "cpp_template": """// Canonical Variable Sliding Window Template
int l = 0, ans = 0;
for (int r = 0; r < (int)s.size(); ++r) {
    add(s[r]);                 // expand right
    while (windowInvalid()) {  // shrink left until valid
        remove(s[l]);
        ++l;
    }
    ans = max(ans, r - l + 1); // window [l..r] is guaranteed valid here
}""",
        "pitfalls": [
            "Sliding window requires monotonicity (e.g., non-negative array elements for sum >= target).",
            "For 'minimum valid window', update `ans` *inside* the `while (windowValid())` loop before shrinking `l`.",
        ],
        "problems": [
            {"title": "Longest Substring Without Repeating Characters", "slug": "longest-substring-without-repeating-characters", "diff": "Medium", "mins": 15, "pattern": "Last-Seen Index Window", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Amazon"], "complexity": "O(N) time · O(1) (256 ASCII) space", "hint": "Keep `int last[256]` initialized to `-1`, and jump `l = max(l, last[s[r]] + 1)`."},
            {"title": "Longest Repeating Character Replacement", "slug": "longest-repeating-character-replacement", "diff": "Medium", "mins": 20, "pattern": "Max-Frequency Window", "companies": ["JPMC", "Google"], "complexity": "O(N) time · O(1) space", "hint": "A window of length `len` is valid iff `len - maxFreq <= k`; `maxFreq` never needs to be decremented when sliding."},
            {"title": "Permutation in String", "slug": "permutation-in-string", "diff": "Medium", "mins": 20, "pattern": "Fixed-Size Frequency Diff", "companies": ["Morgan Stanley", "Microsoft"], "complexity": "O(N) time · O(1) space", "hint": "Slide a fixed window of size `|s1|` over `s2` tracking how many of the 26 characters have matching counts (`matches == 26`)."},
            {"title": "Minimum Size Subarray Sum", "slug": "minimum-size-subarray-sum", "diff": "Medium", "mins": 15, "pattern": "Shrink-While-Valid Window", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Since all elements are positive, shrink `l` inside `while (sum >= target)` and record `min(ans, r - l + 1)`."},
            {"title": "Max Consecutive Ones III", "slug": "max-consecutive-ones-iii", "diff": "Medium", "mins": 15, "pattern": "At-Most-K Zeros Window", "companies": ["JPMC", "Meta"], "complexity": "O(N) time · O(1) space", "hint": "Count zeros inside `[l..r]`; whenever `zeros > k`, advance `l`."},
            {"title": "Minimum Window Substring", "slug": "minimum-window-substring", "diff": "Hard", "mins": 30, "pattern": "Satisfied-Character Counter Window", "companies": ["Morgan Stanley", "JPMC", "Goldman Sachs", "Google"], "complexity": "O(|S| + |T|) time · O(1) space", "hint": "Track `formed == required` unique chars meeting target frequency; shrink `l` while `formed == required`."},
        ],
    },
    {
        "day": 5,
        "phase": "Phase 1 · Arrays, Hashing & Sliding Window",
        "title": "Exact-K Subarray Counting & Monotonic Deque Windows",
        "overview": "Use `exact(K) = atMost(K) - atMost(K - 1)` for exact-constraint subarray counts, and `std::deque` for O(1) amortized sliding-window extrema.",
        "cpp_template": """// Exact(K) via AtMost(K) - AtMost(K-1) + Monotonic Deque for Window Max
// Monotonic decreasing deque of indices:
deque<int> dq;
for (int i = 0; i < n; ++i) {
    if (!dq.empty() && dq.front() <= i - k) dq.pop_front();
    while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
    dq.push_back(i);
    if (i >= k - 1) ans.push_back(nums[dq.front()]);
}""",
        "pitfalls": [
            "Guard `atMost(k)` with `if (k < 0) return 0;` when computing `atMost(k) - atMost(k - 1)` for `k = 0`.",
            "Store *indices* (not values) in `deque<int>` so you can accurately evict out-of-window elements (`dq.front() <= i - k`).",
        ],
        "problems": [
            {"title": "Fruit Into Baskets", "slug": "fruit-into-baskets", "diff": "Medium", "mins": 15, "pattern": "At-Most-2 Distinct Window", "companies": ["Google", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Longest subarray with at most 2 distinct integers using a small hash map."},
            {"title": "Count Number of Nice Subarrays", "slug": "count-number-of-nice-subarrays", "diff": "Medium", "mins": 20, "pattern": "AtMost(K) - AtMost(K-1)", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N) time · O(1) space", "hint": "Write `atMostOdds(k)` in 10 lines; answer is `atMostOdds(k) - atMostOdds(k - 1)`."},
            {"title": "Subarrays with K Different Integers", "slug": "subarrays-with-k-different-integers", "diff": "Hard", "mins": 25, "pattern": "AtMost(K) - AtMost(K-1)", "companies": ["JPMC", "Amazon", "DE Shaw"], "complexity": "O(N) time · O(N) space", "hint": "Direct two-pointer fails for exact `K` because shrinking loses valid prefixes; subtract `atMost(K - 1)` from `atMost(K)`."},
            {"title": "Sliding Window Maximum", "slug": "sliding-window-maximum", "diff": "Hard", "mins": 25, "pattern": "Monotonic Decreasing Deque", "companies": ["Morgan Stanley", "JPMC", "Nomura", "Citadel"], "complexity": "O(N) time · O(K) space", "hint": "Pop smaller/equal elements from the back of a `deque<int>` before pushing `i`; front holds the window max."},
            {"title": "Shortest Subarray with Sum at Least K", "slug": "shortest-subarray-with-sum-at-least-k", "diff": "Hard", "mins": 30, "pattern": "Prefix Sum + Monotonic Increasing Deque", "companies": ["Goldman Sachs", "DE Shaw", "Nomura"], "complexity": "O(N) time · O(N) space", "hint": "Handles negative numbers! Maintain increasing prefix sums in a deque: pop front when `P[i] - P[dq.front()] >= K`, pop back when `P[i] <= P[dq.back()]`."},
        ],
    },
    {
        "day": 6,
        "phase": "Phase 1 · Arrays, Hashing & Sliding Window",
        "title": "Intervals, Sweep Line & Difference Arrays",
        "overview": "One of the highest-frequency JPMC & Morgan Stanley HackerRank OA topics: sort by start vs end endpoint, or convert range updates `[L, R] += val` into O(1) difference array deltas.",
        "cpp_template": """// Sweep Line / Difference Array: range update [l, r] += d
// 1) Fixed domain [0..M]: diff[l] += d; diff[r + 1] -= d; then prefix sum.
// 2) Coordinate-free Sweep Line:
map<int, int> delta;
for (auto& iv : intervals) { delta[iv[0]]++; delta[iv[1]]--; } // half-open [s, e)
int active = 0, maxOverlap = 0;
for (auto& [t, d] : delta) { active += d; maxOverlap = max(maxOverlap, active); }""",
        "pitfalls": [
            "Sort by **start** time when merging intervals, but sort by **end** time when maximizing non-overlapping selections (activity selection / burst balloons)!",
            "Pay close attention to inclusive `[s, e]` vs half-open `[s, e)` endpoints when breaking ties (`+1` before `-1` or vice versa).",
        ],
        "problems": [
            {"title": "Merge Intervals", "slug": "merge-intervals", "diff": "Medium", "mins": 15, "pattern": "Sort by Start + Extend End", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N log N) time · O(N) space", "hint": "Sort by `start`; if `iv[0] <= res.back()[1]`, extend `res.back()[1] = max(res.back()[1], iv[1])`."},
            {"title": "Insert Interval", "slug": "insert-interval", "diff": "Medium", "mins": 20, "pattern": "3-Phase Linear Interval Scan", "companies": ["JPMC", "Google"], "complexity": "O(N) time · O(N) space", "hint": "Push all intervals ending `< newStart`, merge all intervals starting `<= newEnd`, then push the rest."},
            {"title": "Non-overlapping Intervals", "slug": "non-overlapping-intervals", "diff": "Medium", "mins": 20, "pattern": "Greedy Sort by End Time", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N log N) time · O(1) aux space", "hint": "Sort by `end` ascending (or keep the overlapping interval with the smaller `end`) to leave maximum room for future intervals."},
            {"title": "Minimum Number of Arrows to Burst Balloons", "slug": "minimum-number-of-arrows-to-burst-balloons", "diff": "Medium", "mins": 20, "pattern": "Greedy Rightmost Endpoint", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N log N) time · O(1) aux space", "hint": "Sort by `x_end` ascending (use `a[1] < b[1]`, never `a[1] - b[1]` which overflows `INT_MIN`!), shoot at `curr_end`."},
            {"title": "Car Pooling", "slug": "car-pooling", "diff": "Medium", "mins": 15, "pattern": "1D Difference Array", "companies": ["JPMC", "Amazon"], "complexity": "O(N + M) time · O(M) space", "hint": "`diff[from] += passengers; diff[to] -= passengers;` then check no prefix sum exceeds `capacity`."},
            {"title": "Divide Intervals Into Minimum Number of Groups", "slug": "divide-intervals-into-minimum-number-of-groups", "diff": "Medium", "mins": 20, "pattern": "Sweep Line Peak Overlap (Meeting Rooms II)", "companies": ["Morgan Stanley", "JPMC", "DE Shaw"], "complexity": "O(N log N) time · O(N) space", "hint": "By Dilworth's theorem, minimum non-overlapping groups equals maximum concurrent overlap (`+1` at `left`, `-1` at `right + 1`)."},
        ],
    },

    # ==================== PHASE 2: BINARY SEARCH, STACKS & GREEDY (DAYS 7-11) ====================
    {
        "day": 7,
        "phase": "Phase 2 · Binary Search, Monotonic Stacks & Greedy",
        "title": "Classical Binary Search & Rotated/Bitonic Arrays",
        "overview": "Write bug-free boundary binary searches using half-open or monotonic predicate `[F, F, ..., T, T]` invariants — never guess `lo < hi` vs `lo <= hi`.",
        "cpp_template": """// Monotonic Predicate Binary Search: first x in [lo, hi] where ok(x) is true
long long lo = L, hi = R, ans = -1;
while (lo <= hi) {
    long long mid = lo + (hi - lo) / 2;
    if (ok(mid)) { ans = mid; hi = mid - 1; }
    else         { lo = mid + 1; }
}""",
        "pitfalls": [
            "Always write `lo + (hi - lo) / 2` instead of `(lo + hi) / 2` to prevent signed overflow.",
            "In rotated arrays with unique elements, at least ONE of `[lo..mid]` or `[mid..hi]` is guaranteed sorted — test which half is sorted first!",
        ],
        "problems": [
            {"title": "Binary Search", "slug": "binary-search", "diff": "Easy", "mins": 8, "pattern": "Exact Lookup / lower_bound", "companies": ["JPMC", "Nomura"], "complexity": "O(log N) time · O(1) space", "hint": "Also practice `auto it = lower_bound(a.begin(), a.end(), target)` and verifying `it != a.end() && *it == target`."},
            {"title": "Search a 2D Matrix", "slug": "search-a-2d-matrix", "diff": "Medium", "mins": 15, "pattern": "Flattened 1D Index Binary Search", "companies": ["Morgan Stanley", "JPMC"], "complexity": "O(log(R * C)) time · O(1) space", "hint": "Treat the matrix as `[0 .. R*C - 1]` and map `mid -> mat[mid / C][mid % C]`."},
            {"title": "Find First and Last Position of Element in Sorted Array", "slug": "find-first-and-last-position-of-element-in-sorted-array", "diff": "Medium", "mins": 15, "pattern": "lower_bound & upper_bound", "companies": ["Morgan Stanley", "Meta"], "complexity": "O(log N) time · O(1) space", "hint": "Run two predicate binary searches (first `>= target` and first `> target`, or `equal_range`)."},
            {"title": "Find Minimum in Rotated Sorted Array", "slug": "find-minimum-in-rotated-sorted-array", "diff": "Medium", "mins": 15, "pattern": "Compare Mid Against Right Endpoint", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(log N) time · O(1) space", "hint": "Compare `nums[mid]` with `nums[hi]` (NOT `nums[lo]`!): if `nums[mid] > nums[hi]`, minimum is in `[mid+1..hi]`, else `[lo..mid]`."},
            {"title": "Search in Rotated Sorted Array", "slug": "search-in-rotated-sorted-array", "diff": "Medium", "mins": 20, "pattern": "Sorted-Half Case Split", "companies": ["Morgan Stanley", "JPMC", "Nomura"], "complexity": "O(log N) time · O(1) space", "hint": "If `a[lo] <= a[mid]`, left half is sorted — check `a[lo] <= target && target < a[mid]`; otherwise right half is sorted."},
            {"title": "Find Peak Element", "slug": "find-peak-element", "diff": "Medium", "mins": 15, "pattern": "Local Slope Binary Search", "companies": ["Google", "JPMC"], "complexity": "O(log N) time · O(1) space", "hint": "Compare `nums[mid]` with `nums[mid + 1]`: always climb uphill toward the rising slope."},
        ],
    },
    {
        "day": 8,
        "phase": "Phase 2 · Binary Search, Monotonic Stacks & Greedy",
        "title": "Binary Search on Answer (Parametric Search)",
        "overview": "Whenever an OA asks to 'minimize the maximum' or 'maximize the minimum' and `feasible(X)` is O(N) monotonic, binary search the answer space `[lo, hi]`!",
        "cpp_template": """// Minimize Maximum X such that canFinish(X) is true
long long lo = *max_element(w.begin(), w.end());
long long hi = accumulate(w.begin(), w.end(), 0LL);
while (lo < hi) {
    long long mid = lo + (hi - lo) / 2;
    if (canFinish(mid)) hi = mid;
    else lo = mid + 1;
}
return lo;""",
        "pitfalls": [
            "Never pass `0` instead of `0LL` to `std::accumulate` — `accumulate(..., 0)` accumulates in `int` and silently overflows!",
            "Use integer ceiling division `(x + speed - 1) / speed` instead of `ceil((double)x / speed)` to avoid float precision bugs.",
        ],
        "problems": [
            {"title": "Koko Eating Bananas", "slug": "koko-eating-bananas", "diff": "Medium", "mins": 15, "pattern": "Minimize Rate Binary Search", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(N log(maxPile)) time · O(1) space", "hint": "Binary search speed `k` in `[1, max(piles)]`; total hours is `sum((p + k - 1) / k)`."},
            {"title": "Capacity To Ship Packages Within D Days", "slug": "capacity-to-ship-packages-within-d-days", "diff": "Medium", "mins": 18, "pattern": "Minimize Capacity Binary Search", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N log(sumW)) time · O(1) space", "hint": "Lower bound MUST be `max(weights)` (not `1`), upper bound `sum(weights)`; greedily pack each day."},
            {"title": "Minimum Number of Days to Make m Bouquets", "slug": "minimum-number-of-days-to-make-m-bouquets", "diff": "Medium", "mins": 20, "pattern": "Feasibility Threshold Search", "companies": ["JPMC", "Google"], "complexity": "O(N log(maxDay)) time · O(1) space", "hint": "First check `1LL * m * k > n` -> `-1`; then binary search `day` and count runs of `k` adjacent bloomed flowers."},
            {"title": "Magnetic Force Between Two Balls", "slug": "magnetic-force-between-two-balls", "diff": "Medium", "mins": 20, "pattern": "Maximize Minimum Distance (Aggressive Cows)", "companies": ["Morgan Stanley", "DE Shaw", "Amazon"], "complexity": "O(N log N + N log D) time · O(1) space", "hint": "Sort positions; for candidate gap `d`, greedily place balls whenever `pos[i] - last >= d`. Note: when maximizing `ok(mid)`, set `lo = mid + 1`!"},
            {"title": "Split Array Largest Sum", "slug": "split-array-largest-sum", "diff": "Hard", "mins": 25, "pattern": "Min-Max Partition Search", "companies": ["Google", "JPMC", "DE Shaw"], "complexity": "O(N log(sumA)) time · O(1) space", "hint": "Isomorphic to Capacity To Ship Packages! Check if `nums` fits into `<= k` contiguous subarrays each of sum `<= mid`."},
            {"title": "Median of Two Sorted Arrays", "slug": "median-of-two-sorted-arrays", "diff": "Hard", "mins": 35, "pattern": "Binary Search on Partition Cut", "companies": ["Goldman Sachs", "Morgan Stanley", "Google"], "complexity": "O(log(min(M, N))) time · O(1) space", "hint": "Binary search cut `i` on the shorter array `A` (`j = (m + n + 1)/2 - i`) until `A_left <= B_right && B_left <= A_right`."},
        ],
    },
    {
        "day": 9,
        "phase": "Phase 2 · Binary Search, Monotonic Stacks & Greedy",
        "title": "Stacks, Nested State & Expression Parsers",
        "overview": "Use explicit stacks to flatten recursive nesting (`(...)`, `k[...]`) and operator precedence without recursion depth limits.",
        "cpp_template": """// Nested Parentheses / Multiplier Stack Frame Pattern
stack<pair<string, int>> st;
string curr;
int num = 0;
for (char c : s) {
    if (isdigit(c)) num = num * 10 + (c - '0');
    else if (c == '[') { st.push({curr, num}); curr.clear(); num = 0; }
    else if (c == ']') {
        auto [prev, k] = st.top(); st.pop();
        string tmp = prev;
        while (k--) tmp += curr;
        curr = move(tmp);
    } else curr += c;
}""",
        "pitfalls": [
            "Always check `!st.empty()` before calling `st.top()` or `st.pop()` — popping an empty C++ `std::stack` is Undefined Behavior (segfault).",
            "Multi-digit numbers (`num = num * 10LL + (c - '0')`) and unary minus (`- (3 + 2)`) are the #1 edge cases in Calculator problems.",
        ],
        "problems": [
            {"title": "Valid Parentheses", "slug": "valid-parentheses", "diff": "Easy", "mins": 10, "pattern": "Matching Bracket Stack", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(N) time · O(N) space", "hint": "Push expected closing brackets (`')'`, `']'`, `'}'`) on opening chars so closing check is a single equality test."},
            {"title": "Min Stack", "slug": "min-stack", "diff": "Medium", "mins": 15, "pattern": "Augmented Stack `(val, currentMin)`", "companies": ["Morgan Stanley", "JPMC", "Bloomberg"], "complexity": "O(1) per op · O(N) space", "hint": "Store `pair<int, int>{val, min(val, st.top().second)}` so `getMin()` is always O(1)."},
            {"title": "Evaluate Reverse Polish Notation", "slug": "evaluate-reverse-polish-notation", "diff": "Medium", "mins": 15, "pattern": "Postfix Operand Stack", "companies": ["Nomura", "JPMC", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Watch operand order when popping: first popped is `b` (right), second popped is `a` (left) for `a - b` and `a / b`!"},
            {"title": "Decode String", "slug": "decode-string", "diff": "Medium", "mins": 20, "pattern": "Context-Saving Stack", "companies": ["Morgan Stanley", "JPMC", "Google"], "complexity": "O(|output|) time · O(|output|) space", "hint": "Save `(outer_string, repeat_count)` onto the stack when encountering `'['`, and restore + repeat on `']'`."},
            {"title": "Basic Calculator II", "slug": "basic-calculator-ii", "diff": "Medium", "mins": 22, "pattern": "Last-Operator Deferred Sum Stack", "companies": ["Morgan Stanley", "Meta"], "complexity": "O(N) time · O(N) (or O(1)) space", "hint": "Track `prevOp` (init `'+'`): push `+num` / `-num` for `+`/`-`, and collapse `st.top() * num` or `st.top() / num` immediately for `*`/`/`."},
            {"title": "Basic Calculator", "slug": "basic-calculator", "diff": "Hard", "mins": 30, "pattern": "Sign & Running-Result Stack", "companies": ["Morgan Stanley", "Google", "DE Shaw"], "complexity": "O(N) time · O(N) space", "hint": "Maintain `res` and `sign` (`+1`/`-1`); on `'('` push `(res, sign)` and reset `res=0, sign=1`; on `')'` set `res = prevRes + prevSign * res`."},
        ],
    },
    {
        "day": 10,
        "phase": "Phase 2 · Binary Search, Monotonic Stacks & Greedy",
        "title": "Monotonic Stack — Next Greater & Subarray Contribution",
        "overview": "Find every element's Nearest Greater/Smaller to Left & Right in O(N), then count how many subarrays each element dominates (`leftSpan * rightSpan`).",
        "cpp_template": """// Nearest Smaller to Left (strict <) & Right (<= to avoid double-counting duplicates!)
vector<int> prevLess(n, -1), nextLessEq(n, n);
stack<int> st;
for (int i = 0; i < n; ++i) {
    while (!st.empty() && a[st.top()] >= a[i]) {
        nextLessEq[st.top()] = i; // first <= on right (Wait: > gives strict, >= gives <=)
        st.pop();
    }
    if (!st.empty()) prevLess[i] = st.top(); // strict < on left
    st.push(i);
}""",
        "pitfalls": [
            "In `Sum of Subarray Minimums`, use strict `<` on one side and non-strict `<=` on the other side so duplicate values like `[2, 2]` are counted ONCE, not twice!",
            "Push a sentinel `0` height at `i == n` in `Largest Rectangle in Histogram` to flush remaining bars cleanly.",
        ],
        "problems": [
            {"title": "Daily Temperatures", "slug": "daily-temperatures", "diff": "Medium", "mins": 15, "pattern": "Monotonic Decreasing Stack", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Store indices in a decreasing temperature stack; when `T[i] > T[st.top()]`, pop `j` and set `ans[j] = i - j`."},
            {"title": "Next Greater Element II", "slug": "next-greater-element-ii", "diff": "Medium", "mins": 18, "pattern": "Circular Array `2*N` Sweep", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Loop `i` from `0` to `2*n - 1` indexing `nums[i % n]`, only pushing onto stack when `i < n`."},
            {"title": "Online Stock Span", "slug": "online-stock-span", "diff": "Medium", "mins": 15, "pattern": "Compressed `(price, span)` Stack", "companies": ["Morgan Stanley", "Nomura", "JPMC"], "complexity": "O(1) amortized · O(N) space", "hint": "Pop all top pairs with `price <= today` while adding their `span` into `todaySpan = 1 + sum`."},
            {"title": "Remove K Digits", "slug": "remove-k-digits", "diff": "Medium", "mins": 20, "pattern": "Lexicographically Monotonic Increasing Stack", "companies": ["JPMC", "Goldman Sachs", "Microsoft"], "complexity": "O(N) time · O(N) space", "hint": "While `k > 0 && !res.empty() && res.back() > d`, pop and `--k`; remember leftover `k` pops at the end + strip leading `'0'`s!"},
            {"title": "Sum of Subarray Minimums", "slug": "sum-of-subarray-minimums", "diff": "Medium", "mins": 25, "pattern": "Element Contribution (`L * R * val`)", "companies": ["JPMC", "Amazon", "DE Shaw"], "complexity": "O(N) time · O(N) space", "hint": "Each `arr[i]` is minimum in `(i - prevStrictlySmaller) * (nextSmallerOrEqual - i)` subarrays; watch `1LL` modulo `1e9+7`!"},
            {"title": "Largest Rectangle in Histogram", "slug": "largest-rectangle-in-histogram", "diff": "Hard", "mins": 25, "pattern": "Monotonic Increasing Boundary Stack", "companies": ["Morgan Stanley", "Goldman Sachs", "Google"], "complexity": "O(N) time · O(N) space", "hint": "When bar `h` is popped by right boundary `i`, its left boundary is the *new* `st.top()` (or `-1`), so width is `i - left - 1`."},
        ],
    },
    {
        "day": 11,
        "phase": "Phase 2 · Binary Search, Monotonic Stacks & Greedy",
        "title": "Greedy Invariants & Custom C++ Comparator Sorting",
        "overview": "Prove greedy local choices via exchange arguments or two-pass directional sweeps, and write strict-weak-ordering comparators in C++.",
        "cpp_template": """// C++ Strict Weak Ordering Comparator Rule:
// MUST return `false` when a == b! Never use `<=` or `>=` inside std::sort!
sort(s.begin(), s.end(), [](const string& a, const string& b) {
    return a + b > b + a; // strictly > (never >= !)
});""",
        "pitfalls": [
            "Using `<=` or `>=` in a C++ `std::sort` lambda violates strict weak ordering and causes runtime segfaults on GCC (`libstdc++`) with duplicate elements!",
        ],
        "problems": [
            {"title": "Jump Game", "slug": "jump-game", "diff": "Medium", "mins": 12, "pattern": "Farthest Reachable Frontier", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Track `reach = max(reach, i + nums[i])`; if `i > reach` at any index, return `false`."},
            {"title": "Jump Game II", "slug": "jump-game-ii", "diff": "Medium", "mins": 18, "pattern": "Implicit 1D BFS Layer Greedy", "companies": "JPMC, Goldman Sachs, Amazon".split(", "), "complexity": "O(N) time · O(1) space", "hint": "Maintain `currEnd` and `farthest`; whenever `i == currEnd` (up to `n - 2`), increment `jumps` and set `currEnd = farthest`."},
            {"title": "Gas Station", "slug": "gas-station", "diff": "Medium", "mins": 18, "pattern": "Prefix Minimum Reset Greedy", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(N) time · O(1) space", "hint": "If `sum(gas) < sum(cost)` return `-1`; otherwise whenever running `tank < 0` at `i`, reset `start = i + 1` and `tank = 0`."},
            {"title": "Largest Number", "slug": "largest-number", "diff": "Medium", "mins": 18, "pattern": "Exchange-Argument String Comparator", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N log N * K) time · O(N * K) space", "hint": "Sort stringified numbers with `a + b > b + a`; handle the all-zeros edge case `res[0] == '0'` -> `\"0\"`."},
            {"title": "Candy", "slug": "candy", "diff": "Hard", "mins": 25, "pattern": "Two-Pass Left & Right Slope Greedy", "companies": ["Morgan Stanley", "Goldman Sachs", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Left-to-right pass satisfies left-neighbor ratings (`c[i] = c[i-1] + 1`); right-to-left pass enforces `c[i] = max(c[i], c[i+1] + 1)`."},
        ],
    },

    # ==================== PHASE 3: LINKED LISTS, SYSTEM DS DESIGN & BITWISE (DAYS 12-16) ====================
    {
        "day": 12,
        "phase": "Phase 3 · Linked Lists, C++ Data Structure Design & Bitwise",
        "title": "Linked List Reversal, Floyd's Cycle & K-Group Surgery",
        "overview": "Use stack-allocated dummy sentinel nodes (`ListNode dummy(0, head);`) so head modifications never require special-case null branches.",
        "cpp_template": """// Stack-allocated Dummy Node + In-place Reversal
ListNode* reverseList(ListNode* head) {
    ListNode* prev = nullptr;
    while (head) {
        ListNode* nxt = head->next;
        head->next = prev;
        prev = head;
        head = nxt;
    }
    return prev;
}""",
        "pitfalls": [
            "Allocate `ListNode dummy(0);` on the stack (`&dummy`), NOT `new ListNode(0)`, so you never leak memory.",
            "When splitting a linked list in half with `slow`/`fast`, start `fast = head->next` so `slow` stops at the *end of the first half*!",
        ],
        "problems": [
            {"title": "Reverse Linked List", "slug": "reverse-linked-list", "diff": "Easy", "mins": 10, "pattern": "3-Pointer Iterative Reversal", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(N) time · O(1) space", "hint": "Know both the iterative 3-pointer loop and recursive `head->next->next = head; head->next = nullptr;` cold."},
            {"title": "Linked List Cycle II", "slug": "linked-list-cycle-ii", "diff": "Medium", "mins": 18, "pattern": "Floyd's Tortoise & Hare Entry Point", "companies": ["Morgan Stanley", "JPMC"], "complexity": "O(N) time · O(1) space", "hint": "Once `slow == fast`, reset a pointer `p = head` and advance `p` and `slow` 1 step each until `p == slow`."},
            {"title": "Remove Nth Node From End of List", "slug": "remove-nth-node-from-end-of-list", "diff": "Medium", "mins": 15, "pattern": "N-Gap Two Pointers + Dummy", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Start both at `&dummy`, advance `fast` by `n + 1` steps, then move both until `fast == nullptr`."},
            {"title": "Palindrome Linked List", "slug": "palindrome-linked-list", "diff": "Easy", "mins": 15, "pattern": "Midpoint + Reverse Second Half", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Find middle, reverse second half in-place, compare both halves, and (good interview hygiene!) restore the second half."},
            {"title": "Reorder List", "slug": "reorder-list", "diff": "Medium", "mins": 20, "pattern": "Split + Reverse + Zipper Merge", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N) time · O(1) space", "hint": "Combines 3 primitives: find middle (`slow->next = nullptr` to cut!), reverse second half, interleave nodes."},
            {"title": "Reverse Nodes in k-Group", "slug": "reverse-nodes-in-k-group", "diff": "Hard", "mins": 30, "pattern": "K-Ahead Scout + Group Rewire", "companies": ["Morgan Stanley", "JPMC", "Microsoft"], "complexity": "O(N) time · O(1) space", "hint": "Walk `kth` node from `groupPrev`; if null break; reverse `[groupPrev->next .. kth]`, relink `groupPrev->next` and advance `groupPrev`."},
        ],
    },
    {
        "day": 13,
        "phase": "Phase 3 · Linked Lists, C++ Data Structure Design & Bitwise",
        "title": "Linked List Merging, Cloning & Divide-and-Conquer",
        "overview": "Handle multi-list merges with `priority_queue`, O(1)-space random-pointer interleaving, and bottom-up/top-down linked-list merge sort.",
        "cpp_template": """// Min-Heap of ListNode* in C++17
auto cmp = [](ListNode* a, ListNode* b) { return a->val > b->val; };
priority_queue<ListNode*, vector<ListNode*>, decltype(cmp)> pq(cmp);
for (auto* h : lists) if (h) pq.push(h);""",
        "pitfalls": [
            "Never push `nullptr` into the `priority_queue` when initializing `Merge k Sorted Lists`!",
            "Remember the final carry (`while (l1 || l2 || carry)`) in `Add Two Numbers`.",
        ],
        "problems": [
            {"title": "Merge Two Sorted Lists", "slug": "merge-two-sorted-lists", "diff": "Easy", "mins": 10, "pattern": "Dummy Tail Stitch", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(M + N) time · O(1) space", "hint": "Attach the smaller node to `tail->next`, advance, then attach `l1 ? l1 : l2` at the end."},
            {"title": "Add Two Numbers", "slug": "add-two-numbers", "diff": "Medium", "mins": 15, "pattern": "Digit-by-Digit Carry Loop", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(max(M, N)) time · O(1) aux space", "hint": "Single loop `while (l1 || l2 || carry)` eliminates all post-loop tail duplication."},
            {"title": "Copy List with Random Pointer", "slug": "copy-list-with-random-pointer", "diff": "Medium", "mins": 20, "pattern": "Interleaved Node Weaving", "companies": ["Morgan Stanley", "JPMC", "Amazon"], "complexity": "O(N) time · O(1) aux space", "hint": "Weave `A -> A' -> B -> B'`, set `A'->random = A->random ? A->random->next : nullptr`, then unweave both lists!"},
            {"title": "Sort List", "slug": "sort-list", "diff": "Medium", "mins": 25, "pattern": "Linked List Merge Sort", "companies": ["Morgan Stanley", "Microsoft"], "complexity": "O(N log N) time · O(log N) (or O(1) bottom-up) space", "hint": "Split at midpoint (`slow->next = nullptr`), recursively sort left & right, and reuse `mergeTwoLists`."},
            {"title": "Merge k Sorted Lists", "slug": "merge-k-sorted-lists", "diff": "Hard", "mins": 22, "pattern": "Min-Heap K-Way Merge", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Amazon"], "complexity": "O(N log K) time · O(K) space", "hint": "Maintain a size-`K` min-heap of active list heads; pop smallest, append to `tail`, and push `node->next` if non-null."},
        ],
    },
    {
        "day": 14,
        "phase": "Phase 3 · Linked Lists, C++ Data Structure Design & Bitwise",
        "title": "O(1) Data Structure Design in C++ (LRU, LFU, RandomizedSet)",
        "overview": "Morgan Stanley & JPMC Round-2 interviewers LOVE O(1) composite data structures: combine `unordered_map` with `std::list::splice` or swap-with-back `vector`.",
        "cpp_template": """// C++ std::list::splice moves an iterator to front in O(1) WITHOUT invalidating iterators!
list<pair<int, int>> dll; // {key, val}
unordered_map<int, list<pair<int, int>>::iterator> pos;

void touch(auto it) {
    dll.splice(dll.begin(), dll, it); // O(1) pointer rewire, iterator stays valid!
}""",
        "pitfalls": [
            "`std::list` iterators stay valid across `splice`/`push_front`/`erase` (unlike `vector`/`deque`!).",
            "In `Insert Delete GetRandom O(1)`, update `idx[lastVal] = delIdx` BEFORE `vec.pop_back()` and `idx.erase(val)` (handles deleting the last element itself!).",
        ],
        "problems": [
            {"title": "LRU Cache", "slug": "lru-cache", "diff": "Medium", "mins": 25, "pattern": "HashMap + Doubly Linked List (`std::list::splice`)", "companies": ["Morgan Stanley", "JPMC", "Nomura", "Goldman Sachs"], "complexity": "O(1) get/put · O(C) space", "hint": "Use `dll.splice(dll.begin(), dll, it)` to promote hits in O(1), and evict `dll.back()` when `size > cap`."},
            {"title": "Insert Delete GetRandom O(1)", "slug": "insert-delete-getrandom-o1", "diff": "Medium", "mins": 20, "pattern": "Vector + Value-to-Index HashMap", "companies": ["JPMC", "Morgan Stanley", "Bloomberg"], "complexity": "O(1) avg all ops · O(N) space", "hint": "To erase `val` in O(1), overwrite `v[pos[val]] = v.back()`, update `pos[v.back()]`, then `v.pop_back()`."},
            {"title": "Time Based Key-Value Store", "slug": "time-based-key-value-store", "diff": "Medium", "mins": 20, "pattern": "HashMap of Sorted `(timestamp, val)` Vectors", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(1) set · O(log N) get", "hint": "Timestamps in `set` are strictly increasing, so append to `vector<pair<int,string>>` and query with `upper_bound` then `--it`."},
            {"title": "Design Twitter", "slug": "design-twitter", "diff": "Medium", "mins": 25, "pattern": "K-Way Reverse-Chronological Heap Merge", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(F log F) getNewsFeed", "hint": "Seed a max-heap with the latest tweet iterator of user + followees, popping at most 10 times."},
            {"title": "LFU Cache", "slug": "lfu-cache", "diff": "Hard", "mins": 35, "pattern": "Freq-to-DLL Buckets + `minFreq` Pointer", "companies": ["Morgan Stanley", "Goldman Sachs", "Amazon"], "complexity": "O(1) get/put · O(C) space", "hint": "Map `freq -> list<Node>` and `key -> list::iterator`; increment `minFreq` whenever `freqList[minFreq]` becomes empty on promotion."},
        ],
    },
    {
        "day": 15,
        "phase": "Phase 3 · Linked Lists, C++ Data Structure Design & Bitwise",
        "title": "Financial Stream, Tick-Data & Versioned Structures",
        "overview": "Directly inspired by JPMC, Morgan Stanley & Nomura market-data/trading engineering interviews: out-of-order price tick corrections, streaming medians, and versioned snapshots.",
        "cpp_template": """// Streaming Median with Two Heaps (Max-Heap Left, Min-Heap Right)
priority_queue<int> lo;                            // max-heap (smaller half)
priority_queue<int, vector<int>, greater<int>> hi; // min-heap (larger half)
void addNum(int x) {
    lo.push(x);
    hi.push(lo.top()); lo.pop();
    if (hi.size() > lo.size()) { lo.push(hi.top()); hi.pop(); }
}""",
        "pitfalls": [
            "In `Stock Price Fluctuation`, using `multiset::erase(price)` erases ALL copies of `price`! Always write `ms.erase(ms.find(oldPrice))` to erase a single occurrence.",
            "With lazy heap deletion (`(price, timestamp)`), pop stale entries where `latestPrice[ts] != price` before returning `top()`.",
        ],
        "problems": [
            {"title": "Number of Recent Calls", "slug": "number-of-recent-calls", "diff": "Easy", "mins": 10, "pattern": "Sliding Timestamp Queue", "companies": ["JPMC", "Bloomberg"], "complexity": "O(1) amortized · O(W) space", "hint": "Push `t` to `queue<int>` and `pop()` while `q.front() < t - 3000` (foundation of rate-limiters & hit counters!)."},
            {"title": "Design Browser History", "slug": "design-browser-history", "diff": "Medium", "mins": 15, "pattern": "Dynamic Vector + `curr` & `end` Bounds", "companies": ["Morgan Stanley", "Bloomberg"], "complexity": "O(1) all ops · O(N) space", "hint": "Maintain a `vector<string> hist` with `curr` and logical `last` index — `visit` overwrites `hist[++curr]` and sets `last = curr` in O(1)!"},
            {"title": "Snapshot Array", "slug": "snapshot-array", "diff": "Medium", "mins": 20, "pattern": "Per-Slot `(snap_id, val)` Binary Search", "companies": ["Google", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(1) set/snap · O(log S) get", "hint": "Never copy the whole array on `snap()`! Store delta history `vector<pair<int,int>>` per index and `upper_bound` by `snap_id`."},
            {"title": "Stock Price Fluctuation", "slug": "stock-price-fluctuation", "diff": "Medium", "mins": 22, "pattern": "HashMap + `multiset` / Lazy Heaps", "companies": ["Nomura", "Morgan Stanley", "JPMC", "Google"], "complexity": "O(log N) update · O(1) queries", "hint": "Real market-feed tick-correction problem! Track `ts -> price` + `multiset<int> prices` (using `ms.erase(ms.find(old))`) or lazy min/max heaps."},
            {"title": "Find Median from Data Stream", "slug": "find-median-from-data-stream", "diff": "Hard", "mins": 25, "pattern": "Balanced Max-Heap + Min-Heap", "companies": ["Morgan Stanley", "JPMC", "Nomura", "Goldman Sachs"], "complexity": "O(log N) add · O(1) median", "hint": "Keep `|lo| == |hi|` or `|lo| == |hi| + 1`; bounce every new value through `lo` -> `hi` -> rebalance."},
        ],
    },
    {
        "day": 16,
        "phase": "Phase 3 · Linked Lists, C++ Data Structure Design & Bitwise",
        "title": "Bit Manipulation, XOR Invariants & Fast Exponentiation",
        "overview": "Exploit `x & (x - 1)` (clears lowest set bit), `x & -x` (isolates lowest set bit), and binary exponentiation in O(log N).",
        "cpp_template": """// Isolate lowest set bit Safely (cast to unsigned to avoid UB on INT_MIN!)
unsigned int lowbit = (unsigned int)xorAll & -(unsigned int)xorAll;

// Fast Binary Exponentiation O(log exp)
double myPow(double x, long long n) {
    if (n < 0) { x = 1.0 / x; n = -n; }
    double res = 1.0;
    for (; n > 0; n >>= 1, x *= x)
        if (n & 1) res *= x;
    return res;
}""",
        "pitfalls": [
            "Negating `INT_MIN` (`-2147483648`) in 32-bit `int` is signed overflow UB! Cast `n` to `long long` in `Pow(x, n)` and `xorAll` to `unsigned int` before `-xorAll`.",
            "Bitwise `&`, `^`, `|` have LOWER operator precedence than `==` and `!=` in C++! Always parenthesize `(mask & bit) != 0`.",
        ],
        "problems": [
            {"title": "Single Number", "slug": "single-number", "diff": "Easy", "mins": 8, "pattern": "XOR Cancellation (`a ^ a = 0`)", "companies": ["JPMC", "Nomura"], "complexity": "O(N) time · O(1) space", "hint": "XOR all elements together; every pair cancels to 0 leaving the unique number."},
            {"title": "Number of 1 Bits", "slug": "number-of-1-bits", "diff": "Easy", "mins": 8, "pattern": "Brian Kernighan `n &= (n - 1)`", "companies": ["JPMC", "Qualcomm"], "complexity": "O(popcount) time · O(1) space", "hint": "Loop `while (n) { n &= (n - 1); ++cnt; }` (also mention GCC builtin `__builtin_popcount(n)`)."},
            {"title": "Counting Bits", "slug": "counting-bits", "diff": "Easy", "mins": 12, "pattern": "Bitwise DP `dp[i] = dp[i >> 1] + (i & 1)`", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(N) space", "hint": "`dp[i] = dp[i & (i - 1)] + 1` or `dp[i >> 1] + (i & 1)` computes every popcount in O(1)."},
            {"title": "Single Number III", "slug": "single-number-iii", "diff": "Medium", "mins": 20, "pattern": "Differentiating Bit Partition", "companies": ["Morgan Stanley", "DE Shaw"], "complexity": "O(N) time · O(1) space", "hint": "Let `xr = a ^ b`; isolate one differing set bit `low = (unsigned)xr & -(unsigned)xr` and partition the array into two XOR groups."},
            {"title": "Bitwise AND of Numbers Range", "slug": "bitwise-and-of-numbers-range", "diff": "Medium", "mins": 18, "pattern": "Common Binary Prefix", "companies": ["JPMC", "Amazon"], "complexity": "O(log M) time · O(1) space", "hint": "Any bit below the highest differing bit flips across `[left..right]`; repeatedly clear `right &= (right - 1)` while `right > left`."},
            {"title": "Pow(x, n)", "slug": "powx-n", "diff": "Medium", "mins": 15, "pattern": "Binary Exponentiation", "companies": ["Morgan Stanley", "JPMC", "Goldman Sachs"], "complexity": "O(log |N|) time · O(1) space", "hint": "Convert `int n` to `long long N = n` before `N = -N` so `n = INT_MIN` doesn't overflow!"},
        ],
    },

    # ==================== PHASE 4: BACKTRACKING, HEAPS & OA CONSOLIDATION (DAYS 17-21) ====================
    {
        "day": 17,
        "phase": "Phase 4 · Backtracking & Priority Queues",
        "title": "Backtracking — Subsets, Combinations & Permutations",
        "overview": "Distinguish subset/combination trees (pass `start` index) from permutation trees (track `used` mask), and prune duplicate branches by sorting + `if (i > start && a[i] == a[i-1]) continue;`.",
        "cpp_template": """// Deduplicated Combination / Subset Backtracking
sort(a.begin(), a.end());
auto dfs = [&](auto& self, int start, int rem) -> void {
    if (rem == 0) { ans.push_back(path); return; }
    for (int i = start; i < (int)a.size() && a[i] <= rem; ++i) {
        if (i > start && a[i] == a[i - 1]) continue; // skip sibling duplicates
        path.push_back(a[i]);
        self(self, i + 1, rem - a[i]); // use `i` if reuse allowed, `i+1` if single-use
        path.pop_back();
    }
};""",
        "pitfalls": [
            "Write `i > start && a[i] == a[i - 1]` (skip *sibling* duplicates at the same recursion depth), NEVER `i > 0` (which wrongly blocks picking `[1, 1]` along the same branch!).",
        ],
        "problems": [
            {"title": "Subsets", "slug": "subsets", "diff": "Medium", "mins": 12, "pattern": "Include/Exclude or For-Loop DFS", "companies": ["JPMC", "Amazon"], "complexity": "O(N * 2^N) time · O(N) stack", "hint": "Push `path` at entry of every DFS node, then loop `i` from `start` to `n - 1`."},
            {"title": "Subsets II", "slug": "subsets-ii", "diff": "Medium", "mins": 15, "pattern": "Sort + Sibling Dedup DFS", "companies": ["Morgan Stanley", "Bloomberg"], "complexity": "O(N * 2^N) time · O(N) stack", "hint": "Sort `nums` first, then skip `if (i > start && nums[i] == nums[i - 1]) continue;`."},
            {"title": "Combinations", "slug": "combinations", "diff": "Medium", "mins": 15, "pattern": "Remaining-Count Pruned DFS", "companies": ["Google", "Amazon"], "complexity": "O(K * C(N, K)) time · O(K) stack", "hint": "Prune upper loop bound to `i <= n - (k - (int)path.size()) + 1` for a massive speedup."},
            {"title": "Combination Sum", "slug": "combination-sum", "diff": "Medium", "mins": 18, "pattern": "Unbounded Pick (`recurse(i)`)", "companies": ["JPMC", "Morgan Stanley", "Airbnb"], "complexity": "O(N^(T/M)) time · O(T/M) stack", "hint": "Sort candidates so `if (c[i] > rem) break;` cuts dead branches immediately; pass `i` (not `i + 1`) to allow reuse."},
            {"title": "Combination Sum II", "slug": "combination-sum-ii", "diff": "Medium", "mins": 18, "pattern": "Single-Use + Sibling Dedup", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(2^N) time · O(N) stack", "hint": "Sort + `i > start && c[i] == c[i-1]` + early `c[i] > rem` break + recurse on `i + 1`."},
            {"title": "Permutations", "slug": "permutations", "diff": "Medium", "mins": 15, "pattern": "In-Place Swap Backtracking", "companies": ["Morgan Stanley", "JPMC", "Microsoft"], "complexity": "O(N * N!) time · O(N) stack", "hint": "Swap `nums[idx]` with `nums[i]` for `i in [idx..n-1]`, recurse `idx + 1`, then swap back — zero extra `visited` array needed!"},
        ],
    },
    {
        "day": 18,
        "phase": "Phase 4 · Backtracking & Priority Queues",
        "title": "Constraint Satisfaction, String Partitioning & Grid Search",
        "overview": "Prune combinatorial search spaces using O(1) bitmask constraints (rows/cols/diagonals) and precomputed palindrome tables.",
        "cpp_template": """// O(1) Bitmask Constraint Check for N-Queens
// colMask, diag1Mask (r - c + n), diag2Mask (r + c)
int bitC = 1 << c, bitD1 = 1 << (r - c + n), bitD2 = 1 << (r + c);
if (!(cols & bitC) && !(d1 & bitD1) && !(d2 & bitD2)) {
    place(r, c);
    dfs(r + 1, cols | bitC, d1 | bitD1, d2 | bitD2);
    unplace(r, c);
}""",
        "pitfalls": [
            "In `Word Search`, mutate `board[r][c] = '#'` in-place before recursing and restore `board[r][c] = saved` right after — allocating a `vector<vector<bool>>` per start cell causes TLE!",
        ],
        "problems": [
            {"title": "Letter Combinations of a Phone Number", "slug": "letter-combinations-of-a-phone-number", "diff": "Medium", "mins": 15, "pattern": "Multi-Way Digit Mapping DFS", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N * 4^N) time · O(N) stack", "hint": "Use a `static constexpr array<string_view, 10>` keypad map and mutate `path.push_back` / `pop_back`."},
            {"title": "Generate Parentheses", "slug": "generate-parentheses", "diff": "Medium", "mins": 15, "pattern": "Catalan Prefix-Validity Pruning", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(4^N / sqrt(N)) time · O(N) stack", "hint": "Branch `'('` whenever `open < n`, and branch `')'` only when `close < open`."},
            {"title": "Palindrome Partitioning", "slug": "palindrome-partitioning", "diff": "Medium", "mins": 22, "pattern": "Precomputed `isPal[i][j]` + DFS", "companies": ["JPMC", "Google"], "complexity": "O(N * 2^N) time · O(N^2) space", "hint": "Precompute `bool isPal[16][16]` in O(N^2) first so every DFS transition check is O(1)."},
            {"title": "Word Search", "slug": "word-search", "diff": "Medium", "mins": 22, "pattern": "In-Place Grid Backtracking", "companies": ["Morgan Stanley", "JPMC", "Bloomberg"], "complexity": "O(R * C * 3^L) time · O(L) stack", "hint": "Reverse `word` first if its last char is rarer on the board than its first char — cuts search branching 10x!"},
            {"title": "N-Queens", "slug": "n-queens", "diff": "Hard", "mins": 25, "pattern": "Row-by-Row Bitmask Backtracking", "companies": ["Morgan Stanley", "Amazon", "DE Shaw"], "complexity": "O(N!) time · O(N^2) board space", "hint": "Place 1 queen per row tracking `colMask`, `diagMask (r - c + n)`, and `antiDiagMask (r + c)` in 3 integer bitmasks."},
        ],
    },
    {
        "day": 19,
        "phase": "Phase 4 · Backtracking & Priority Queues",
        "title": "Heaps (`std::priority_queue`), Top-K & Regret Greedy",
        "overview": "Keep a bounded size-K heap for O(N log K) Top-K selection, and use 'regret greedy' (commit cheaply now, swap out worst past choice via heap when budget runs out!).",
        "cpp_template": """// Size-K Min-Heap for Kth Largest + Regret Greedy (Furthest Building)
priority_queue<int, vector<int>, greater<int>> ladderClimbs; // min-heap
for (int i = 0; i + 1 < n; ++i) {
    int climb = h[i + 1] - h[i];
    if (climb <= 0) continue;
    ladderClimbs.push(climb);
    if ((int)ladderClimbs.size() > ladders) {
        bricks -= ladderClimbs.top(); ladderClimbs.pop();
        if (bricks < 0) return i;
    }
}""",
        "pitfalls": [
            "Remember C++ `priority_queue<int>` is a **MAX-heap** by default; pass `vector<T>, greater<T>` for a **MIN-heap**!",
            "Don't compute `sqrt()` when comparing Euclidean distances — compare squared `1LL*x*x + 1LL*y*y` directly.",
        ],
        "problems": [
            {"title": "Last Stone Weight", "slug": "last-stone-weight", "diff": "Easy", "mins": 10, "pattern": "Max-Heap Simulation", "companies": ["JPMC", "Visa"], "complexity": "O(N log N) time · O(N) space", "hint": "Pop top two `y, x` from `priority_queue<int>` and push `y - x` if `y != x`."},
            {"title": "Kth Largest Element in an Array", "slug": "kth-largest-element-in-an-array", "diff": "Medium", "mins": 15, "pattern": "Size-K Min-Heap / `nth_element`", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Meta"], "complexity": "O(N log K) heap / O(N) avg Quickselect", "hint": "Maintain a size-`K` min-heap (and mention C++ STL `nth_element(a.begin(), a.begin() + n - k, a.end())`!)."},
            {"title": "K Closest Points to Origin", "slug": "k-closest-points-to-origin", "diff": "Medium", "mins": 15, "pattern": "Size-K Max-Heap", "companies": ["JPMC", "Amazon", "Meta"], "complexity": "O(N log K) time · O(K) space", "hint": "Keep a size-`K` **max**-heap keyed by `x*x + y*y` so farther points get evicted immediately."},
            {"title": "Reorganize String", "slug": "reorganize-string", "diff": "Medium", "mins": 20, "pattern": "Greedy Most-Frequent Interleaving", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(N log 26) time · O(1) aux space", "hint": "If `maxFreq > (n + 1) / 2` return `\"\"`; either pop top-2 chars from max-heap each turn or fill even indices `0, 2, 4...` first!"},
            {"title": "Task Scheduler", "slug": "task-scheduler", "diff": "Medium", "mins": 22, "pattern": "Cooldown Queue + Max-Heap / Idle Frame Formula", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(N) math / O(T log 26) sim", "hint": "Math shortcut: `max((int)tasks.size(), (maxFreq - 1) * (n + 1) + countWithMaxFreq)`. Know the heap+cooldown-queue simulation too!"},
            {"title": "Furthest Building You Can Reach", "slug": "furthest-building-you-can-reach", "diff": "Medium", "mins": 20, "pattern": "Regret Greedy Min-Heap", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(N log L) time · O(L) space", "hint": "Assign ladders to the `L` largest climbs seen so far via a min-heap, paying bricks for whichever smallest climb overflows the heap."},
        ],
    },
    {
        "day": 20,
        "phase": "Phase 4 · Backtracking & Priority Queues",
        "title": "Dual-Heap Greedy, K-Way Frontier & Event Scheduling",
        "overview": "Unlock capital/tasks dynamically as constraints become satisfied (sort by unlock threshold + max-heap of available rewards).",
        "cpp_template": """// Unlock-Threshold Sort + Available-Reward Max-Heap (IPO / CPU Scheduling)
sort(proj.begin(), proj.end()); // by {capital_needed, profit}
priority_queue<int> maxProfit;
int idx = 0;
while (k--) {
    while (idx < n && proj[idx].first <= W)
        maxProfit.push(proj[idx++].second);
    if (maxProfit.empty()) break;
    W += maxProfit.top(); maxProfit.pop();
}""",
        "pitfalls": [
            "In CPU/event scheduling when the ready heap becomes empty while tasks remain, **jump time directly** `time = max(time, tasks[idx].enqueueTime)` instead of incrementing `time++`!",
        ],
        "problems": [
            {"title": "Find K Pairs with Smallest Sums", "slug": "find-k-pairs-with-smallest-sums", "diff": "Medium", "mins": 22, "pattern": "Virtual Matrix K-Way Min-Heap", "companies": ["Morgan Stanley", "JPMC", "LinkedIn"], "complexity": "O(K log(min(K, M))) time · O(min(K, M)) space", "hint": "Seed `(a[i] + b[0], i, 0)` for `i in [0..min(m, k)-1]`; when popping `(i, j)`, push `(i, j + 1)` — zero visited set needed!"},
            {"title": "Kth Smallest Element in a Sorted Matrix", "slug": "kth-smallest-element-in-a-sorted-matrix", "diff": "Medium", "mins": 22, "pattern": "Value Binary Search + Staircase Count (or K-Way Heap)", "companies": ["JPMC", "Amazon", "Google"], "complexity": "O(N log(max - min)) time · O(1) space", "hint": "Binary search value `mid` in `[mat[0][0], mat[n-1][n-1]]` and count `<= mid` in O(N) walking from bottom-left corner!"},
            {"title": "Single-Threaded CPU", "slug": "single-threaded-cpu", "diff": "Medium", "mins": 22, "pattern": "Event Clock + `(procTime, origIdx)` Min-Heap", "companies": ["Morgan Stanley", "JPMC", "Google"], "complexity": "O(N log N) time · O(N) space", "hint": "Attach original index before sorting by `enqueueTime`; use `long long currTime` and fast-forward when heap is empty."},
            {"title": "IPO", "slug": "ipo", "diff": "Hard", "mins": 22, "pattern": "Sort by Capital + Profit Max-Heap", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N log N) time · O(N) space", "hint": "Sort projects by required `capital`, sweep available projects into a `profit` max-heap as `w` grows."},
            {"title": "Smallest Range Covering Elements from K Lists", "slug": "smallest-range-covering-elements-from-k-lists", "diff": "Hard", "mins": 28, "pattern": "Min-Heap + Tracked Current Max", "companies": ["Google", "DE Shaw", "Amazon"], "complexity": "O(N log K) time · O(K) space", "hint": "Keep 1 pointer per list in a min-heap while tracking `currMax`; range `[pq.top(), currMax]` shrinks until any list finishes."},
        ],
    },
    {
        "day": 21,
        "phase": "Phase 4 · Backtracking & Priority Queues",
        "title": "Milestone 1 — Timed Bank OA Simulation (Phases 1–4)",
        "overview": "Simulate a real 90–120 minute JPMC / Morgan Stanley / Nomura Online Assessment mixing arrays, modulo hashing, stacks, parametric binary search, and dual-heap room scheduling.",
        "cpp_template": """// Bank OA Speed Checklist (C++17):
// 1. Check constraints first: N <= 2e5 => O(N) or O(N log N); N <= 2000 => O(N^2); N <= 18 => O(2^N * N).
// 2. Watch 64-bit sums: use `long long` for timestamps, prefix sums, and products.
// 3. Test n=1, all-equal, and strictly decreasing inputs before submitting.""",
        "pitfalls": [
            "In `Subarray Sums Divisible by K`, normalize negative remainders with `int r = (pref % k + k) % k;`.",
            "In `Meeting Rooms III`, maintain BOTH `freeRooms` (min-heap of `roomId`) and `busyRooms` (min-heap of `{endTime, roomId}`).",
        ],
        "problems": [
            {"title": "Next Permutation", "slug": "next-permutation", "diff": "Medium", "mins": 18, "pattern": "Rightmost Dip + Successor Swap + Suffix Reverse", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Find rightmost `i` with `a[i] < a[i+1]`, swap `a[i]` with rightmost `a[j] > a[i]`, then `reverse(a.begin() + i + 1, a.end())`."},
            {"title": "Subarray Sums Divisible by K", "slug": "subarray-sums-divisible-by-k", "diff": "Medium", "mins": 15, "pattern": "Normalized Modulo Frequency Array", "companies": ["JPMC", "Morgan Stanley", "Twilio"], "complexity": "O(N + K) time · O(K) space", "hint": "Use `vector<int> cnt(k, 0); cnt[0] = 1;` and `rem = (rem + x % k + k) % k`."},
            {"title": "Asteroid Collision", "slug": "asteroid-collision", "diff": "Medium", "mins": 18, "pattern": "Directional Collision Stack", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(N) space", "hint": "Collisions ONLY occur when `st.back() > 0 && x < 0` (right-moving meets left-moving)!"},
            {"title": "Minimum Time to Complete Trips", "slug": "minimum-time-to-complete-trips", "diff": "Medium", "mins": 18, "pattern": "Parametric Binary Search", "companies": ["JPMC", "Uber", "Google"], "complexity": "O(N log(minT * totalTrips)) time · O(1) space", "hint": "Upper bound `hi = 1LL * (*min_element) * totalTrips`; cap running `trips >= totalTrips` inside `ok(mid)` to avoid `long long` overflow."},
            {"title": "Maximum Frequency Stack", "slug": "maximum-frequency-stack", "diff": "Hard", "mins": 22, "pattern": "Frequency-Bucketed Stacks (`group[freq]`)", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(1) push/pop · O(N) space", "hint": "No heap needed! Map `val -> freq` and `freq -> stack<int>`, tracking `maxFreq` (decrement `maxFreq` when `group[maxFreq]` empties)."},
            {"title": "Meeting Rooms III", "slug": "meeting-rooms-iii", "diff": "Hard", "mins": 28, "pattern": "Dual Min-Heaps (`freeRooms` & `busyRooms`)", "companies": ["Morgan Stanley", "Google", "JPMC"], "complexity": "O(M log N + M log M) time · O(N) space", "hint": "Before assigning meeting `[s, e)`, move all `busy` rooms with `end <= s` into `freeRooms`; if none free, delay onto earliest `busy.top()` using `long long`!"},
        ],
    },

    # ==================== PHASE 5: TREES, BSTs & TRIES (DAYS 22-28) ====================
    {
        "day": 22,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "Binary Tree Postorder DFS — Height, Balance & Max Path",
        "overview": "Compute subtree summaries bottom-up in a single postorder pass: update a global optimum using *both* children (`L + R`), while returning only *one* branch (`max(L, R)`) upward.",
        "cpp_template": """// Postorder Global-Update vs Single-Branch-Return Pattern
int best = INT_MIN;
auto dfs = [&](auto& self, TreeNode* u) -> int {
    if (!u) return 0;
    int L = max(0, self(self, u->left));  // clamp negative branches to 0!
    int R = max(0, self(self, u->right));
    best = max(best, u->val + L + R);     // arch path through u
    return u->val + max(L, R);            // extendable downward chain to parent
};""",
        "pitfalls": [
            "In `Binary Tree Maximum Path Sum`, initialize `best = INT_MIN` (not `0`!) because an all-negative tree `[-3]` must return `-3`.",
            "In `Balanced Binary Tree`, return `-1` sentinel from `height(u)` as soon as any subtree is unbalanced to guarantee O(N) instead of O(N^2).",
        ],
        "problems": [
            {"title": "Maximum Depth of Binary Tree", "slug": "maximum-depth-of-binary-tree", "diff": "Easy", "mins": 8, "pattern": "Base Postorder Height", "companies": ["JPMC", "Nomura"], "complexity": "O(N) time · O(H) stack", "hint": "`return u ? 1 + max(dfs(u->left), dfs(u->right)) : 0;`."},
            {"title": "Invert Binary Tree", "slug": "invert-binary-tree", "diff": "Easy", "mins": 8, "pattern": "Recursive Pointer Swap", "companies": ["JPMC", "Google"], "complexity": "O(N) time · O(H) stack", "hint": "`swap(u->left, u->right)` and recurse on both children."},
            {"title": "Balanced Binary Tree", "slug": "balanced-binary-tree", "diff": "Easy", "mins": 12, "pattern": "Bottom-Up `-1` Sentinel Height", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(H) stack", "hint": "If `L == -1 || R == -1 || abs(L - R) > 1` return `-1`; else `1 + max(L, R)`."},
            {"title": "Diameter of Binary Tree", "slug": "diameter-of-binary-tree", "diff": "Easy", "mins": 12, "pattern": "Postorder `L + R` Edge Count", "companies": ["JPMC", "Morgan Stanley", "Meta"], "complexity": "O(N) time · O(H) stack", "hint": "At each node update `ans = max(ans, L + R)` and return `1 + max(L, R)`."},
            {"title": "Path Sum II", "slug": "path-sum-ii", "diff": "Medium", "mins": 15, "pattern": "Root-to-Leaf Backtracking", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N^2) worst-case copy · O(H) stack", "hint": "Pass `vector<int>& path` by reference (push on entry, pop on exit); check `!u->left && !u->right && rem == u->val`."},
            {"title": "Binary Tree Maximum Path Sum", "slug": "binary-tree-maximum-path-sum", "diff": "Hard", "mins": 25, "pattern": "Clamped Postorder Gain", "companies": ["Morgan Stanley", "JPMC", "Nomura", "Goldman Sachs"], "complexity": "O(N) time · O(H) stack", "hint": "Clamp negative child gains `max(0, gain)`, update `best = max(best, u->val + L + R)`, return `u->val + max(L, R)`."},
        ],
    },
    {
        "day": 23,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "Binary Tree BFS, Coordinate Views & Parent-Graph BFS",
        "overview": "Snapshot `int sz = q.size()` per BFS level, normalize horizontal tree indices `idx - firstIdx` per level to prevent unsigned overflow, and build parent maps when distance radiates upward.",
        "cpp_template": """// Overflow-Safe Tree Width Indexing per BFS Level
queue<pair<TreeNode*, unsigned long long>> q;
q.push({root, 0});
while (!q.empty()) {
    int sz = (int)q.size();
    unsigned long long base = q.front().second, last = base;
    while (sz--) {
        auto [u, id] = q.front(); q.pop();
        id -= base; // normalize each level to start at 0!
        last = id;
        if (u->left)  q.push({u->left,  2 * id});
        if (u->right) q.push({u->right, 2 * id + 1});
    }
    ans = max(ans, last + 1);
}""",
        "pitfalls": [
            "A skewed 3000-node tree reaches index `2^3000`! Always subtract the level's `base` index (`id -= base`) AND use `unsigned long long`.",
        ],
        "problems": [
            {"title": "Binary Tree Level Order Traversal", "slug": "binary-tree-level-order-traversal", "diff": "Medium", "mins": 12, "pattern": "Level-Size Snapshot BFS", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N) time · O(W) space", "hint": "Capture `int sz = q.size()` at the top of each `while (!q.empty())` iteration."},
            {"title": "Binary Tree Zigzag Level Order Traversal", "slug": "binary-tree-zigzag-level-order-traversal", "diff": "Medium", "mins": 15, "pattern": "Direct Index-Write Level BFS", "companies": ["Morgan Stanley", "JPMC", "Amazon"], "complexity": "O(N) time · O(W) space", "hint": "Pre-size `vector<int> row(sz)` and write directly to `leftToRight ? i : (sz - 1 - i)` — no `reverse()` needed!"},
            {"title": "Binary Tree Right Side View", "slug": "binary-tree-right-side-view", "diff": "Medium", "mins": 12, "pattern": "Right-First DFS or Level-End BFS", "companies": ["JPMC", "Meta", "Morgan Stanley"], "complexity": "O(N) time · O(H) space", "hint": "Visit `(u, depth)` right-child-first; push `u->val` whenever `depth == (int)ans.size()`."},
            {"title": "Maximum Width of Binary Tree", "slug": "maximum-width-of-binary-tree", "diff": "Medium", "mins": 20, "pattern": "Normalized Heap-Index BFS", "companies": ["Morgan Stanley", "Amazon", "Google"], "complexity": "O(N) time · O(W) space", "hint": "Re-base every level by subtracting `q.front().second` so `2 * id + 1` stays small."},
            {"title": "All Nodes Distance K in Binary Tree", "slug": "all-nodes-distance-k-in-binary-tree", "diff": "Medium", "mins": 22, "pattern": "Parent Pointer Map + Undirected BFS", "companies": ["JPMC", "Morgan Stanley", "Meta"], "complexity": "O(N) time · O(N) space", "hint": "Record `unordered_map<TreeNode*, TreeNode*> par` in 1 DFS, then run a `k`-layer radial BFS from `target` across `{left, right, par}`."},
            {"title": "Vertical Order Traversal of a Binary Tree", "slug": "vertical-order-traversal-of-a-binary-tree", "diff": "Hard", "mins": 22, "pattern": "Coordinate `(col, row, val)` Sort", "companies": ["Morgan Stanley", "JPMC", "Meta"], "complexity": "O(N log N) time · O(N) space", "hint": "Collect tuples `(col, row, val)` via DFS, sort tuples lexicographically, and group by `col`."},
        ],
    },
    {
        "day": 24,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "LCA, Traversal Reconstruction & Tree Serialization",
        "overview": "Reconstruct trees in O(N) with a value-to-inorder-index hashmap, find LCA in a single postorder pass, and serialize trees cleanly with preorder tokens.",
        "cpp_template": """// Lowest Common Ancestor in 6 lines
TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    if (!root || root == p || root == q) return root;
    TreeNode* L = lowestCommonAncestor(root->left, p, q);
    TreeNode* R = lowestCommonAncestor(root->right, p, q);
    return (L && R) ? root : (L ? L : R);
}""",
        "pitfalls": [
            "Never slice sub-vectors when reconstructing trees from `preorder` + `inorder` (turns O(N) into O(N^2)!); pass integer bounds `(inL, inR)` and a `int& preIdx` cursor.",
        ],
        "problems": [
            {"title": "Lowest Common Ancestor of a Binary Tree", "slug": "lowest-common-ancestor-of-a-binary-tree", "diff": "Medium", "mins": 15, "pattern": "Postorder Bubble-Up LCA", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Meta"], "complexity": "O(N) time · O(H) stack", "hint": "If both `L` and `R` return non-null, current `root` is the split point (LCA); otherwise bubble up whichever side is non-null."},
            {"title": "Construct Binary Tree from Preorder and Inorder Traversal", "slug": "construct-binary-tree-from-preorder-and-inorder-traversal", "diff": "Medium", "mins": 20, "pattern": "Inorder Index Map + Preorder Cursor", "companies": ["Morgan Stanley", "JPMC", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Map `inorder[i] -> i`; pop `rootVal = preorder[preIdx++]`, split `[inL..mid-1]` (left first!) and `[mid+1..inR]`."},
            {"title": "Flatten Binary Tree to Linked List", "slug": "flatten-binary-tree-to-linked-list", "diff": "Medium", "mins": 18, "pattern": "Morris Threading (O(1) Space)", "companies": ["Morgan Stanley", "Microsoft"], "complexity": "O(N) time · O(1) space", "hint": "Whenever `curr->left` exists, wire the rightmost node of `curr->left` to `curr->right`, move `curr->left` to `curr->right`, and null `curr->left`."},
            {"title": "Count Complete Tree Nodes", "slug": "count-complete-tree-nodes", "diff": "Easy", "mins": 18, "pattern": "Left-Spine vs Right-Spine `O((log N)^2)`", "companies": ["Google", "Amazon"], "complexity": "O((log N)^2) time · O(log N) stack", "hint": "Compare leftmost depth `hL` and rightmost depth `hR`: if `hL == hR`, subtree is full (`(1 << hL) - 1`), else recurse!"},
            {"title": "Serialize and Deserialize Binary Tree", "slug": "serialize-and-deserialize-binary-tree", "diff": "Hard", "mins": 25, "pattern": "Preorder Stream with `#` Null Markers", "companies": ["Morgan Stanley", "JPMC", "Google", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Emit space-separated preorder values (`#` for null) and deserialize with `istringstream` in 8 recursive lines."},
        ],
    },
    {
        "day": 25,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "Binary Search Trees (BSTs) — Range Invariants & Inorder State",
        "overview": "Exploit strict BST range bounds `(low, high)` going top-down AND sorted inorder monotonicity `(prevNode)` going left-to-right.",
        "cpp_template": """// Controlled Iterative Inorder Stack (BST Iterator / Kth Smallest)
stack<TreeNode*> st;
auto pushLeft = [&](TreeNode* u) {
    while (u) { st.push(u); u = u->left; }
};
pushLeft(root);
// next(): TreeNode* u = st.top(); st.pop(); pushLeft(u->right);""",
        "pitfalls": [
            "In `Validate Binary Search Tree`, a node can equal `INT_MIN` or `INT_MAX`! Pass `TreeNode* minNode, TreeNode* maxNode` (or `long long` bounds), never `int` bounds!",
        ],
        "problems": [
            {"title": "Lowest Common Ancestor of a Binary Search Tree", "slug": "lowest-common-ancestor-of-a-binary-search-tree", "diff": "Medium", "mins": 10, "pattern": "Iterative BST Split Walk", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(H) time · O(1) space", "hint": "While both `p` and `q` are `< curr->val` go left; while both `> curr->val` go right; the first split is LCA in O(1) space!"},
            {"title": "Validate Binary Search Tree", "slug": "validate-binary-search-tree", "diff": "Medium", "mins": 15, "pattern": "Strict `(minNode, maxNode)` Bounds", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Bloomberg"], "complexity": "O(N) time · O(H) stack", "hint": "Checking only immediate children fails on deeper grandchildren; enforce `(lo < u->val && u->val < hi)` with `long long` or node pointers."},
            {"title": "Kth Smallest Element in a BST", "slug": "kth-smallest-element-in-a-bst", "diff": "Medium", "mins": 15, "pattern": "Early-Exit Iterative Inorder", "companies": ["Morgan Stanley", "JPMC", "Uber"], "complexity": "O(H + K) time · O(H) space", "hint": "Iterative inorder stack pops nodes in sorted order; return immediately when `--k == 0`."},
            {"title": "Delete Node in a BST", "slug": "delete-node-in-a-bst", "diff": "Medium", "mins": 20, "pattern": "Inorder Successor Splice", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(H) time · O(H) stack", "hint": "When target has 2 children, copy the minimum of `root->right` into `root->val` and recursively delete that successor from `root->right`."},
            {"title": "Binary Search Tree Iterator", "slug": "binary-search-tree-iterator", "diff": "Medium", "mins": 18, "pattern": "Lazy Left-Spine Stack", "companies": ["Morgan Stanley", "Meta", "Google"], "complexity": "O(1) amortized next() · O(H) space", "hint": "Each tree edge is pushed and popped once across `N` calls -> O(1) amortized time using only O(H) memory!"},
            {"title": "Recover Binary Search Tree", "slug": "recover-binary-search-tree", "diff": "Medium", "mins": 22, "pattern": "Inorder Inversion Pair Detection", "companies": ["Morgan Stanley", "Amazon", "Microsoft"], "complexity": "O(N) time · O(H) (or O(1) Morris) space", "hint": "Track `prev` during inorder: on EVERY drop `prev->val > curr->val`, set `if (!first) first = prev; second = curr;`, then `swap(first->val, second->val)`."},
        ],
    },
    {
        "day": 26,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "Tree DP, Prefix Sums on Trees & Re-Rooting",
        "overview": "Combine prefix-sum hashmaps with DFS backtracking on root-to-node paths, return multi-state DP tuples from subtrees, and master 2-pass re-rooting DP.",
        "cpp_template": """// 2-Pass Re-Rooting Tree DP (Sum of Distances in Tree)
// Pass 1 (postorder from 0): subSize[u] = 1 + sum(subSize[v]); ans[0] += subSize[v]
// Pass 2 (preorder from 0): moving root u -> child v shifts v's subtree (-subSize[v])
//                           and everything else (+(N - subSize[v])):
// ans[v] = ans[u] - subSize[v] + (n - subSize[v]);""",
        "pitfalls": [
            "In `Path Sum III`, you MUST decrement `pref[currSum]--` when backtracking out of node `u` so sibling branches don't see cousin prefix sums!",
        ],
        "problems": [
            {"title": "Path Sum III", "slug": "path-sum-iii", "diff": "Medium", "mins": 20, "pattern": "Root-to-Node Prefix Sum + Backtrack", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Exact tree analog of Subarray Sum Equals K (`long long curr`), plus `--freq[curr]` right before returning from `dfs(u)`!"},
            {"title": "House Robber III", "slug": "house-robber-iii", "diff": "Medium", "mins": 18, "pattern": "2-State Subtree DP `{skip, rob}`", "companies": ["Morgan Stanley", "Google"], "complexity": "O(N) time · O(H) stack", "hint": "Return `pair<int,int>{max(L.first, L.second) + max(R.first, R.second), u->val + L.first + R.first}` — no memo map needed!"},
            {"title": "Longest ZigZag Path in a Binary Tree", "slug": "longest-zigzag-path-in-a-binary-tree", "diff": "Medium", "mins": 18, "pattern": "Directional State DFS `(u, goLeft, len)`", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(H) stack", "hint": "Continue the zigzag with `len + 1` in the alternated direction, and reset to `1` in the same direction."},
            {"title": "Binary Tree Cameras", "slug": "binary-tree-cameras", "diff": "Hard", "mins": 25, "pattern": "3-State Greedy Postorder (`NEEDS`, `HAS_CAM`, `COVERED`)", "companies": ["Morgan Stanley", "Google", "Amazon"], "complexity": "O(N) time · O(H) stack", "hint": "Leaves shouldn't hold cameras — place cameras on parents of `NEEDS` nodes bottom-up; check if `root` itself returns `NEEDS` at the end!"},
            {"title": "Sum of Distances in Tree", "slug": "sum-of-distances-in-tree", "diff": "Hard", "mins": 30, "pattern": "2-Pass Re-Rooting Tree DP", "companies": ["Google", "DE Shaw", "Morgan Stanley"], "complexity": "O(N) time · O(N) space", "hint": "Compute `ans[0]` and `sz[u]` in postorder, then derive every child `ans[v] = ans[u] + n - 2 * sz[v]` in O(1) per edge during preorder!"},
        ],
    },
    {
        "day": 27,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "Prefix Trees (Tries) & Multi-Word Grid Pruning",
        "overview": "Use pool-allocated `vector<Node>` tries in C++ (cache-friendly, zero `new` overhead, instant cleanup!) and prune `Word Search II` branches by decrementing trie word counts.",
        "cpp_template": """// Fast Flat-Vector Pool Trie in C++17 (Zero Heap-Fragmentation!)
struct Trie {
    struct Node { int nxt[26]; bool end = false; Node() { fill(begin(nxt), end(nxt), -1); } };
    vector<Node> t{Node()};
    void insert(const string& s) {
        int u = 0;
        for (char c : s) {
            int k = c - 'a';
            if (t[u].nxt[k] == -1) { t[u].nxt[k] = (int)t.size(); t.emplace_back(); }
            u = t[u].nxt[k];
        }
        t[u].end = true;
    }
};""",
        "pitfalls": [
            "In `t[u].nxt[k] = t.size(); t.emplace_back();`, NEVER combine both on one line like `t[u].nxt[k] = (t.emplace_back(), ...)` because `emplace_back()` may reallocate `t` and invalidate `t[u]` reference!",
        ],
        "problems": [
            {"title": "Implement Trie (Prefix Tree)", "slug": "implement-trie-prefix-tree", "diff": "Medium", "mins": 15, "pattern": "26-Way Pool Trie", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(L) insert/search · O(total chars) space", "hint": "Practice the `vector<Node>` flat-pool implementation — it runs 4x faster than pointer `new Node()` tries in C++ OAs."},
            {"title": "Design Add and Search Words Data Structure", "slug": "design-add-and-search-words-data-structure", "diff": "Medium", "mins": 18, "pattern": "Trie + Wildcard `'.'` DFS", "companies": ["JPMC", "Meta", "Amazon"], "complexity": "O(L) exact / O(26^W * L) wildcard", "hint": "On `c != '.'` follow single child; on `'.'` loop `0..25` over non-empty children recursively."},
            {"title": "Replace Words", "slug": "replace-words", "diff": "Medium", "mins": 15, "pattern": "Shortest-Root Prefix Match", "companies": ["JPMC", "Uber"], "complexity": "O(|dict| + |sentence|) time", "hint": "Walk the trie for each word and stop at the *first* node marked `end == true`."},
            {"title": "Search Suggestions System", "slug": "search-suggestions-system", "diff": "Medium", "mins": 20, "pattern": "Sort + `lower_bound` Window (or Top-3 Trie)", "companies": ["JPMC", "Amazon"], "complexity": "O(N log N + |W| log N) time", "hint": "Sorting `products` once lets you find the top-3 prefix matches at each typed char via `lower_bound` (or shrinking `[L, R]` pointers)!"},
            {"title": "Word Search II", "slug": "word-search-ii", "diff": "Hard", "mins": 30, "pattern": "Trie-Guided Grid Backtracking", "companies": ["Morgan Stanley", "JPMC", "Microsoft", "Uber"], "complexity": "O(R * C * 3^L) pruned", "hint": "Store matched `word` on terminal trie nodes (clear it once found to dedup!) and prune leaf trie branches once harvested."},
        ],
    },
    {
        "day": 28,
        "phase": "Phase 5 · Binary Trees, BSTs & Tries",
        "title": "Bitwise Tries, Reversed-Suffix Tries & Trie-DP",
        "overview": "Maximize XOR in O(31) per query with a binary `{0, 1}` MSB-to-LSB trie, match stream suffixes with a reversed trie, and accelerate string segmentation DP with trie transitions.",
        "cpp_template": """// Binary MSB-to-LSB Trie for Maximum XOR in O(31 * N)
int maxXorQuery(int x) {
    int u = 0, ans = 0;
    for (int b = 30; b >= 0; --b) {
        int bit = (x >> b) & 1, want = bit ^ 1;
        if (trie[u][want] != -1) { ans |= (1 << b); u = trie[u][want]; }
        else u = trie[u][bit];
    }
    return ans;
}""",
        "pitfalls": [
            "Always iterate bits from **MSB (`30`) down to LSB (`0`)** in XOR tries — greedy high-bit choice dominates all lower bits combined (`2^b > 2^b - 1`).",
        ],
        "problems": [
            {"title": "Longest Common Prefix", "slug": "longest-common-prefix", "diff": "Easy", "mins": 10, "pattern": "Min/Max Lexicographical String Compare", "companies": ["JPMC", "Nomura"], "complexity": "O(S) time · O(1) space", "hint": "Or `minmax_element(strs.begin(), strs.end())` and compare only the lexicographically smallest and largest strings!"},
            {"title": "Implement Magic Dictionary", "slug": "implement-magic-dictionary", "diff": "Medium", "mins": 18, "pattern": "1-Mismatch Budget Trie DFS", "companies": ["Google", "Bloomberg"], "complexity": "O(26 * L) search", "hint": "`dfs(node, idx, usedEdit)`: allow `k != s[idx]-'a'` only when `!usedEdit`, and require `usedEdit == true && node.end` at `idx == L`."},
            {"title": "Extra Characters in a String", "slug": "extra-characters-in-a-string", "diff": "Medium", "mins": 20, "pattern": "Suffix DP + Trie Transition", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N^2) time · O(|dict|) space", "hint": "`dp[i] = 1 + dp[i+1]` (skip `s[i]`), then walk the trie from `s[i..n-1]` updating `dp[i] = min(dp[i], dp[j+1])` at every `end` node — O(N^2) instead of O(N^3)!"},
            {"title": "Maximum XOR of Two Numbers in an Array", "slug": "maximum-xor-of-two-numbers-in-an-array", "diff": "Medium", "mins": 25, "pattern": "31-Bit Binary Trie", "companies": ["Morgan Stanley", "Google", "DE Shaw"], "complexity": "O(31 * N) time · O(31 * N) space", "hint": "Insert all numbers bit `30..0` into a 2-child array trie, then greedily walk opposite bits `bit ^ 1` for each number."},
            {"title": "Stream of Characters", "slug": "stream-of-characters", "diff": "Hard", "mins": 25, "pattern": "Reversed-Word Suffix Trie", "companies": ["Google", "JPMC", "Amazon"], "complexity": "O(maxWordLen) per query", "hint": "Insert every dictionary word **reversed** into a trie! Keep the stream history and walk backward from the newest char up to `maxLen` steps."},
        ],
    },

    # ==================== PHASE 6: GRAPHS (DAYS 29-36; DAYS 29-30 HERE, 31-36 IN PART 2) ====================
    {
        "day": 29,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Grid Flood-Fill, Border-Inward DFS & Graph Cloning",
        "overview": "Flip boundary-reachability questions inside-out (start DFS/BFS from the borders instead of every interior cell!) and mark visited *upon enqueueing*.",
        "cpp_template": """// 4-Directional Grid Offset Array in C++17
static constexpr int dirs[5] = {0, 1, 0, -1, 0}; // (dirs[d], dirs[d+1])
for (int d = 0; d < 4; ++d) {
    int nr = r + dirs[d], nc = c + dirs[d + 1];
    if (nr >= 0 && nr < R && nc >= 0 && nc < C && grid[nr][nc] == '1') { ... }
}""",
        "pitfalls": [
            "Using `static constexpr int dirs[5] = {0, 1, 0, -1, 0};` gives all 4 `(dr, dc)` pairs as `(dirs[d], dirs[d+1])` cleanly in 1 line!",
            "In BFS, ALWAYS mark `vis[nr][nc] = true` **before** `q.push({nr, nc})`, never after popping (otherwise duplicates blow up the queue to O(R^2 * C^2) MLE/TLE!).",
        ],
        "problems": [
            {"title": "Number of Islands", "slug": "number-of-islands", "diff": "Medium", "mins": 12, "pattern": "In-Place Connected-Component Flood Fill", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(R * C) time · O(R * C) worst stack", "hint": "Sink visited `'1'`s to `'0'` as you traverse so no auxiliary `visited` matrix is needed."},
            {"title": "Max Area of Island", "slug": "max-area-of-island", "diff": "Medium", "mins": 12, "pattern": "Component-Size Accumulator DFS", "companies": ["JPMC", "Amazon"], "complexity": "O(R * C) time · O(R * C) stack", "hint": "`return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)` after sinking `grid[r][c] = 0`."},
            {"title": "Number of Provinces", "slug": "number-of-provinces", "diff": "Medium", "mins": 12, "pattern": "Adjacency-Matrix Component Count", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N^2) time · O(N) space", "hint": "Count unvisited cities `0..n-1`, marking each reachable component via DFS or DSU."},
            {"title": "Clone Graph", "slug": "clone-graph", "diff": "Medium", "mins": 15, "pattern": "Old-to-Clone Pointer HashMap DFS", "companies": ["Morgan Stanley", "JPMC", "Meta"], "complexity": "O(V + E) time · O(V) space", "hint": "Insert `mp[u] = new Node(u->val)` *before* recursing on `u->neighbors` so cycles terminate immediately."},
            {"title": "Surrounded Regions", "slug": "surrounded-regions", "diff": "Medium", "mins": 18, "pattern": "Border-Inward Escape DFS", "companies": ["JPMC", "Google"], "complexity": "O(R * C) time · O(R * C) stack", "hint": "Flood-fill `'O' -> 'S'` starting from the 4 outer borders; remaining interior `'O'`s flip to `'X'`, and `'S'` restores to `'O'`."},
            {"title": "Pacific Atlantic Water Flow", "slug": "pacific-atlantic-water-flow", "diff": "Medium", "mins": 20, "pattern": "Dual-Ocean Uphill Reverse BFS/DFS", "companies": ["Morgan Stanley", "JPMC", "Google"], "complexity": "O(R * C) time · O(R * C) space", "hint": "Walk *uphill* (`h[nr][nc] >= h[r][c]`) inward from Pacific borders and from Atlantic borders; return their intersection."},
        ],
    },
    {
        "day": 30,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Multi-Source BFS & Implicit State-Graph Shortest Paths",
        "overview": "Enqueue ALL source nodes at distance 0 simultaneously to compute multi-source nearest-distance fields in a single O(V + E) wave.",
        "cpp_template": """// Multi-Source BFS Wave Template
queue<pair<int, int>> q;
vector<vector<int>> dist(R, vector<int>(C, -1));
for (int r = 0; r < R; ++r)
    for (int c = 0; c < C; ++c)
        if (isSource(r, c)) { dist[r][c] = 0; q.push({r, c}); }
while (!q.empty()) {
    auto [r, c] = q.front(); q.pop();
    for (int d = 0; d < 4; ++d) {
        int nr = r + dirs[d], nc = c + dirs[d + 1];
        if (inBounds(nr, nc) && dist[nr][nc] == -1) {
            dist[nr][nc] = dist[r][c] + 1;
            q.push({nr, nc});
        }
    }
}""",
        "pitfalls": [
            "In `Word Ladder`, generate `26 * L` single-char mutations per popped word (`O(26 * L^2)`) rather than comparing all `N^2` word pairs (`O(N^2 * L)` TLE when `N = 5000`)!",
        ],
        "problems": [
            {"title": "Rotting Oranges", "slug": "rotting-oranges", "diff": "Medium", "mins": 15, "pattern": "Multi-Source Level BFS", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(R * C) time · O(R * C) space", "hint": "Count `fresh` oranges and push all initial rotten (`2`) cells at `t = 0`; return `fresh == 0 ? minutes : -1`."},
            {"title": "01 Matrix", "slug": "01-matrix", "diff": "Medium", "mins": 15, "pattern": "Multi-Source BFS from All Zeros", "companies": ["JPMC", "Google"], "complexity": "O(R * C) time · O(R * C) space", "hint": "Never start BFS from each `1`! Push every `0` into `q` with `dist = 0` and expand outward once."},
            {"title": "Shortest Path in Binary Matrix", "slug": "shortest-path-in-binary-matrix", "diff": "Medium", "mins": 15, "pattern": "8-Directional Unweighted BFS", "companies": ["Morgan Stanley", "Meta", "Amazon"], "complexity": "O(N^2) time · O(N^2) space", "hint": "Check `grid[0][0] == 1 || grid[n-1][n-1] == 1` upfront; path length counts *cells* (starts at `1`), expanding across all 8 neighbors."},
            {"title": "As Far from Land as Possible", "slug": "as-far-from-land-as-possible", "diff": "Medium", "mins": 15, "pattern": "Multi-Source Manhattan Wave", "companies": ["JPMC", "Amazon"], "complexity": "O(N^2) time · O(N^2) space", "hint": "Multi-source BFS from all `1`s; handle all-land or all-water (`q.empty() || q.size() == N*N`) returning `-1`."},
            {"title": "Open the Lock", "slug": "open-the-lock", "diff": "Medium", "mins": 20, "pattern": "Implicit 10^4 State-Space BFS", "companies": ["JPMC", "Google", "Uber"], "complexity": "O(10^4 * 8) time · O(10^4) space", "hint": "Represent 4 wheels as integers `0000..9999` (faster than strings!) with `bool dead[10000]`; check if `\"0000\"` itself is a deadend."},
            {"title": "Word Ladder", "slug": "word-ladder", "diff": "Hard", "mins": 25, "pattern": "Bidirectional BFS on Word Mutations", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs", "Amazon"], "complexity": "O(N * 26 * L^2) time · O(N * L) space", "hint": "Erase visited words from the `unordered_set<string> dict` immediately upon matching; bidirectional `beginSet`/`endSet` expansion is blazingly fast."},
        ],
    },
]
