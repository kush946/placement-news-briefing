# 60-Day C++17 DSA Deep Mastery Roadmap

**60 Days · 10 Progressive Phases · 333 Unique Curated LeetCode Problems**  
Engineered specifically for **JPMorgan Chase (JPMC)**, **Morgan Stanley**, **Nomura**, **Goldman Sachs**, **DE Shaw**, and Tier-1 SDE/Quant Online Assessments & Superdays.

---

## Phase Overview

| Days | Phase | Focus Areas |
| :--- | :--- | :--- |
| **Days 1–6** | Phase 1 | Arrays, Hashing, PrefixModulo, Two Pointers, Sliding Window, Monotonic Deque & Intervals |
| **Days 7–11** | Phase 2 | Binary Search, Parametric Search on Answer, Expression Stacks, Monotonic Stack & Greedy |
| **Days 12–16** | Phase 3 | Linked Lists, O(1) System DS Design (LRU/LFU), Financial Tick Streams & Bit Manipulation |
| **Days 17–21** | Phase 4 | Backtracking, Priority Queues, Regret Greedy & Timed Bank OA Milestone #1 |
| **Days 22–28** | Phase 5 | Binary Trees, LCA, Serialization, BST Iterators, Re-Rooting Tree DP & Prefix/Bitwise Tries |
| **Days 29–36** | Phase 6 | Graphs: Multi-Source BFS, Kahn's Topo Sort, DSU, Dijkstra, 0-1 BFS, FX Floyd-Warshall, MST & Bridges |
| **Days 37–46** | Phase 7 | Dynamic Programming: 1D, Kadane, 2D Grid, 0/1 & Unbounded Knapsack, String, LIS, Stock Machines, Interval & Bitmask |
| **Days 47–51** | Phase 8 | KMP & Rolling Hash, Fenwick Trees (BIT), Offline Sweep Line, Number Theory, Game Theory & Sampling |
| **Days 52–56** | Phase 9 | Company Specials: JPMC CodeVue/Superday, Morgan Stanley Low-Latency C++, Nomura Quant & Bulge-Bracket Classics |
| **Days 57–60** | Phase 10 | Full 120-Minute Mixed OA Simulations, Live Superday Communication & Hard Differentiators |

---

## Day-by-Day Complete Problem Schedule

### Phase 1 · Arrays, Hashing & Sliding Window

#### Day 1: Arrays, Hashing & Prefix-Sum Invariants *(~105 mins)*
1. **[Two Sum](https://leetcode.com/problems/two-sum/)** — `Easy` · *Complement Hash* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)** — `Easy` · *Running Minimum* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Goldman Sachs)
3. **[Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)** — `Medium` · *Prefix & Suffix Sweep* · `O(N) time · O(1) aux space` · (Morgan Stanley, JPMC, Amazon)
4. **[Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)** — `Medium` · *Prefix Sum + HashMap* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Nomura)
5. **[Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/)** — `Medium` · *Prefix Modulo Residue* · `O(N) time · O(min(N, K)) space` · (JPMC, Meta, DE Shaw)
6. **[Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)** — `Medium` · *HashSet Sequence Start* · `O(N) time · O(N) space` · (Morgan Stanley, Google, JPMC)

#### Day 2: Frequency Maps, Bucketing & In-Place Matrix Tricks *(~125 mins)*
1. **[Group Anagrams](https://leetcode.com/problems/group-anagrams/)** — `Medium` · *Canonical Key Hashing* · `O(N * L) time · O(N * L) space` · (JPMC, Goldman Sachs, Amazon)
2. **[Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)** — `Medium` · *Frequency Bucket Sort* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Amazon)
3. **[Valid Sudoku](https://leetcode.com/problems/valid-sudoku/)** — `Medium` · *Bitmask Row/Col/Box State* · `O(1) (81 cells) time · O(1) space` · (Morgan Stanley, Apple)
4. **[Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/)** — `Medium` · *In-Place Matrix Header Flags* · `O(R * C) time · O(1) space` · (Morgan Stanley, Microsoft)
5. **[Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)** — `Medium` · *4-Boundary Simulation* · `O(R * C) time · O(1) aux space` · (JPMC, Nomura, Microsoft)
6. **[First Missing Positive](https://leetcode.com/problems/first-missing-positive/)** — `Hard` · *Cyclic Index Placement* · `O(N) time · O(1) space` · (Morgan Stanley, DE Shaw, Amazon)

#### Day 3: Two Pointers — Converging, Deduping & Partitioning *(~97 mins)*
1. **[Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)** — `Easy` · *Opposite-End Pointers* · `O(N) time · O(1) space` · (JPMC, Meta)
2. **[Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)** — `Medium` · *Converging Pointers* · `O(N) time · O(1) space` · (JPMC, Amazon)
3. **[3Sum](https://leetcode.com/problems/3sum/)** — `Medium` · *Sort + Converging Two Pointers* · `O(N^2) time · O(1) aux space` · (JPMC, Morgan Stanley, Goldman Sachs)
4. **[Container With Most Water](https://leetcode.com/problems/container-with-most-water/)** — `Medium` · *Greedy Bottleneck Pointer* · `O(N) time · O(1) space` · (Goldman Sachs, JPMC, Amazon)
5. **[Sort Colors](https://leetcode.com/problems/sort-colors/)** — `Medium` · *3-Way Dutch National Flag* · `O(N) time · O(1) space` · (Morgan Stanley, Microsoft)
6. **[Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)** — `Hard` · *Two-Pointer Prefix/Suffix Max* · `O(N) time · O(1) space` · (Goldman Sachs, Morgan Stanley, JPMC)

#### Day 4: Fixed & Variable Sliding Window *(~115 mins)*
1. **[Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)** — `Medium` · *Last-Seen Index Window* · `O(N) time · O(1) (256 ASCII) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)** — `Medium` · *Max-Frequency Window* · `O(N) time · O(1) space` · (JPMC, Google)
3. **[Permutation in String](https://leetcode.com/problems/permutation-in-string/)** — `Medium` · *Fixed-Size Frequency Diff* · `O(N) time · O(1) space` · (Morgan Stanley, Microsoft)
4. **[Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)** — `Medium` · *Shrink-While-Valid Window* · `O(N) time · O(1) space` · (JPMC, Goldman Sachs)
5. **[Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/)** — `Medium` · *At-Most-K Zeros Window* · `O(N) time · O(1) space` · (JPMC, Meta)
6. **[Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)** — `Hard` · *Satisfied-Character Counter Window* · `O(|S| + |T|) time · O(1) space` · (Morgan Stanley, JPMC, Goldman Sachs)

#### Day 5: Exact-K Subarray Counting & Monotonic Deque Windows *(~115 mins)*
1. **[Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/)** — `Medium` · *At-Most-2 Distinct Window* · `O(N) time · O(1) space` · (Google, Amazon)
2. **[Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/)** — `Medium` · *AtMost(K) - AtMost(K-1)* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley)
3. **[Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/)** — `Hard` · *AtMost(K) - AtMost(K-1)* · `O(N) time · O(N) space` · (JPMC, Amazon, DE Shaw)
4. **[Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)** — `Hard` · *Monotonic Decreasing Deque* · `O(N) time · O(K) space` · (Morgan Stanley, JPMC, Nomura)
5. **[Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/)** — `Hard` · *Prefix Sum + Monotonic Increasing Deque* · `O(N) time · O(N) space` · (Goldman Sachs, DE Shaw, Nomura)

#### Day 6: Intervals, Sweep Line & Difference Arrays *(~110 mins)*
1. **[Merge Intervals](https://leetcode.com/problems/merge-intervals/)** — `Medium` · *Sort by Start + Extend End* · `O(N log N) time · O(N) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Insert Interval](https://leetcode.com/problems/insert-interval/)** — `Medium` · *3-Phase Linear Interval Scan* · `O(N) time · O(N) space` · (JPMC, Google)
3. **[Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)** — `Medium` · *Greedy Sort by End Time* · `O(N log N) time · O(1) aux space` · (JPMC, Morgan Stanley)
4. **[Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/)** — `Medium` · *Greedy Rightmost Endpoint* · `O(N log N) time · O(1) aux space` · (JPMC, Goldman Sachs)
5. **[Car Pooling](https://leetcode.com/problems/car-pooling/)** — `Medium` · *1D Difference Array* · `O(N + M) time · O(M) space` · (JPMC, Amazon)
6. **[Divide Intervals Into Minimum Number of Groups](https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/)** — `Medium` · *Sweep Line Peak Overlap (Meeting Rooms II)* · `O(N log N) time · O(N) space` · (Morgan Stanley, JPMC, DE Shaw)

### Phase 2 · Binary Search, Monotonic Stacks & Greedy

#### Day 7: Classical Binary Search & Rotated/Bitonic Arrays *(~88 mins)*
1. **[Binary Search](https://leetcode.com/problems/binary-search/)** — `Easy` · *Exact Lookup / lower_bound* · `O(log N) time · O(1) space` · (JPMC, Nomura)
2. **[Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)** — `Medium` · *Flattened 1D Index Binary Search* · `O(log(R * C)) time · O(1) space` · (Morgan Stanley, JPMC)
3. **[Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)** — `Medium` · *lower_bound & upper_bound* · `O(log N) time · O(1) space` · (Morgan Stanley, Meta)
4. **[Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)** — `Medium` · *Compare Mid Against Right Endpoint* · `O(log N) time · O(1) space` · (JPMC, Morgan Stanley, Goldman Sachs)
5. **[Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)** — `Medium` · *Sorted-Half Case Split* · `O(log N) time · O(1) space` · (Morgan Stanley, JPMC, Nomura)
6. **[Find Peak Element](https://leetcode.com/problems/find-peak-element/)** — `Medium` · *Local Slope Binary Search* · `O(log N) time · O(1) space` · (Google, JPMC)

#### Day 8: Binary Search on Answer (Parametric Search) *(~133 mins)*
1. **[Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)** — `Medium` · *Minimize Rate Binary Search* · `O(N log(maxPile)) time · O(1) space` · (JPMC, Goldman Sachs, Amazon)
2. **[Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)** — `Medium` · *Minimize Capacity Binary Search* · `O(N log(sumW)) time · O(1) space` · (JPMC, Morgan Stanley)
3. **[Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/)** — `Medium` · *Feasibility Threshold Search* · `O(N log(maxDay)) time · O(1) space` · (JPMC, Google)
4. **[Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/)** — `Medium` · *Maximize Minimum Distance (Aggressive Cows)* · `O(N log N + N log D) time · O(1) space` · (Morgan Stanley, DE Shaw, Amazon)
5. **[Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/)** — `Hard` · *Min-Max Partition Search* · `O(N log(sumA)) time · O(1) space` · (Google, JPMC, DE Shaw)
6. **[Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)** — `Hard` · *Binary Search on Partition Cut* · `O(log(min(M, N))) time · O(1) space` · (Goldman Sachs, Morgan Stanley, Google)

#### Day 9: Stacks, Nested State & Expression Parsers *(~112 mins)*
1. **[Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)** — `Easy` · *Matching Bracket Stack* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Min Stack](https://leetcode.com/problems/min-stack/)** — `Medium` · *Augmented Stack `(val, currentMin)`* · `O(1) per op · O(N) space` · (Morgan Stanley, JPMC, Bloomberg)
3. **[Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)** — `Medium` · *Postfix Operand Stack* · `O(N) time · O(N) space` · (Nomura, JPMC, Amazon)
4. **[Decode String](https://leetcode.com/problems/decode-string/)** — `Medium` · *Context-Saving Stack* · `O(|output|) time · O(|output|) space` · (Morgan Stanley, JPMC, Google)
5. **[Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/)** — `Medium` · *Last-Operator Deferred Sum Stack* · `O(N) time · O(N) (or O(1)) space` · (Morgan Stanley, Meta)
6. **[Basic Calculator](https://leetcode.com/problems/basic-calculator/)** — `Hard` · *Sign & Running-Result Stack* · `O(N) time · O(N) space` · (Morgan Stanley, Google, DE Shaw)

#### Day 10: Monotonic Stack — Next Greater & Subarray Contribution *(~118 mins)*
1. **[Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)** — `Medium` · *Monotonic Decreasing Stack* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/)** — `Medium` · *Circular Array `2*N` Sweep* · `O(N) time · O(N) space` · (JPMC, Amazon)
3. **[Online Stock Span](https://leetcode.com/problems/online-stock-span/)** — `Medium` · *Compressed `(price, span)` Stack* · `O(1) amortized · O(N) space` · (Morgan Stanley, Nomura, JPMC)
4. **[Remove K Digits](https://leetcode.com/problems/remove-k-digits/)** — `Medium` · *Lexicographically Monotonic Increasing Stack* · `O(N) time · O(N) space` · (JPMC, Goldman Sachs, Microsoft)
5. **[Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/)** — `Medium` · *Element Contribution (`L * R * val`)* · `O(N) time · O(N) space` · (JPMC, Amazon, DE Shaw)
6. **[Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)** — `Hard` · *Monotonic Increasing Boundary Stack* · `O(N) time · O(N) space` · (Morgan Stanley, Goldman Sachs, Google)

#### Day 11: Greedy Invariants & Custom C++ Comparator Sorting *(~91 mins)*
1. **[Jump Game](https://leetcode.com/problems/jump-game/)** — `Medium` · *Farthest Reachable Frontier* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Jump Game II](https://leetcode.com/problems/jump-game-ii/)** — `Medium` · *Implicit 1D BFS Layer Greedy* · `O(N) time · O(1) space` · (JPMC, Goldman Sachs, Amazon)
3. **[Gas Station](https://leetcode.com/problems/gas-station/)** — `Medium` · *Prefix Minimum Reset Greedy* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Google)
4. **[Largest Number](https://leetcode.com/problems/largest-number/)** — `Medium` · *Exchange-Argument String Comparator* · `O(N log N * K) time · O(N * K) space` · (JPMC, Goldman Sachs)
5. **[Candy](https://leetcode.com/problems/candy/)** — `Hard` · *Two-Pass Left & Right Slope Greedy* · `O(N) time · O(N) space` · (Morgan Stanley, Goldman Sachs, Amazon)

### Phase 3 · Linked Lists, C++ Data Structure Design & Bitwise

#### Day 12: Linked List Reversal, Floyd's Cycle & K-Group Surgery *(~108 mins)*
1. **[Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)** — `Easy` · *3-Pointer Iterative Reversal* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/)** — `Medium` · *Floyd's Tortoise & Hare Entry Point* · `O(N) time · O(1) space` · (Morgan Stanley, JPMC)
3. **[Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)** — `Medium` · *N-Gap Two Pointers + Dummy* · `O(N) time · O(1) space` · (JPMC, Amazon)
4. **[Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/)** — `Easy` · *Midpoint + Reverse Second Half* · `O(N) time · O(1) space` · (Morgan Stanley, Amazon)
5. **[Reorder List](https://leetcode.com/problems/reorder-list/)** — `Medium` · *Split + Reverse + Zipper Merge* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley)
6. **[Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/)** — `Hard` · *K-Ahead Scout + Group Rewire* · `O(N) time · O(1) space` · (Morgan Stanley, JPMC, Microsoft)

#### Day 13: Linked List Merging, Cloning & Divide-and-Conquer *(~92 mins)*
1. **[Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)** — `Easy` · *Dummy Tail Stitch* · `O(M + N) time · O(1) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)** — `Medium` · *Digit-by-Digit Carry Loop* · `O(max(M, N)) time · O(1) aux space` · (JPMC, Morgan Stanley, Goldman Sachs)
3. **[Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/)** — `Medium` · *Interleaved Node Weaving* · `O(N) time · O(1) aux space` · (Morgan Stanley, JPMC, Amazon)
4. **[Sort List](https://leetcode.com/problems/sort-list/)** — `Medium` · *Linked List Merge Sort* · `O(N log N) time · O(log N) (or O(1) bottom-up) space` · (Morgan Stanley, Microsoft)
5. **[Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)** — `Hard` · *Min-Heap K-Way Merge* · `O(N log K) time · O(K) space` · (JPMC, Morgan Stanley, Nomura)

#### Day 14: O(1) Data Structure Design in C++ (LRU, LFU, RandomizedSet) *(~125 mins)*
1. **[LRU Cache](https://leetcode.com/problems/lru-cache/)** — `Medium` · *HashMap + Doubly Linked List (`std::list::splice`)* · `O(1) get/put · O(C) space` · (Morgan Stanley, JPMC, Nomura)
2. **[Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/)** — `Medium` · *Vector + Value-to-Index HashMap* · `O(1) avg all ops · O(N) space` · (JPMC, Morgan Stanley, Bloomberg)
3. **[Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/)** — `Medium` · *HashMap of Sorted `(timestamp, val)` Vectors* · `O(1) set · O(log N) get` · (JPMC, Morgan Stanley, Google)
4. **[Design Twitter](https://leetcode.com/problems/design-twitter/)** — `Medium` · *K-Way Reverse-Chronological Heap Merge* · `O(F log F) getNewsFeed` · (Morgan Stanley, Amazon)
5. **[LFU Cache](https://leetcode.com/problems/lfu-cache/)** — `Hard` · *Freq-to-DLL Buckets + `minFreq` Pointer* · `O(1) get/put · O(C) space` · (Morgan Stanley, Goldman Sachs, Amazon)

#### Day 15: Financial Stream, Tick-Data & Versioned Structures *(~92 mins)*
1. **[Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/)** — `Easy` · *Sliding Timestamp Queue* · `O(1) amortized · O(W) space` · (JPMC, Bloomberg)
2. **[Design Browser History](https://leetcode.com/problems/design-browser-history/)** — `Medium` · *Dynamic Vector + `curr` & `end` Bounds* · `O(1) all ops · O(N) space` · (Morgan Stanley, Bloomberg)
3. **[Snapshot Array](https://leetcode.com/problems/snapshot-array/)** — `Medium` · *Per-Slot `(snap_id, val)` Binary Search* · `O(1) set/snap · O(log S) get` · (Google, Morgan Stanley, Goldman Sachs)
4. **[Stock Price Fluctuation](https://leetcode.com/problems/stock-price-fluctuation/)** — `Medium` · *HashMap + `multiset` / Lazy Heaps* · `O(log N) update · O(1) queries` · (Nomura, Morgan Stanley, JPMC)
5. **[Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)** — `Hard` · *Balanced Max-Heap + Min-Heap* · `O(log N) add · O(1) median` · (Morgan Stanley, JPMC, Nomura)

#### Day 16: Bit Manipulation, XOR Invariants & Fast Exponentiation *(~81 mins)*
1. **[Single Number](https://leetcode.com/problems/single-number/)** — `Easy` · *XOR Cancellation (`a ^ a = 0`)* · `O(N) time · O(1) space` · (JPMC, Nomura)
2. **[Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/)** — `Easy` · *Brian Kernighan `n &= (n - 1)`* · `O(popcount) time · O(1) space` · (JPMC, Qualcomm)
3. **[Counting Bits](https://leetcode.com/problems/counting-bits/)** — `Easy` · *Bitwise DP `dp[i] = dp[i >> 1] + (i & 1)`* · `O(N) time · O(N) space` · (JPMC, Goldman Sachs)
4. **[Single Number III](https://leetcode.com/problems/single-number-iii/)** — `Medium` · *Differentiating Bit Partition* · `O(N) time · O(1) space` · (Morgan Stanley, DE Shaw)
5. **[Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/)** — `Medium` · *Common Binary Prefix* · `O(log M) time · O(1) space` · (JPMC, Amazon)
6. **[Pow(x, n)](https://leetcode.com/problems/powx-n/)** — `Medium` · *Binary Exponentiation* · `O(log |N|) time · O(1) space` · (Morgan Stanley, JPMC, Goldman Sachs)

### Phase 4 · Backtracking & Priority Queues

#### Day 17: Backtracking — Subsets, Combinations & Permutations *(~93 mins)*
1. **[Subsets](https://leetcode.com/problems/subsets/)** — `Medium` · *Include/Exclude or For-Loop DFS* · `O(N * 2^N) time · O(N) stack` · (JPMC, Amazon)
2. **[Subsets II](https://leetcode.com/problems/subsets-ii/)** — `Medium` · *Sort + Sibling Dedup DFS* · `O(N * 2^N) time · O(N) stack` · (Morgan Stanley, Bloomberg)
3. **[Combinations](https://leetcode.com/problems/combinations/)** — `Medium` · *Remaining-Count Pruned DFS* · `O(K * C(N, K)) time · O(K) stack` · (Google, Amazon)
4. **[Combination Sum](https://leetcode.com/problems/combination-sum/)** — `Medium` · *Unbounded Pick (`recurse(i)`)* · `O(N^(T/M)) time · O(T/M) stack` · (JPMC, Morgan Stanley, Airbnb)
5. **[Combination Sum II](https://leetcode.com/problems/combination-sum-ii/)** — `Medium` · *Single-Use + Sibling Dedup* · `O(2^N) time · O(N) stack` · (JPMC, Goldman Sachs)
6. **[Permutations](https://leetcode.com/problems/permutations/)** — `Medium` · *In-Place Swap Backtracking* · `O(N * N!) time · O(N) stack` · (Morgan Stanley, JPMC, Microsoft)

#### Day 18: Constraint Satisfaction, String Partitioning & Grid Search *(~99 mins)*
1. **[Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)** — `Medium` · *Multi-Way Digit Mapping DFS* · `O(N * 4^N) time · O(N) stack` · (JPMC, Morgan Stanley, Amazon)
2. **[Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)** — `Medium` · *Catalan Prefix-Validity Pruning* · `O(4^N / sqrt(N)) time · O(N) stack` · (JPMC, Morgan Stanley, Goldman Sachs)
3. **[Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/)** — `Medium` · *Precomputed `isPal[i][j]` + DFS* · `O(N * 2^N) time · O(N^2) space` · (JPMC, Google)
4. **[Word Search](https://leetcode.com/problems/word-search/)** — `Medium` · *In-Place Grid Backtracking* · `O(R * C * 3^L) time · O(L) stack` · (Morgan Stanley, JPMC, Bloomberg)
5. **[N-Queens](https://leetcode.com/problems/n-queens/)** — `Hard` · *Row-by-Row Bitmask Backtracking* · `O(N!) time · O(N^2) board space` · (Morgan Stanley, Amazon, DE Shaw)

#### Day 19: Heaps (`std::priority_queue`), Top-K & Regret Greedy *(~102 mins)*
1. **[Last Stone Weight](https://leetcode.com/problems/last-stone-weight/)** — `Easy` · *Max-Heap Simulation* · `O(N log N) time · O(N) space` · (JPMC, Visa)
2. **[Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)** — `Medium` · *Size-K Min-Heap / `nth_element`* · `O(N log K) heap / O(N) avg Quickselect` · (JPMC, Morgan Stanley, Nomura)
3. **[K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)** — `Medium` · *Size-K Max-Heap* · `O(N log K) time · O(K) space` · (JPMC, Amazon, Meta)
4. **[Reorganize String](https://leetcode.com/problems/reorganize-string/)** — `Medium` · *Greedy Most-Frequent Interleaving* · `O(N log 26) time · O(1) aux space` · (JPMC, Goldman Sachs, Amazon)
5. **[Task Scheduler](https://leetcode.com/problems/task-scheduler/)** — `Medium` · *Cooldown Queue + Max-Heap / Idle Frame Formula* · `O(N) math / O(T log 26) sim` · (JPMC, Morgan Stanley, Google)
6. **[Furthest Building You Can Reach](https://leetcode.com/problems/furthest-building-you-can-reach/)** — `Medium` · *Regret Greedy Min-Heap* · `O(N log L) time · O(L) space` · (JPMC, Morgan Stanley, Google)

#### Day 20: Dual-Heap Greedy, K-Way Frontier & Event Scheduling *(~116 mins)*
1. **[Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/)** — `Medium` · *Virtual Matrix K-Way Min-Heap* · `O(K log(min(K, M))) time · O(min(K, M)) space` · (Morgan Stanley, JPMC, LinkedIn)
2. **[Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)** — `Medium` · *Value Binary Search + Staircase Count (or K-Way Heap)* · `O(N log(max - min)) time · O(1) space` · (JPMC, Amazon, Google)
3. **[Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/)** — `Medium` · *Event Clock + `(procTime, origIdx)` Min-Heap* · `O(N log N) time · O(N) space` · (Morgan Stanley, JPMC, Google)
4. **[IPO](https://leetcode.com/problems/ipo/)** — `Hard` · *Sort by Capital + Profit Max-Heap* · `O(N log N) time · O(N) space` · (JPMC, Morgan Stanley, Nomura)
5. **[Smallest Range Covering Elements from K Lists](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/)** — `Hard` · *Min-Heap + Tracked Current Max* · `O(N log K) time · O(K) space` · (Google, DE Shaw, Amazon)

#### Day 21: Milestone 1 — Timed Bank OA Simulation (Phases 1–4) *(~119 mins)*
1. **[Next Permutation](https://leetcode.com/problems/next-permutation/)** — `Medium` · *Rightmost Dip + Successor Swap + Suffix Reverse* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Goldman Sachs)
2. **[Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/)** — `Medium` · *Normalized Modulo Frequency Array* · `O(N + K) time · O(K) space` · (JPMC, Morgan Stanley, Twilio)
3. **[Asteroid Collision](https://leetcode.com/problems/asteroid-collision/)** — `Medium` · *Directional Collision Stack* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Goldman Sachs)
4. **[Minimum Time to Complete Trips](https://leetcode.com/problems/minimum-time-to-complete-trips/)** — `Medium` · *Parametric Binary Search* · `O(N log(minT * totalTrips)) time · O(1) space` · (JPMC, Uber, Google)
5. **[Maximum Frequency Stack](https://leetcode.com/problems/maximum-frequency-stack/)** — `Hard` · *Frequency-Bucketed Stacks (`group[freq]`)* · `O(1) push/pop · O(N) space` · (Morgan Stanley, Amazon)
6. **[Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii/)** — `Hard` · *Dual Min-Heaps (`freeRooms` & `busyRooms`)* · `O(M log N + M log M) time · O(N) space` · (Morgan Stanley, Google, JPMC)

### Phase 5 · Binary Trees, BSTs & Tries

#### Day 22: Binary Tree Postorder DFS — Height, Balance & Max Path *(~80 mins)*
1. **[Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)** — `Easy` · *Base Postorder Height* · `O(N) time · O(H) stack` · (JPMC, Nomura)
2. **[Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)** — `Easy` · *Recursive Pointer Swap* · `O(N) time · O(H) stack` · (JPMC, Google)
3. **[Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/)** — `Easy` · *Bottom-Up `-1` Sentinel Height* · `O(N) time · O(H) stack` · (Morgan Stanley, Amazon)
4. **[Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)** — `Easy` · *Postorder `L + R` Edge Count* · `O(N) time · O(H) stack` · (JPMC, Morgan Stanley, Meta)
5. **[Path Sum II](https://leetcode.com/problems/path-sum-ii/)** — `Medium` · *Root-to-Leaf Backtracking* · `O(N^2) worst-case copy · O(H) stack` · (JPMC, Morgan Stanley)
6. **[Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/)** — `Hard` · *Clamped Postorder Gain* · `O(N) time · O(H) stack` · (Morgan Stanley, JPMC, Nomura)

#### Day 23: Binary Tree BFS, Coordinate Views & Parent-Graph BFS *(~103 mins)*
1. **[Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)** — `Medium` · *Level-Size Snapshot BFS* · `O(N) time · O(W) space` · (JPMC, Morgan Stanley)
2. **[Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)** — `Medium` · *Direct Index-Write Level BFS* · `O(N) time · O(W) space` · (Morgan Stanley, JPMC, Amazon)
3. **[Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/)** — `Medium` · *Right-First DFS or Level-End BFS* · `O(N) time · O(H) space` · (JPMC, Meta, Morgan Stanley)
4. **[Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/)** — `Medium` · *Normalized Heap-Index BFS* · `O(N) time · O(W) space` · (Morgan Stanley, Amazon, Google)
5. **[All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/)** — `Medium` · *Parent Pointer Map + Undirected BFS* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Meta)
6. **[Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/)** — `Hard` · *Coordinate `(col, row, val)` Sort* · `O(N log N) time · O(N) space` · (Morgan Stanley, JPMC, Meta)

#### Day 24: LCA, Traversal Reconstruction & Tree Serialization *(~96 mins)*
1. **[Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)** — `Medium` · *Postorder Bubble-Up LCA* · `O(N) time · O(H) stack` · (JPMC, Morgan Stanley, Nomura)
2. **[Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)** — `Medium` · *Inorder Index Map + Preorder Cursor* · `O(N) time · O(N) space` · (Morgan Stanley, JPMC, Amazon)
3. **[Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/)** — `Medium` · *Morris Threading (O(1) Space)* · `O(N) time · O(1) space` · (Morgan Stanley, Microsoft)
4. **[Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/)** — `Easy` · *Left-Spine vs Right-Spine `O((log N)^2)`* · `O((log N)^2) time · O(log N) stack` · (Google, Amazon)
5. **[Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)** — `Hard` · *Preorder Stream with `#` Null Markers* · `O(N) time · O(N) space` · (Morgan Stanley, JPMC, Google)

#### Day 25: Binary Search Trees (BSTs) — Range Invariants & Inorder State *(~100 mins)*
1. **[Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)** — `Medium` · *Iterative BST Split Walk* · `O(H) time · O(1) space` · (JPMC, Morgan Stanley)
2. **[Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)** — `Medium` · *Strict `(minNode, maxNode)` Bounds* · `O(N) time · O(H) stack` · (JPMC, Morgan Stanley, Nomura)
3. **[Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)** — `Medium` · *Early-Exit Iterative Inorder* · `O(H + K) time · O(H) space` · (Morgan Stanley, JPMC, Uber)
4. **[Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/)** — `Medium` · *Inorder Successor Splice* · `O(H) time · O(H) stack` · (Morgan Stanley, Amazon)
5. **[Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/)** — `Medium` · *Lazy Left-Spine Stack* · `O(1) amortized next() · O(H) space` · (Morgan Stanley, Meta, Google)
6. **[Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/)** — `Medium` · *Inorder Inversion Pair Detection* · `O(N) time · O(H) (or O(1) Morris) space` · (Morgan Stanley, Amazon, Microsoft)

#### Day 26: Tree DP, Prefix Sums on Trees & Re-Rooting *(~111 mins)*
1. **[Path Sum III](https://leetcode.com/problems/path-sum-iii/)** — `Medium` · *Root-to-Node Prefix Sum + Backtrack* · `O(N) time · O(N) space` · (JPMC, Morgan Stanley, Amazon)
2. **[House Robber III](https://leetcode.com/problems/house-robber-iii/)** — `Medium` · *2-State Subtree DP `{skip, rob}`* · `O(N) time · O(H) stack` · (Morgan Stanley, Google)
3. **[Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/)** — `Medium` · *Directional State DFS `(u, goLeft, len)`* · `O(N) time · O(H) stack` · (JPMC, Amazon)
4. **[Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/)** — `Hard` · *3-State Greedy Postorder (`NEEDS`, `HAS_CAM`, `COVERED`)* · `O(N) time · O(H) stack` · (Morgan Stanley, Google, Amazon)
5. **[Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/)** — `Hard` · *2-Pass Re-Rooting Tree DP* · `O(N) time · O(N) space` · (Google, DE Shaw, Morgan Stanley)

#### Day 27: Prefix Trees (Tries) & Multi-Word Grid Pruning *(~98 mins)*
1. **[Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)** — `Medium` · *26-Way Pool Trie* · `O(L) insert/search · O(total chars) space` · (JPMC, Morgan Stanley, Google)
2. **[Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)** — `Medium` · *Trie + Wildcard `'.'` DFS* · `O(L) exact / O(26^W * L) wildcard` · (JPMC, Meta, Amazon)
3. **[Replace Words](https://leetcode.com/problems/replace-words/)** — `Medium` · *Shortest-Root Prefix Match* · `O(|dict| + |sentence|) time` · (JPMC, Uber)
4. **[Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/)** — `Medium` · *Sort + `lower_bound` Window (or Top-3 Trie)* · `O(N log N + |W| log N) time` · (JPMC, Amazon)
5. **[Word Search II](https://leetcode.com/problems/word-search-ii/)** — `Hard` · *Trie-Guided Grid Backtracking* · `O(R * C * 3^L) pruned` · (Morgan Stanley, JPMC, Microsoft)

#### Day 28: Bitwise Tries, Reversed-Suffix Tries & Trie-DP *(~98 mins)*
1. **[Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)** — `Easy` · *Min/Max Lexicographical String Compare* · `O(S) time · O(1) space` · (JPMC, Nomura)
2. **[Implement Magic Dictionary](https://leetcode.com/problems/implement-magic-dictionary/)** — `Medium` · *1-Mismatch Budget Trie DFS* · `O(26 * L) search` · (Google, Bloomberg)
3. **[Extra Characters in a String](https://leetcode.com/problems/extra-characters-in-a-string/)** — `Medium` · *Suffix DP + Trie Transition* · `O(N^2) time · O(|dict|) space` · (JPMC, Morgan Stanley, Amazon)
4. **[Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/)** — `Medium` · *31-Bit Binary Trie* · `O(31 * N) time · O(31 * N) space` · (Morgan Stanley, Google, DE Shaw)
5. **[Stream of Characters](https://leetcode.com/problems/stream-of-characters/)** — `Hard` · *Reversed-Word Suffix Trie* · `O(maxWordLen) per query` · (Google, JPMC, Amazon)

### Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU

#### Day 29: Grid Flood-Fill, Border-Inward DFS & Graph Cloning *(~89 mins)*
1. **[Number of Islands](https://leetcode.com/problems/number-of-islands/)** — `Medium` · *In-Place Connected-Component Flood Fill* · `O(R * C) time · O(R * C) worst stack` · (JPMC, Morgan Stanley, Nomura)
2. **[Max Area of Island](https://leetcode.com/problems/max-area-of-island/)** — `Medium` · *Component-Size Accumulator DFS* · `O(R * C) time · O(R * C) stack` · (JPMC, Amazon)
3. **[Number of Provinces](https://leetcode.com/problems/number-of-provinces/)** — `Medium` · *Adjacency-Matrix Component Count* · `O(N^2) time · O(N) space` · (JPMC, Goldman Sachs)
4. **[Clone Graph](https://leetcode.com/problems/clone-graph/)** — `Medium` · *Old-to-Clone Pointer HashMap DFS* · `O(V + E) time · O(V) space` · (Morgan Stanley, JPMC, Meta)
5. **[Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)** — `Medium` · *Border-Inward Escape DFS* · `O(R * C) time · O(R * C) stack` · (JPMC, Google)
6. **[Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/)** — `Medium` · *Dual-Ocean Uphill Reverse BFS/DFS* · `O(R * C) time · O(R * C) space` · (Morgan Stanley, JPMC, Google)

#### Day 30: Multi-Source BFS & Implicit State-Graph Shortest Paths *(~105 mins)*
1. **[Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)** — `Medium` · *Multi-Source Level BFS* · `O(R * C) time · O(R * C) space` · (JPMC, Morgan Stanley, Amazon)
2. **[01 Matrix](https://leetcode.com/problems/01-matrix/)** — `Medium` · *Multi-Source BFS from All Zeros* · `O(R * C) time · O(R * C) space` · (JPMC, Google)
3. **[Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/)** — `Medium` · *8-Directional Unweighted BFS* · `O(N^2) time · O(N^2) space` · (Morgan Stanley, Meta, Amazon)
4. **[As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/)** — `Medium` · *Multi-Source Manhattan Wave* · `O(N^2) time · O(N^2) space` · (JPMC, Amazon)
5. **[Open the Lock](https://leetcode.com/problems/open-the-lock/)** — `Medium` · *Implicit 10^4 State-Space BFS* · `O(10^4 * 8) time · O(10^4) space` · (JPMC, Google, Uber)
6. **[Word Ladder](https://leetcode.com/problems/word-ladder/)** — `Hard` · *Bidirectional BFS on Word Mutations* · `O(N * 26 * L^2) time · O(N * L) space` · (JPMC, Morgan Stanley, Goldman Sachs)

#### Day 31: Directed Cycle Detection, Topological Sort & DAG DP *(~120 mins)*
1. **[Course Schedule](https://leetcode.com/problems/course-schedule/)** — `Medium` · *Kahn's Cycle Check / 3-Color DFS* · `O(V + E) time · O(V + E) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)** — `Medium` · *Topological Ordering* · `O(V + E) time · O(V + E) space` · (JPMC, Morgan Stanley, Nomura)
3. **[Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/)** — `Medium` · *Reverse-Graph Kahn's Topo Sort* · `O(V + E) time · O(V + E) space` · (JPMC, Google, Bloomberg)
4. **[Loud and Rich](https://leetcode.com/problems/loud-and-rich/)** — `Medium` · *DAG Minimum Propagation* · `O(V + E) time · O(V + E) space` · (Google, Amazon)
5. **[Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/)** — `Hard` · *Critical-Path DAG DP* · `O(V + E) time · O(V + E) space` · (Morgan Stanley, Google, Uber)
6. **[Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/)** — `Hard` · *Two-Level Hierarchical Topo Sort* · `O(V + E) time · O(V + E) space` · (Google, DE Shaw)

#### Day 32: Disjoint Set Union (DSU / Union-Find) *(~112 mins)*
1. **[Redundant Connection](https://leetcode.com/problems/redundant-connection/)** — `Medium` · *First Cycle-Closing Edge in DSU* · `O(N * alpha(N)) time · O(N) space` · (JPMC, Amazon)
2. **[Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/)** — `Medium` · *Component Count (`comps - 1`)* · `O((V + E) * alpha(V)) time · O(V) space` · (JPMC, Akuna Capital)
3. **[Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/)** — `Medium` · *2-Pass Equivalence Class Check* · `O(N) time · O(1) (26 letters) space` · (JPMC, Goldman Sachs)
4. **[Accounts Merge](https://leetcode.com/problems/accounts-merge/)** — `Medium` · *Email-to-Account DSU Grouping* · `O(M log M) time · O(M) space` · (Morgan Stanley, JPMC, Meta)
5. **[Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/)** — `Medium` · *Row-Column Bipartite DSU* · `O(N * alpha(K)) time · O(K) space` · (Google, DE Shaw)
6. **[Largest Component Size by Common Factor](https://leetcode.com/problems/largest-component-size-by-common-factor/)** — `Hard` · *Factor-Node DSU (`d` and `x / d`)* · `O(N * sqrt(maxA)) time · O(maxA) space` · (Morgan Stanley, Google, DE Shaw)

#### Day 33: Dijkstra, Bottleneck Minimax Paths & 0-1 Deque BFS *(~114 mins)*
1. **[Network Delay Time](https://leetcode.com/problems/network-delay-time/)** — `Medium` · *Single-Source Dijkstra* · `O(E log V) time · O(V + E) space` · (JPMC, Morgan Stanley, Google)
2. **[Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/)** — `Medium` · *Max-Heap Multiplicative Dijkstra* · `O(E log V) time · O(V + E) space` · (JPMC, Google)
3. **[Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/)** — `Medium` · *Minimax Bottleneck Dijkstra* · `O(R * C log(R * C)) time · O(R * C) space` · (JPMC, Morgan Stanley, Google)
4. **[Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/)** — `Medium` · *K+1 Round Bellman-Ford* · `O(K * E) time · O(V) space` · (JPMC, Morgan Stanley, Nomura)
5. **[Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/)** — `Hard` · *Minimax Grid Dijkstra* · `O(N^2 log N) time · O(N^2) space` · (Google, DE Shaw)
6. **[Minimum Obstacle Removal to Reach Corner](https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner/)** — `Hard` · *0-1 Deque BFS* · `O(R * C) time · O(R * C) space` · (Google, Morgan Stanley, Amazon)

#### Day 34: Floyd-Warshall, FX Ratio Graphs & Bitmask BFS *(~111 mins)*
1. **[Evaluate Division](https://leetcode.com/problems/evaluate-division/)** — `Medium` · *Weighted FX-Ratio Graph (`a/b = k`, `b/a = 1/k`)* · `O(Q * (V + E)) (or O(alpha) Weighted DSU)` · (JPMC, Nomura, Morgan Stanley)
2. **[Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)** — `Medium` · *Floyd-Warshall All-Pairs (`N <= 100`)* · `O(N^3) time · O(N^2) space` · (JPMC, Amazon)
3. **[Minimum Cost to Convert String I](https://leetcode.com/problems/minimum-cost-to-convert-string-i/)** — `Medium` · *26x26 Alphabet Floyd-Warshall* · `O(26^3 + |S|) time · O(26^2) space` · (Google, Morgan Stanley, Amazon)
4. **[Bus Routes](https://leetcode.com/problems/bus-routes/)** — `Hard` · *Stop-to-Route Hypergraph BFS* · `O(sum |route_i|) time` · (JPMC, Uber, Google)
5. **[Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/)** — `Hard` · *Multi-Source `(u, visitedMask)` BFS* · `O(N * 2^N * deg) time · O(N * 2^N) space` · (Google, DE Shaw, Morgan Stanley)

#### Day 35: Minimum Spanning Trees (Kruskal & Prim), Bipartiteness & Bridges *(~105 mins)*
1. **[Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/)** — `Medium` · *2-Color BFS/DFS across All Components* · `O(V + E) time · O(V) space` · (JPMC, Morgan Stanley, Meta)
2. **[Possible Bipartition](https://leetcode.com/problems/possible-bipartition/)** — `Medium` · *Odd-Cycle Bipartite Check* · `O(V + E) time · O(V + E) space` · (JPMC, Microsoft)
3. **[Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/)** — `Medium` · *Dense `O(N^2)` Prim's MST* · `O(N^2) time · O(N) space` · (JPMC, Morgan Stanley, Amazon)
4. **[Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/)** — `Hard` · *Tarjan's Bridge-Finding (`low[v] > tin[u]`)* · `O(V + E) time · O(V + E) space` · (Amazon, Morgan Stanley, DE Shaw)
5. **[Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/)** — `Hard` · *Kruskal Exclusion vs Forced-Inclusion Test* · `O(E^2 * alpha(V)) time` · (Google, DE Shaw)

#### Day 36: Eulerian Paths (Hierholzer's) & Budgeted Grid BFS *(~103 mins)*
1. **[Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation/)** — `Medium` · *Unweighted Mutation BFS* · `O(N * 8 * 4) time · O(N) space` · (JPMC, Twitter)
2. **[Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/)** — `Medium` · *Boustrophedon Coordinate Map + BFS* · `O(N^2) time · O(N^2) space` · (JPMC, Goldman Sachs, Amazon)
3. **[Detonate the Maximum Bombs](https://leetcode.com/problems/detonate-the-maximum-bombs/)** — `Medium` · *Directed Asymmetric Reachability Graph* · `O(N^3 / 64 bitset or N*(N+E)) time` · (Google, Morgan Stanley)
4. **[Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/)** — `Hard` · *Hierholzer's Postorder Eulerian Trail* · `O(E log E) time · O(E) space` · (JPMC, Goldman Sachs, Uber)
5. **[Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/)** — `Hard` · *Dominance-Pruned `(r, c, remK)` BFS* · `O(R * C * K) time · O(R * C) space` · (Google, Morgan Stanley, JPMC)

### Phase 7 · Dynamic Programming Mastery

#### Day 37: 1D DP Foundations — Recurrences & Rolling Space Optimization *(~81 mins)*
1. **[Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)** — `Easy` · *Fibonacci Rolling Scalar DP* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/)** — `Easy` · *2-Step Min-Cost Recurrence* · `O(N) time · O(1) space` · (JPMC, Amazon)
3. **[House Robber](https://leetcode.com/problems/house-robber/)** — `Medium` · *Non-Adjacent Take/Skip DP* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Goldman Sachs)
4. **[House Robber II](https://leetcode.com/problems/house-robber-ii/)** — `Medium` · *Circular Ring -> Two Linear Slices* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Google)
5. **[Decode Ways](https://leetcode.com/problems/decode-ways/)** — `Medium` · *1-Char & 2-Char Transition DP* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Goldman Sachs)
6. **[Perfect Squares](https://leetcode.com/problems/perfect-squares/)** — `Medium` · *Square-Jump Coin-Style 1D DP* · `O(N * sqrt(N)) time · O(N) space` · (Goldman Sachs, Google)

#### Day 38: Kadane's Variants, Sign-Flipping Products & Jump-Ahead DP *(~91 mins)*
1. **[Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)** — `Medium` · *Kadane's DP* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)** — `Medium` · *Dual Extremum `(curMax, curMin)` DP* · `O(N) time · O(1) space` · (Morgan Stanley, JPMC, LinkedIn)
3. **[Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/)** — `Medium` · *Complement Min-Subarray Kadane* · `O(N) time · O(1) space` · (JPMC, Amazon, DE Shaw)
4. **[Best Sightseeing Pair](https://leetcode.com/problems/best-sightseeing-pair/)** — `Medium` · *Algebraic Split `(v[i] + i) + (v[j] - j)`* · `O(N) time · O(1) space` · (JPMC, Goldman Sachs)
5. **[Delete and Earn](https://leetcode.com/problems/delete-and-earn/)** — `Medium` · *Value-Bucketed House Robber* · `O(N + maxV) time · O(maxV) space` · (JPMC, Goldman Sachs, Amazon)
6. **[Solving Questions With Brainpower](https://leetcode.com/problems/solving-questions-with-brainpower/)** — `Medium` · *Right-to-Left Jump-Ahead 1D DP* · `O(N) time · O(N) space` · (JPMC, Amazon)

#### Day 39: 2D Grid DP & Reverse-Constraint Health DP *(~89 mins)*
1. **[Unique Paths](https://leetcode.com/problems/unique-paths/)** — `Medium` · *1D-Rolled Grid Path Counting* · `O(M * N) time · O(N) space` · (JPMC, Morgan Stanley)
2. **[Unique Paths II](https://leetcode.com/problems/unique-paths-ii/)** — `Medium` · *Obstacle-Zeroed Rolling Row DP* · `O(R * C) time · O(C) space` · (JPMC, Morgan Stanley, Bloomberg)
3. **[Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/)** — `Medium` · *Min-Cost Grid DP* · `O(R * C) time · O(C) space` · (JPMC, Goldman Sachs, Amazon)
4. **[Triangle](https://leetcode.com/problems/triangle/)** — `Medium` · *Bottom-Up Triangle Collapse* · `O(N^2) time · O(N) space` · (Morgan Stanley, Amazon)
5. **[Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/)** — `Medium` · *3-Neighbor Diagonal Row DP* · `O(N^2) time · O(N) space` · (JPMC, Goldman Sachs)
6. **[Dungeon Game](https://leetcode.com/problems/dungeon-game/)** — `Hard` · *Bottom-Right to Top-Left Threshold DP* · `O(R * C) time · O(C) space` · (Morgan Stanley, Goldman Sachs, Microsoft)

#### Day 40: 0/1 Knapsack, Subset-Difference Reductions & Multi-Constraint DP *(~129 mins)*
1. **[Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/)** — `Medium` · *0/1 Subset-Sum (`std::bitset`)* · `O(N * S / 64) bitset · O(S) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Target Sum](https://leetcode.com/problems/target-sum/)** — `Medium` · *Algebraic Reduction `P - N = T => P = (S + T)/2`* · `O(N * P) time · O(P) space` · (JPMC, Meta, Google)
3. **[Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/)** — `Medium` · *Minimize `|S - 2*P|` Partition* · `O(N * S) time · O(S) space` · (JPMC, Google)
4. **[Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/)** — `Medium` · *2D-Capacity 0/1 Knapsack* · `O(K * M * N) time · O(M * N) space` · (Morgan Stanley, Google)
5. **[Profitable Schemes](https://leetcode.com/problems/profitable-schemes/)** — `Hard` · *Clamped-Dimension 2D 0/1 Knapsack* · `O(K * N * P) time · O(N * P) space` · (Google, DE Shaw, Morgan Stanley)
6. **[Tallest Billboard](https://leetcode.com/problems/tallest-billboard/)** — `Hard` · *Difference-Indexed DP `dp[diff] = tallerRod`* · `O(N * sum) time · O(sum) space` · (Google, Amazon)

#### Day 41: Unbounded Knapsack — Combinations vs Ordered Permutations *(~78 mins)*
1. **[Coin Change](https://leetcode.com/problems/coin-change/)** — `Medium` · *Min-Count Unbounded Knapsack* · `O(N * A) time · O(A) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Coin Change II](https://leetcode.com/problems/coin-change-ii/)** — `Medium` · *Unordered Combinations (Coins Outer)* · `O(N * A) time · O(A) space` · (JPMC, Morgan Stanley, Bloomberg)
3. **[Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/)** — `Medium` · *Ordered Sequences (Target Outer)* · `O(T * N) time · O(T) space` · (Google, JPMC, Meta)
4. **[Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets/)** — `Medium` · *Calendar Window Jump DP* · `O(365) time · O(365) space` · (JPMC, Grab, Amazon)
5. **[Integer Break](https://leetcode.com/problems/integer-break/)** — `Medium` · *Multiplicative Split DP / Greedy-3s* · `O(N^2) DP / O(log N) math` · (JPMC, Goldman Sachs)

#### Day 42: Two-String DP — LCS, Edit Distance & Palindromes *(~99 mins)*
1. **[Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)** — `Medium` · *2-Prefix Match/Skip DP* · `O(M * N) time · O(min(M, N)) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/)** — `Medium` · *Interval `[l..r]` DP (or `LCS(s, rev(s))`)* · `O(N^2) time · O(N) space` · (JPMC, Morgan Stanley, LinkedIn)
3. **[Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)** — `Medium` · *Odd/Even Center Expansion* · `O(N^2) time · O(1) space` · (JPMC, Morgan Stanley, Nomura)
4. **[Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/)** — `Medium` · *Center-Expansion Counter* · `O(N^2) time · O(1) space` · (JPMC, Meta)
5. **[Edit Distance](https://leetcode.com/problems/edit-distance/)** — `Medium` · *Insert / Delete / Replace Levenshtein DP* · `O(M * N) time · O(N) space` · (Morgan Stanley, JPMC, Google)
6. **[Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/)** — `Hard` · *1D Backward Subsequence-Count DP* · `O(M * N) time · O(N) space` · (Google, Morgan Stanley, Bloomberg)

#### Day 43: Advanced String DP — Segmentation, Interleaving & Regex/Wildcard *(~110 mins)*
1. **[Word Break](https://leetcode.com/problems/word-break/)** — `Medium` · *Bounded-MaxWordLen Prefix DP* · `O(N * L_max) time · O(N + |dict|) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Word Break II](https://leetcode.com/problems/word-break-ii/)** — `Hard` · *Memoized Suffix Sentence Builder* · `O(N * 2^N) output-sensitive` · (Morgan Stanley, Meta, Bloomberg)
3. **[Interleaving String](https://leetcode.com/problems/interleaving-string/)** — `Medium` · *1D Grid-Path String Merge DP* · `O(M * N) time · O(N) space` · (Morgan Stanley, Apple, Google)
4. **[Wildcard Matching](https://leetcode.com/problems/wildcard-matching/)** — `Hard` · *Greedy Last-Star Backtrack (or 1D DP)* · `O(M + N) avg / O(M * N) worst · O(1) space` · (Morgan Stanley, Google, Two Sigma)
5. **[Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/)** — `Hard` · *2-Char Token `x*` DP* · `O(M * N) time · O(N) space` · (Morgan Stanley, Google, Meta)

#### Day 44: Patience-Sorting LIS `O(N log N)` & Weighted Interval DP *(~122 mins)*
1. **[Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)** — `Medium` · *Patience Sorting `lower_bound` Tails* · `O(N log N) time · O(N) space` · (JPMC, Morgan Stanley, Goldman Sachs)
2. **[Number of Longest Increasing Subsequence](https://leetcode.com/problems/number-of-longest-increasing-subsequence/)** — `Medium` · *Dual Array `(len[i], cnt[i])` DP* · `O(N^2) time · O(N) space` · (Morgan Stanley, Amazon)
3. **[Largest Divisible Subset](https://leetcode.com/problems/largest-divisible-subset/)** — `Medium` · *Sort + Divisibility Chain + Parent Pointer* · `O(N^2) time · O(N) space` · (Google, Amazon)
4. **[Longest String Chain](https://leetcode.com/problems/longest-string-chain/)** — `Medium` · *Sort by Length + 1-Char Deletion Hash DP* · `O(N * L^2) time · O(N * L) space` · (JPMC, Google, Two Sigma)
5. **[Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/)** — `Hard` · *2D `(w ASC, h DESC)` Sort + `O(N log N)` LIS* · `O(N log N) time · O(N) space` · (Morgan Stanley, Google, Uber)
6. **[Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/)** — `Hard` · *Sort by End Time + Binary Search Weighted DP* · `O(N log N) time · O(N) space` · (JPMC, Morgan Stanley, Nomura)

#### Day 45: Stock-Trading State-Machine DP (The Investment-Bank Special!) *(~85 mins)*
1. **[Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/)** — `Medium` · *Unlimited Transactions / Positive Delta Sum* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Nomura)
2. **[Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)** — `Medium` · *2-State `(cash, hold)` Machine* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Citadel)
3. **[Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)** — `Medium` · *3-State `(hold, soldToday, rest)` Machine* · `O(N) time · O(1) space` · (Morgan Stanley, JPMC, Google)
4. **[Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/)** — `Hard` · *4-Scalar `(buy1, sell1, buy2, sell2)` Machine* · `O(N) time · O(1) space` · (Morgan Stanley, JPMC, Nomura)
5. **[Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/)** — `Hard` · *General K-Transaction State Machine* · `O(N * K) time · O(K) space` · (Morgan Stanley, Goldman Sachs, Nomura)

#### Day 46: Interval DP (Think Last Action!) & Subset Bitmask DP *(~120 mins)*
1. **[Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum/)** — `Medium` · *Bounded-K Block Partition DP* · `O(N * K) time · O(N) space` · (JPMC, Amazon)
2. **[Can I Win](https://leetcode.com/problems/can-i-win/)** — `Medium` · *Minimax Bitmask Memoization (`2^20`)* · `O(N * 2^N) time · O(2^N) space` · (Morgan Stanley, LinkedIn, Google)
3. **[Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/)** — `Medium` · *Subset Bitmask DP (`curBucketSum[mask]`)* · `O(N * 2^N) time · O(2^N) space` · (Morgan Stanley, JPMC, LinkedIn)
4. **[Minimum Cost to Cut a Stick](https://leetcode.com/problems/minimum-cost-to-cut-a-stick/)** — `Hard` · *Sentinel-Padded `[0, cuts..., n]` Interval DP* · `O(C^3) time · O(C^2) space` · (JPMC, Google, Amazon)
5. **[Burst Balloons](https://leetcode.com/problems/burst-balloons/)** — `Hard` · *Reverse-Time 'Last Balloon' Interval DP* · `O(N^3) time · O(N^2) space` · (Morgan Stanley, Goldman Sachs, Google)

### Phase 8 · String Algorithms, Range Trees & Math

#### Day 47: KMP Prefix Function (`pi`), Rolling Hash & Palindrome Borders *(~97 mins)*
1. **[Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/)** — `Easy` · *KMP Pattern Matching* · `O(N + M) time · O(M) space` · (JPMC, Microsoft)
2. **[Repeated String Match](https://leetcode.com/problems/repeated-string-match/)** — `Medium` · *Ceiling Repeat Bound (`q` or `q + 1`)* · `O(|A| + |B|) time with KMP` · (Google, Amazon)
3. **[Longest Happy Prefix](https://leetcode.com/problems/longest-happy-prefix/)** — `Hard` · *Direct KMP `pi.back()`* · `O(N) time · O(N) space` · (Morgan Stanley, Google)
4. **[Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/)** — `Hard` · *KMP on `s + '#' + rev(s)`* · `O(N) time · O(N) space` · (Google, Morgan Stanley)
5. **[Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/)** — `Hard` · *Binary Search Length + Rabin-Karp Rolling Hash* · `O(N log N) time · O(N) space` · (Google, DE Shaw, Amazon)

#### Day 48: Fenwick Tree (BIT), Coordinate Compression & Inversion Counting *(~108 mins)*
1. **[Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/)** — `Medium` · *Point-Update Range-Sum Fenwick Tree* · `O(log N) update/query · O(N) space` · (Morgan Stanley, Google, Bloomberg)
2. **[My Calendar III](https://leetcode.com/problems/my-calendar-iii/)** — `Hard` · *Dynamic Map Sweep / Lazy Segment Tree* · `O(N) per book with `map<int,int>`` · (Google, JPMC)
3. **[Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/)** — `Hard` · *Right-to-Left Sweep + Compressed BIT* · `O(N log N) time · O(N) space` · (Morgan Stanley, Google, DE Shaw)
4. **[Reverse Pairs](https://leetcode.com/problems/reverse-pairs/)** — `Hard` · *Divide & Conquer Merge Count (or BIT)* · `O(N log N) time · O(N) space` · (Morgan Stanley, Google, Amazon)
5. **[Create Sorted Array through Instructions](https://leetcode.com/problems/create-sorted-array-through-instructions/)** — `Hard` · *Value-Domain Fenwick Tree (`10^5`)* · `O(N log M) time · O(M) space` · (JPMC, Morgan Stanley, Robinhood)

#### Day 49: Ordered `std::set`/`multiset`, Skyline Sweep & Offline Queries *(~129 mins)*
1. **[Data Stream as Disjoint Intervals](https://leetcode.com/problems/data-stream-as-disjoint-intervals/)** — `Hard` · *`std::map<int, int>` Interval Coalescing* · `O(log N) addNum` · (Morgan Stanley, Google)
2. **[Contains Duplicate III](https://leetcode.com/problems/contains-duplicate-iii/)** — `Hard` · *Bucket Hashing `O(N)` (or Sliding `std::set`)* · `O(N) bucket / O(N log K) set` · (JPMC, Goldman Sachs, Airbnb)
3. **[Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/)** — `Hard` · *Offline Sorted Queries + Size Min-Heap* · `O((N + Q) log N + Q log Q) time` · (Google, DE Shaw, JPMC)
4. **[The Skyline Problem](https://leetcode.com/problems/the-skyline-problem/)** — `Hard` · *Critical-X Event Sweep + Active Max-Heap* · `O(N log N) time · O(N) space` · (Morgan Stanley, Google, Microsoft)
5. **[Count of Range Sum](https://leetcode.com/problems/count-of-range-sum/)** — `Hard` · *Prefix Sums + Merge-Sort Two-Pointer Window* · `O(N log N) time · O(N) space` · (Google, DE Shaw)

#### Day 50: Number Theory, Sieve, GCD & Optimal-Play Game Theory *(~88 mins)*
1. **[Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/)** — `Easy` · *`s1 + s2 == s2 + s1` + `std::gcd`* · `O(|S1| + |S2|) time` · (JPMC, Goldman Sachs)
2. **[Count Primes](https://leetcode.com/problems/count-primes/)** — `Medium` · *Sieve of Eratosthenes* · `O(N log log N) time · O(N) space` · (JPMC, Morgan Stanley, Capital One)
3. **[Ugly Number II](https://leetcode.com/problems/ugly-number-ii/)** — `Medium` · *3-Pointer `(p2, p3, p5)` Merge DP* · `O(N) time · O(N) space` · (Morgan Stanley, Goldman Sachs)
4. **[Predict the Winner](https://leetcode.com/problems/predict-the-winner/)** — `Medium` · *Minimax Score-Difference Interval DP* · `O(N^2) time · O(N) space` · (Morgan Stanley, Nomura, Goldman Sachs)
5. **[Stone Game](https://leetcode.com/problems/stone-game/)** — `Medium` · *Parity Coloring Invariant* · `O(1) math / O(N^2) DP` · (JPMC, Nomura, Jane Street)
6. **[Chalkboard XOR Game](https://leetcode.com/problems/chalkboard-xor-game/)** — `Hard` · *Symmetry / Parity Sprague-Grundy Invariant* · `O(N) time · O(1) space` · (DE Shaw, Quant Interviews)

#### Day 51: In-Place Matrix Encoding, Weighted Sampling & Reservoir Sampling *(~75 mins)*
1. **[Rotate Image](https://leetcode.com/problems/rotate-image/)** — `Medium` · *Transpose + Reverse Each Row* · `O(N^2) time · O(1) space` · (JPMC, Morgan Stanley, Amazon)
2. **[Game of Life](https://leetcode.com/problems/game-of-life/)** — `Medium` · *2-Bit In-Place Cell Encoding* · `O(R * C) time · O(1) space` · (Morgan Stanley, Goldman Sachs, Dropbox)
3. **[Robot Bounded In Circle](https://leetcode.com/problems/robot-bounded-in-circle/)** — `Medium` · *1-Cycle Pose Vector Invariant* · `O(N) time · O(1) space` · (JPMC, Goldman Sachs, Amazon)
4. **[Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight/)** — `Medium` · *Prefix-Sum CDF + `lower_bound`* · `O(N) init · O(log N) pick` · (Morgan Stanley, Meta, Google)
5. **[Linked List Random Node](https://leetcode.com/problems/linked-list-random-node/)** — `Medium` · *Algorithm R Reservoir Sampling* · `O(N) getRandom · O(1) space` · (Google, Quant Interviews)

### Phase 9 · Target Bank Specials (JPMC · Morgan Stanley · Nomura)

#### Day 52: JPMorgan Chase (JPMC) CodeVue / HackerRank OA Classics *(~74 mins)*
1. **[Minimum Absolute Difference](https://leetcode.com/problems/minimum-absolute-difference/)** — `Easy` · *Sort + Adjacent Gap Pass* · `O(N log N) time · O(1) aux space` · (JPMC)
2. **[Count Binary Substrings](https://leetcode.com/problems/count-binary-substrings/)** — `Easy` · *Consecutive Run-Length `min(prev, cur)`* · `O(N) time · O(1) space` · (JPMC, Amazon)
3. **[Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/)** — `Easy` · *Sort by Units-Per-Box Greedy* · `O(N log N) time · O(1) space` · (JPMC, Amazon)
4. **[Break a Palindrome](https://leetcode.com/problems/break-a-palindrome/)** — `Medium` · *First Non-'a' in Left Half Greedy* · `O(N) time · O(1) space` · (JPMC, Goldman Sachs)
5. **[Least Number of Unique Integers after K Removals](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/)** — `Medium` · *Erase Lowest-Frequency Counts First* · `O(N) bucket / O(N log N) sort` · (JPMC, Morgan Stanley)
6. **[Minimum Moves to Equal Array Elements II](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/)** — `Medium` · *L1-Norm Median Optimality (`nth_element`)* · `O(N) avg time · O(1) space` · (JPMC, Quant OAs)

#### Day 53: JPMorgan Chase (JPMC) Superday & Technical Round Favorites *(~74 mins)*
1. **[Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)** — `Easy` · *Monotonic Stack + Precomputed Lookup Map* · `O(N + M) time · O(N) space` · (JPMC, Bloomberg)
2. **[Pairs of Songs With Total Durations Divisible by 60](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/)** — `Medium` · *Remainder Complement `(60 - r) % 60`* · `O(N) time · O(1) (60 buckets) space` · (JPMC, Goldman Sachs)
3. **[Group the People Given the Group Size They Belong To](https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/)** — `Medium` · *Open-Bucket Flush on Size Match* · `O(N) time · O(N) space` · (JPMC)
4. **[Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/)** — `Medium` · *2-Pass Balance Filter (O(1) Aux Stack)* · `O(N) time · O(1) aux space` · (JPMC, Morgan Stanley, Meta)
5. **[Design Underground System](https://leetcode.com/problems/design-underground-system/)** — `Medium` · *Active Check-In Map + Route Aggregate Map* · `O(1) all ops · O(U + S^2) space` · (JPMC, Bloomberg, Morgan Stanley)

#### Day 54: Morgan Stanley OA & Low-Latency C++ Systems Round *(~89 mins)*
1. **[First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/)** — `Easy` · *26-Slot Stack Array Frequency* · `O(N) time · O(1) space` · (Morgan Stanley, Goldman Sachs, JPMC)
2. **[Design Circular Queue](https://leetcode.com/problems/design-circular-queue/)** — `Medium` · *`(head + sz) % cap` Ring Buffer* · `O(1) all ops · O(K) contiguous space` · (Morgan Stanley, Citadel)
3. **[Majority Element II](https://leetcode.com/problems/majority-element-ii/)** — `Medium` · *2-Candidate Boyer-Moore Voting* · `O(N) time · O(1) space` · (Morgan Stanley, Google)
4. **[Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)** — `Medium` · *26-Bucket Sliding Window* · `O(|S|) time · O(1) space` · (Morgan Stanley, JPMC, Amazon)
5. **[Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/)** — `Medium` · *At-Most-One-Zero Window (`r - l`)* · `O(N) time · O(1) space` · (Morgan Stanley, Yandex)
6. **[Maximum Sum of Distinct Subarrays With Length K](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/)** — `Medium` · *Fixed-K Distinct Count + Running `long long` Sum* · `O(N) time · O(K) space` · (Morgan Stanley, JPMC, Amazon)

#### Day 55: Nomura & Global-Markets Quant-Tech Favorites *(~87 mins)*
1. **[Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/)** — `Medium` · *1D Difference Array (`1`-Indexed)* · `O(N + B) time · O(1) aux space` · (Nomura, Goldman Sachs, JPMC)
2. **[Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/)** — `Medium` · *Complement Minimum Middle Window (`N - K`)* · `O(N) time · O(1) space` · (Nomura, JPMC, Google)
3. **[Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/)** — `Medium` · *Multiplicative Two-Pointer Window* · `O(N) time · O(1) space` · (Nomura, Morgan Stanley, Goldman Sachs)
4. **[Knight Probability in Chessboard](https://leetcode.com/problems/knight-probability-in-chessboard/)** — `Medium` · *Markov-Transition 2D Probability Grid DP* · `O(K * N^2) time · O(N^2) space` · (Nomura, Goldman Sachs, Morgan Stanley)
5. **[New 21 Game](https://leetcode.com/problems/new-21-game/)** — `Medium` · *Sliding-Window Probability Sum DP* · `O(N) time · O(N) space` · (Nomura, Jane Street, Google)

#### Day 56: Bulge-Bracket Edge-Case Classics (Goldman, Citi, Barclays, UBS) *(~98 mins)*
1. **[String Compression](https://leetcode.com/problems/string-compression/)** — `Medium` · *In-Place Read/Write Run-Length Pointers* · `O(N) time · O(1) space` · (Goldman Sachs, JPMC, Morgan Stanley)
2. **[Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/)** — `Medium` · *Tie-Breaking Min-Heap (`freq ASC, word DESC`)* · `O(N log K) time · O(N) space` · (JPMC, Morgan Stanley, Bloomberg)
3. **[Knight Dialer](https://leetcode.com/problems/knight-dialer/)** — `Medium` · *10-State Keypad Transition DP* · `O(N) time · O(1) (10 states) space` · (Goldman Sachs, Morgan Stanley, Twilio)
4. **[Fraction to Recurring Decimal](https://leetcode.com/problems/fraction-to-recurring-decimal/)** — `Medium` · *Long-Division Remainder-Index HashMap* · `O(den) worst / O(|output|) time` · (Goldman Sachs, Morgan Stanley, JPMC)
5. **[Reaching Points](https://leetcode.com/problems/reaching-points/)** — `Hard` · *Backward Euclidean `%` Reduction* · `O(log(max(tx, ty))) time · O(1) space` · (Goldman Sachs, JPMC, DE Shaw)

### Phase 10 · Full Mixed Placement Mock OAs & Final Boss

#### Day 57: Full Mixed OA Simulation #1 (Target: 6 Problems in 120 Mins) *(~122 mins)*
1. **[Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/)** — `Medium` · *Hidden Mixed OA #1* · `O(R * C) time · O(R * C) space` · (JPMC, Google)
2. **[Minimum Operations to Reduce X to Zero](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero/)** — `Medium` · *Hidden Mixed OA #1* · `O(N) time · O(1) space` · (JPMC, Morgan Stanley, Amazon)
3. **[Longest Arithmetic Subsequence](https://leetcode.com/problems/longest-arithmetic-subsequence/)** — `Medium` · *Hidden Mixed OA #1* · `O(N^2) time · O(N * D) space` · (Morgan Stanley, JPMC, Goldman Sachs)
4. **[Find K-th Smallest Pair Distance](https://leetcode.com/problems/find-k-th-smallest-pair-distance/)** — `Hard` · *Hidden Mixed OA #1* · `O(N log N + N log(maxD)) time · O(1) space` · (JPMC, Google, Amazon)
5. **[Subarray With Elements Greater Than Varying Threshold](https://leetcode.com/problems/subarray-with-elements-greater-than-varying-threshold/)** — `Hard` · *Hidden Mixed OA #1* · `O(N) time · O(N) space` · (Morgan Stanley, DE Shaw)
6. **[Minimum Cost to Hire K Workers](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/)** — `Hard` · *Hidden Mixed OA #1* · `O(N log N) time · O(N) space` · (Google, Morgan Stanley, DE Shaw)

#### Day 58: Full Mixed OA Simulation #2 (Trees, Heaps, Parametric & Greedy) *(~113 mins)*
1. **[Seat Reservation Manager](https://leetcode.com/problems/seat-reservation-manager/)** — `Medium` · *Hidden Mixed OA #2* · `O(log N) per op · O(U) space` · (JPMC, Bloomberg)
2. **[Frequency of the Most Frequent Element](https://leetcode.com/problems/frequency-of-the-most-frequent-element/)** — `Medium` · *Hidden Mixed OA #2* · `O(N log N) time · O(1) aux space` · (JPMC, Morgan Stanley, Amazon)
3. **[Minimize Maximum of Array](https://leetcode.com/problems/minimize-maximum-of-array/)** — `Medium` · *Hidden Mixed OA #2* · `O(N) prefix ceil (or O(N log M) BS)` · (JPMC, Goldman Sachs, PayPal)
4. **[Amount of Time for Binary Tree to Be Infected](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/)** — `Medium` · *Hidden Mixed OA #2* · `O(N) time · O(H) stack (1-pass DFS!)` · (JPMC, Amazon, Microsoft)
5. **[Step-By-Step Directions From a Binary Tree Node to Another](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another/)** — `Medium` · *Hidden Mixed OA #2* · `O(N) time · O(N) space` · (Google, JPMC, Amazon)
6. **[Maximum Performance of a Team](https://leetcode.com/problems/maximum-performance-of-a-team/)** — `Hard` · *Hidden Mixed OA #2* · `O(N log N) time · O(K) space` · (JPMC, Morgan Stanley, Amazon)

#### Day 59: Technical Superday Round Simulation (Live Coding + Explanation) *(~103 mins)*
1. **[Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/)** — `Medium` · *O(1)-Space Dummy Next-Level Stitch* · `O(N) time · O(1) space` · (Morgan Stanley, Bloomberg, Microsoft)
2. **[Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/)** — `Medium` · *Onion-Peeling Centroid BFS* · `O(V) time · O(V) space` · (Google, JPMC, DE Shaw)
3. **[Find Duplicate Subtrees](https://leetcode.com/problems/find-duplicate-subtrees/)** — `Medium` · *Integer-Triplet Canonical Subtree ID* · `O(N) time · O(N) space` · (Google, Bloomberg, Amazon)
4. **[Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/)** — `Hard` · *Base-Index Stack (or 2-Pass L/R Counter)* · `O(N) time · O(1) (2-pass) or O(N) (stack) space` · (Morgan Stanley, JPMC, Goldman Sachs)
5. **[Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/)** — `Hard` · *Row-Accumulated Histogram + Monotonic Stack* · `O(R * C) time · O(C) space` · (Morgan Stanley, Goldman Sachs, Google)

#### Day 60: Day 60 Finale — Hard OA Differentiators & Offer-Ready Mastery *(~129 mins)*
1. **[Sliding Window Median](https://leetcode.com/problems/sliding-window-median/)** — `Hard` · *Dual `std::multiset` Window Rebalancing* · `O(N log K) time · O(K) space` · (Morgan Stanley, Nomura, Citadel)
2. **[Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)** — `Hard` · *0-1 Deque BFS on Arrow Grid* · `O(R * C) time · O(R * C) space` · (Google, Morgan Stanley, DE Shaw)
3. **[Cherry Pickup II](https://leetcode.com/problems/cherry-pickup-ii/)** — `Hard` · *Simultaneous-Row 3D `(row, c1, c2)` DP* · `O(R * C^2 * 9) time · O(C^2) space` · (Morgan Stanley, Goldman Sachs, Google)
4. **[Distinct Subsequences II](https://leetcode.com/problems/distinct-subsequences-ii/)** — `Hard` · *Last-Occurrence Dedup DP (`2 * total - last[c]`)* · `O(N) time · O(1) (26 chars) space` · (Google, DE Shaw, Amazon)
5. **[Trapping Rain Water II](https://leetcode.com/problems/trapping-rain-water-ii/)** — `Hard` · *3D Boundary Min-Heap Flood Inward* · `O(R * C log(R * C)) time · O(R * C) space` · (Google, Goldman Sachs, Morgan Stanley)
