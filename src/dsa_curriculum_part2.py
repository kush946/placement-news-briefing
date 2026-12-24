"""
60-Day C++ DSA Deep Mastery Curriculum — Part 2 (Days 31 to 60).
Covers Advanced Graphs, Full DP Mastery, Fenwick/Segment Trees, String Algorithms,
JPMC / Morgan Stanley / Nomura Company Specials, and Timed Full Mock OAs.
"""

from __future__ import annotations

DAYS_31_TO_60: list[dict] = [
    # ==================== PHASE 6 (CONT.): TOPO SORT, DSU, DIJKSTRA, MST (DAYS 31-36) ====================
    {
        "day": 31,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Directed Cycle Detection, Topological Sort & DAG DP",
        "overview": "Use Kahn's in-degree BFS whenever you need cycle detection (`popped == V`), dependency ordering, or longest-path DP on a DAG.",
        "cpp_template": """// Kahn's Topological Sort + Cycle Check + DAG DP
queue<int> q;
for (int i = 0; i < n; ++i) if (indeg[i] == 0) q.push(i);
vector<int> order;
while (!q.empty()) {
    int u = q.front(); q.pop();
    order.push_back(u);
    for (int v : adj[u]) {
        dp[v] = max(dp[v], dp[u] + cost[v]); // propagate DAG state!
        if (--indeg[v] == 0) q.push(v);
    }
}
bool hasCycle = ((int)order.size() != n);""",
        "pitfalls": [
            "Watch edge direction carefully: if `b` is a prerequisite of `a`, add edge `b -> a` and increment `indeg[a]++`.",
            "Reversing edges + running Kahn's from terminal (`outdeg == 0`) nodes cleanly finds all cycle-free safe states!",
        ],
        "problems": [
            {"title": "Course Schedule", "slug": "course-schedule", "diff": "Medium", "mins": 15, "pattern": "Kahn's Cycle Check / 3-Color DFS", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Return `processedCount == numCourses` via Kahn's BFS (or 3-state `0=unvisited, 1=visiting, 2=done` DFS)."},
            {"title": "Course Schedule II", "slug": "course-schedule-ii", "diff": "Medium", "mins": 15, "pattern": "Topological Ordering", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Return `order` if `order.size() == numCourses`, otherwise `{}`."},
            {"title": "Find Eventual Safe States", "slug": "find-eventual-safe-states", "diff": "Medium", "mins": 20, "pattern": "Reverse-Graph Kahn's Topo Sort", "companies": ["JPMC", "Google", "Bloomberg"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Reverse all edges and peel from terminal (`outdeg == 0`) nodes — anything left in a cycle or feeding a cycle never reaches `indeg 0`!"},
            {"title": "Loud and Rich", "slug": "loud-and-rich", "diff": "Medium", "mins": 18, "pattern": "DAG Minimum Propagation", "companies": ["Google", "Amazon"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Propagate quietest ancestor down edges `richer -> poorer` in topological order (or memoized DFS)."},
            {"title": "Parallel Courses III", "slug": "parallel-courses-iii", "diff": "Hard", "mins": 22, "pattern": "Critical-Path DAG DP", "companies": ["Morgan Stanley", "Google", "Uber"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Seed `finish[i] = time[i]`; along Kahn's edges `u -> v`, relax `finish[v] = max(finish[v], finish[u] + time[v])`."},
            {"title": "Sort Items by Groups Respecting Dependencies", "slug": "sort-items-by-groups-respecting-dependencies", "diff": "Hard", "mins": 30, "pattern": "Two-Level Hierarchical Topo Sort", "companies": ["Google", "DE Shaw"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Assign unique virtual group IDs to `-1` items, topologically sort *groups* AND *items*, then bucket sorted items into sorted groups."},
        ],
    },
    {
        "day": 32,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Disjoint Set Union (DSU / Union-Find)",
        "overview": "Near-O(1) `alpha(N)` dynamic connectivity, cycle detection on undirected edges, equivalence classes, and prime-factor graph grouping.",
        "cpp_template": """struct DSU {
    vector<int> p, sz;
    int comps;
    DSU(int n) : p(n), sz(n, 1), comps(n) { iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : p[x] = find(p[x]); }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        p[b] = a; sz[a] += sz[b]; --comps;
        return true;
    }
};""",
        "pitfalls": [
            "Combine BOTH path compression (`p[x] = find(p[x])`) AND union-by-size (`sz[a] < sz[b]`) so worst-case depth stays logarithmic/inverse-Ackermann.",
            "In `Most Stones Removed`, union **row `r`** with **column `c + 10001`** in O(N) instead of unioning all O(N^2) pairs of stones!",
        ],
        "problems": [
            {"title": "Redundant Connection", "slug": "redundant-connection", "diff": "Medium", "mins": 12, "pattern": "First Cycle-Closing Edge in DSU", "companies": ["JPMC", "Amazon"], "complexity": "O(N * alpha(N)) time · O(N) space", "hint": "Return the first edge `(u, v)` for which `dsu.unite(u, v)` returns `false`."},
            {"title": "Number of Operations to Make Network Connected", "slug": "number-of-operations-to-make-network-connected", "diff": "Medium", "mins": 15, "pattern": "Component Count (`comps - 1`)", "companies": ["JPMC", "Akuna Capital"], "complexity": "O((V + E) * alpha(V)) time · O(V) space", "hint": "If `edges.size() < n - 1` return `-1`; otherwise union all cables and return `dsu.comps - 1`."},
            {"title": "Satisfiability of Equality Equations", "slug": "satisfiability-of-equality-equations", "diff": "Medium", "mins": 15, "pattern": "2-Pass Equivalence Class Check", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(1) (26 letters) space", "hint": "Pass 1: `unite(a, b)` for all `'=='`; Pass 2: verify `find(a) != find(b)` for all `'!='`."},
            {"title": "Accounts Merge", "slug": "accounts-merge", "diff": "Medium", "mins": 22, "pattern": "Email-to-Account DSU Grouping", "companies": ["Morgan Stanley", "JPMC", "Meta"], "complexity": "O(M log M) time · O(M) space", "hint": "Map each email to the first account index `i` that owns it, unioning `i` with `owner[email]` on collisions."},
            {"title": "Most Stones Removed with Same Row or Column", "slug": "most-stones-removed-with-same-row-or-column", "diff": "Medium", "mins": 20, "pattern": "Row-Column Bipartite DSU", "companies": ["Google", "DE Shaw"], "complexity": "O(N * alpha(K)) time · O(K) space", "hint": "Each stone is an edge between node `row` and node `col + 10001`; answer is `numStones - numActiveComponents`."},
            {"title": "Largest Component Size by Common Factor", "slug": "largest-component-size-by-common-factor", "diff": "Hard", "mins": 28, "pattern": "Factor-Node DSU (`d` and `x / d`)", "companies": ["Morgan Stanley", "Google", "DE Shaw"], "complexity": "O(N * sqrt(maxA)) time · O(maxA) space", "hint": "Union each `x` with its divisors `d` and `x / d` (`2 <= d * d <= x`), then count the most frequent `find(x)` among input numbers."},
        ],
    },
    {
        "day": 33,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Dijkstra, Bottleneck Minimax Paths & 0-1 Deque BFS",
        "overview": "Use lazy-deletion Dijkstra (`if (d > dist[u]) continue;`) for non-negative weights, and `0-1 BFS` (`push_front` for weight 0, `push_back` for weight 1) to beat Dijkstra in O(V + E)!",
        "cpp_template": """// Fast Lazy-Deletion Dijkstra in C++17
using P = pair<long long, int>;
priority_queue<P, vector<P>, greater<P>> pq;
vector<long long> dist(n, LLONG_MAX);
dist[src] = 0; pq.push({0, src});
while (!pq.empty()) {
    auto [d, u] = pq.top(); pq.pop();
    if (d > dist[u]) continue; // crucial stale-entry skip!
    for (auto [v, w] : adj[u])
        if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
}""",
        "pitfalls": [
            "Forgetting `if (d > dist[u]) continue;` turns Dijkstra from O(E log V) into exponential TLE on dense graphs!",
            "Standard `dist[v]` pruning is WRONG in `Cheapest Flights Within K Stops` because a pricier path with fewer stops can unlock a valid route later — prune by `stops[u]` (or run `K + 1` Bellman-Ford rounds)!",
        ],
        "problems": [
            {"title": "Network Delay Time", "slug": "network-delay-time", "diff": "Medium", "mins": 15, "pattern": "Single-Source Dijkstra", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(E log V) time · O(V + E) space", "hint": "Answer is `*max_element(dist.begin() + 1, dist.end())` (or `-1` if `INF`)."},
            {"title": "Path with Maximum Probability", "slug": "path-with-maximum-probability", "diff": "Medium", "mins": 15, "pattern": "Max-Heap Multiplicative Dijkstra", "companies": ["JPMC", "Google"], "complexity": "O(E log V) time · O(V + E) space", "hint": "Since probabilities are in `[0, 1]`, multiplying never increases probability — max-heap Dijkstra is 100% optimal!"},
            {"title": "Path With Minimum Effort", "slug": "path-with-minimum-effort", "diff": "Medium", "mins": 20, "pattern": "Minimax Bottleneck Dijkstra", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(R * C log(R * C)) time · O(R * C) space", "hint": "Relax edge cost as `max(d, abs(h[nr][nc] - h[r][c]))` instead of `d + w`."},
            {"title": "Cheapest Flights Within K Stops", "slug": "cheapest-flights-within-k-stops", "diff": "Medium", "mins": 22, "pattern": "K+1 Round Bellman-Ford", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Airbnb"], "complexity": "O(K * E) time · O(V) space", "hint": "Run `k + 1` edge-relaxation rounds reading from `prevDist` and writing to `currDist = prevDist` so a single round never chains multiple hops!"},
            {"title": "Swim in Rising Water", "slug": "swim-in-rising-water", "diff": "Hard", "mins": 20, "pattern": "Minimax Grid Dijkstra", "companies": ["Google", "DE Shaw"], "complexity": "O(N^2 log N) time · O(N^2) space", "hint": "Push `{grid[0][0], 0, 0}` into a min-heap and relax `max(t, grid[nr][nc])`; first time `(n-1, n-1)` pops is optimal."},
            {"title": "Minimum Obstacle Removal to Reach Corner", "slug": "minimum-obstacle-removal-to-reach-corner", "diff": "Hard", "mins": 22, "pattern": "0-1 Deque BFS", "companies": ["Google", "Morgan Stanley", "Amazon"], "complexity": "O(R * C) time · O(R * C) space", "hint": "Empty cell costs `0` (`dq.push_front`), obstacle costs `1` (`dq.push_back`) — solves shortest path in strictly linear O(R * C) time!"},
        ],
    },
    {
        "day": 34,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Floyd-Warshall, FX Ratio Graphs & Bitmask BFS",
        "overview": "All-pairs shortest paths (`k` outermost loop!), currency/unit conversion graphs (a classic JPMC & Nomura FX interview question!), and `(node, mask)` state BFS.",
        "cpp_template": """// Floyd-Warshall All-Pairs Shortest Path: k MUST be the OUTERMOST loop!
for (int k = 0; k < n; ++k)
    for (int i = 0; i < n; ++i)
        if (d[i][k] < INF)
            for (int j = 0; j < n; ++j)
                if (d[k][j] < INF)
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j]);""",
        "pitfalls": [
            "Putting `k` as the innermost loop instead of the **outermost** loop in Floyd-Warshall silently produces wrong multi-hop paths!",
            "Guard `d[i][k] < INF && d[k][j] < INF` before adding `d[i][k] + d[k][j]` to avoid `INF + INF` overflow.",
        ],
        "problems": [
            {"title": "Evaluate Division", "slug": "evaluate-division", "diff": "Medium", "mins": 20, "pattern": "Weighted FX-Ratio Graph (`a/b = k`, `b/a = 1/k`)", "companies": ["JPMC", "Nomura", "Morgan Stanley", "Google"], "complexity": "O(Q * (V + E)) (or O(alpha) Weighted DSU)", "hint": "Classic FX conversion interview question! Multiply edge weights along any path from `u` to `v` (bonus talking point: `-log(rate)` Bellman-Ford detects FX arbitrage negative cycles!)."},
            {"title": "Find the City With the Smallest Number of Neighbors at a Threshold Distance", "slug": "find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance", "diff": "Medium", "mins": 18, "pattern": "Floyd-Warshall All-Pairs (`N <= 100`)", "companies": ["JPMC", "Amazon"], "complexity": "O(N^3) time · O(N^2) space", "hint": "Run 6-line Floyd-Warshall; break ties in favor of the **greatest** city index (`<=` when iterating `0..n-1`)."},
            {"title": "Minimum Cost to Convert String I", "slug": "minimum-cost-to-convert-string-i", "diff": "Medium", "mins": 20, "pattern": "26x26 Alphabet Floyd-Warshall", "companies": ["Google", "Morgan Stanley", "Amazon"], "complexity": "O(26^3 + |S|) time · O(26^2) space", "hint": "Take `min` over duplicate direct char rules first, run `26^3` Floyd-Warshall, then sum `d[s[i]-'a'][t[i]-'a']`."},
            {"title": "Bus Routes", "slug": "bus-routes", "diff": "Hard", "mins": 25, "pattern": "Stop-to-Route Hypergraph BFS", "companies": ["JPMC", "Uber", "Google"], "complexity": "O(sum |route_i|) time", "hint": "BFS over *routes* (not stop-to-stop cliques!): once a route is boarded, clear its vector/mark route visited so each route's stops are scanned only once."},
            {"title": "Shortest Path Visiting All Nodes", "slug": "shortest-path-visiting-all-nodes", "diff": "Hard", "mins": 28, "pattern": "Multi-Source `(u, visitedMask)` BFS", "companies": ["Google", "DE Shaw", "Morgan Stanley"], "complexity": "O(N * 2^N * deg) time · O(N * 2^N) space", "hint": "`N <= 12`: seed queue with `(i, 1 << i)` for all `i` simultaneously; first state reaching `mask == (1 << n) - 1` wins!"},
        ],
    },
    {
        "day": 35,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Minimum Spanning Trees (Kruskal & Prim), Bipartiteness & Bridges",
        "overview": "Use `O(V^2)` dense Prim's on complete coordinate graphs (no `E log E` heap overhead!), 2-coloring for bipartite graphs, and Tarjan's `tin`/`low` for critical bridge edges.",
        "cpp_template": """// Tarjan's Bridge Finding: edge (u, v) is a bridge iff low[v] > tin[u]
int timer = 0;
auto dfs = [&](auto& self, int u, int pe) -> void {
    tin[u] = low[u] = ++timer;
    for (auto [v, id] : adj[u]) {
        if (id == pe) continue;
        if (tin[v]) low[u] = min(low[u], tin[v]);
        else {
            self(self, v, id);
            low[u] = min(low[u], low[v]);
            if (low[v] > tin[u]) bridges.push_back({u, v});
        }
    }
};""",
        "pitfalls": [
            "On complete graphs like `Min Cost to Connect All Points` (`N = 1000`, `E = 5e5`), `O(N^2)` array-based Prim's beats `O(E log E)` Kruskal/Heap by 5x and uses O(N) memory!",
        ],
        "problems": [
            {"title": "Is Graph Bipartite?", "slug": "is-graph-bipartite", "diff": "Medium", "mins": 15, "pattern": "2-Color BFS/DFS across All Components", "companies": ["JPMC", "Morgan Stanley", "Meta"], "complexity": "O(V + E) time · O(V) space", "hint": "Loop over all `0..n-1` uncolored vertices (graph can be disconnected!) and check `color[v] != color[u]`."},
            {"title": "Possible Bipartition", "slug": "possible-bipartition", "diff": "Medium", "mins": 15, "pattern": "Odd-Cycle Bipartite Check", "companies": ["JPMC", "Microsoft"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Build undirected dislike edges (`1`-indexed!) and run 2-coloring."},
            {"title": "Min Cost to Connect All Points", "slug": "min-cost-to-connect-all-points", "diff": "Medium", "mins": 20, "pattern": "Dense `O(N^2)` Prim's MST", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N^2) time · O(N) space", "hint": "Track `minDist[i]` to the growing MST across `N` iterations — picking argmin in O(N) and relaxing Manhattan distances in O(N)."},
            {"title": "Critical Connections in a Network", "slug": "critical-connections-in-a-network", "diff": "Hard", "mins": 25, "pattern": "Tarjan's Bridge-Finding (`low[v] > tin[u]`)", "companies": ["Amazon", "Morgan Stanley", "DE Shaw"], "complexity": "O(V + E) time · O(V + E) space", "hint": "Record discovery time `tin[u]` and lowest reachable ancestor `low[u]`; tree edge `(u, v)` is a bridge iff `low[v] > tin[u]`."},
            {"title": "Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree", "slug": "find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree", "diff": "Hard", "mins": 30, "pattern": "Kruskal Exclusion vs Forced-Inclusion Test", "companies": ["Google", "DE Shaw"], "complexity": "O(E^2 * alpha(V)) time", "hint": "Compute base `mstWeight`; edge `e` is *critical* if skipping `e` raises weight (or disconnects), else *pseudo-critical* if pre-unioning `e` still achieves `mstWeight`."},
        ],
    },
    {
        "day": 36,
        "phase": "Phase 6 · Graphs — Traversals, Topo Sort, Shortest Paths & DSU",
        "title": "Eulerian Paths (Hierholzer's) & Budgeted Grid BFS",
        "overview": "Prune 3D state BFS `(r, c, remK)` by tracking `bestRemK[r][c]` (only revisit `(r, c)` if you arrive with *strictly more* remaining budget!), and build Eulerian trails postorder.",
        "cpp_template": """// Hierholzer's Eulerian Path in O(E log E)
// Sort adj[u] in reverse so adj[u].pop_back() pops smallest lexical destination in O(1)!
auto dfs = [&](auto& self, const string& u) -> void {
    auto& nbrs = adj[u];
    while (!nbrs.empty()) {
        string v = move(nbrs.back());
        nbrs.pop_back();
        self(self, v);
    }
    route.push_back(u);
}; // reverse(route.begin(), route.end()) at the end!""",
        "pitfalls": [
            "In `Shortest Path in a Grid with Obstacles Elimination`, if `k >= R + C - 3`, immediately return `R + C - 2` (Manhattan path!).",
        ],
        "problems": [
            {"title": "Minimum Genetic Mutation", "slug": "minimum-genetic-mutation", "diff": "Medium", "mins": 15, "pattern": "Unweighted Mutation BFS", "companies": ["JPMC", "Twitter"], "complexity": "O(N * 8 * 4) time · O(N) space", "hint": "Mutate each of the 8 positions across `'A','C','G','T'` against the valid `bank` set."},
            {"title": "Snakes and Ladders", "slug": "snakes-and-ladders", "diff": "Medium", "mins": 20, "pattern": "Boustrophedon Coordinate Map + BFS", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(N^2) time · O(N^2) space", "hint": "Write a clean helper `idToRC(id)` (`rFromBot = (id-1)/n`, `r = n - 1 - rFromBot`, flip `c` on odd `rFromBot`); follow at most ONE snake/ladder jump per dice roll!"},
            {"title": "Detonate the Maximum Bombs", "slug": "detonate-the-maximum-bombs", "diff": "Medium", "mins": 18, "pattern": "Directed Asymmetric Reachability Graph", "companies": ["Google", "Morgan Stanley"], "complexity": "O(N^3 / 64 bitset or N*(N+E)) time", "hint": "Bomb radii are asymmetric (`i` reaches `j` does NOT imply `j` reaches `i`!): check `dx*dx + dy*dy <= 1LL * r_i * r_i` and run DFS from each node."},
            {"title": "Reconstruct Itinerary", "slug": "reconstruct-itinerary", "diff": "Hard", "mins": 25, "pattern": "Hierholzer's Postorder Eulerian Trail", "companies": ["JPMC", "Goldman Sachs", "Uber"], "complexity": "O(E log E) time · O(E) space", "hint": "Consume tickets greedily from sorted adjacency lists and `push_back(u)` *after* exhausting `adj[u]`, then reverse!"},
            {"title": "Shortest Path in a Grid with Obstacles Elimination", "slug": "shortest-path-in-a-grid-with-obstacles-elimination", "diff": "Hard", "mins": 25, "pattern": "Dominance-Pruned `(r, c, remK)` BFS", "companies": ["Google", "Morgan Stanley", "JPMC"], "complexity": "O(R * C * K) time · O(R * C) space", "hint": "Store `maxRemK[r][c]` initialized to `-1`; only enqueue `(nr, nc, nk)` when `nk > maxRemK[nr][nc]`!"},
        ],
    },

    # ==================== PHASE 7: DYNAMIC PROGRAMMING MASTERY (DAYS 37-46) ====================
    {
        "day": 37,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "1D DP Foundations — Recurrences & Rolling Space Optimization",
        "overview": "Define state `dp[i]` unambiguously, verify topological evaluation order, and compress `dp[i]` to two scalars `(prev2, prev1)` whenever transitions look back O(1) steps.",
        "cpp_template": """// O(1)-Space Rolling 1D DP (House Robber)
int robLinear(const vector<int>& a, int l, int r) {
    int prev2 = 0, prev1 = 0;
    for (int i = l; i <= r; ++i) {
        int cur = max(prev1, prev2 + a[i]);
        prev2 = prev1;
        prev1 = cur;
    }
    return prev1;
}""",
        "pitfalls": [
            "In `Decode Ways`, `'0'` has NO standalone decoding, and two-digit valid codes are strictly `10..26` (never `\"06\"`!).",
        ],
        "problems": [
            {"title": "Climbing Stairs", "slug": "climbing-stairs", "diff": "Easy", "mins": 8, "pattern": "Fibonacci Rolling Scalar DP", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(N) time · O(1) space", "hint": "Warm-up rolling state `a = b; b = c`."},
            {"title": "Min Cost Climbing Stairs", "slug": "min-cost-climbing-stairs", "diff": "Easy", "mins": 10, "pattern": "2-Step Min-Cost Recurrence", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Top of floor is index `n` (one past `n - 1`)."},
            {"title": "House Robber", "slug": "house-robber", "diff": "Medium", "mins": 12, "pattern": "Non-Adjacent Take/Skip DP", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`."},
            {"title": "House Robber II", "slug": "house-robber-ii", "diff": "Medium", "mins": 15, "pattern": "Circular Ring -> Two Linear Slices", "companies": ["JPMC", "Morgan Stanley", "Google"], "complexity": "O(N) time · O(1) space", "hint": "Handle `n == 1`, then return `max(rob(0, n-2), rob(1, n-1))` since index `0` and `n-1` cannot both be robbed."},
            {"title": "Decode Ways", "slug": "decode-ways", "diff": "Medium", "mins": 18, "pattern": "1-Char & 2-Char Transition DP", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Evaluate right-to-left (or left-to-right): add `dp[i+1]` if `s[i] != '0'`, plus `dp[i+2]` if `s[i..i+1]` is in `\"10\"..\"26\"`."},
            {"title": "Perfect Squares", "slug": "perfect-squares", "diff": "Medium", "mins": 18, "pattern": "Square-Jump Coin-Style 1D DP", "companies": ["Goldman Sachs", "Google"], "complexity": "O(N * sqrt(N)) time · O(N) space", "hint": "`dp[i] = min(dp[i], dp[i - j*j] + 1)` for `j * j <= i` (bonus: Lagrange's 4-square theorem is O(sqrt(N))!)."},
        ],
    },
    {
        "day": 38,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Kadane's Variants, Sign-Flipping Products & Jump-Ahead DP",
        "overview": "Extend Kadane's algorithm to circular wrap-around arrays (`totalSum - minSubarray`), negative product sign flips `(curMax, curMin)`, and right-to-left jump-ahead choices.",
        "cpp_template": """// Circular Kadane's in One Pass
int total = 0, curMax = 0, maxSum = a[0], curMin = 0, minSum = a[0];
for (int x : a) {
    curMax = max(x, curMax + x); maxSum = max(maxSum, curMax);
    curMin = min(x, curMin + x); minSum = min(minSum, curMin);
    total += x;
}
return maxSum < 0 ? maxSum : max(maxSum, total - minSum);""",
        "pitfalls": [
            "In `Maximum Sum Circular Subarray`, if all elements are negative (`maxSum < 0`), `total == minSum` so `total - minSum == 0` (an illegal empty subarray!) — MUST check `maxSum < 0 ? maxSum : ...`!",
        ],
        "problems": [
            {"title": "Maximum Subarray", "slug": "maximum-subarray", "diff": "Medium", "mins": 10, "pattern": "Kadane's DP", "companies": ["JPMC", "Morgan Stanley", "Nomura"], "complexity": "O(N) time · O(1) space", "hint": "`cur = max(x, cur + x); ans = max(ans, cur);`."},
            {"title": "Maximum Product Subarray", "slug": "maximum-product-subarray", "diff": "Medium", "mins": 18, "pattern": "Dual Extremum `(curMax, curMin)` DP", "companies": ["Morgan Stanley", "JPMC", "LinkedIn"], "complexity": "O(N) time · O(1) space", "hint": "When `x < 0`, `swap(curMax, curMin)` before `curMax = max(x, curMax * x)` because negative * min becomes max!"},
            {"title": "Maximum Sum Circular Subarray", "slug": "maximum-sum-circular-subarray", "diff": "Medium", "mins": 18, "pattern": "Complement Min-Subarray Kadane", "companies": ["JPMC", "Amazon", "DE Shaw"], "complexity": "O(N) time · O(1) space", "hint": "A wrapping subarray is `totalSum - middleDroppedSubarray`; minimize the dropped subarray with min-Kadane."},
            {"title": "Best Sightseeing Pair", "slug": "best-sightseeing-pair", "diff": "Medium", "mins": 12, "pattern": "Algebraic Split `(v[i] + i) + (v[j] - j)`", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Separate `i` and `j` terms: maintain `bestLeft = max(bestLeft, v[i] + i)` while scanning `v[j] - j`!"},
            {"title": "Delete and Earn", "slug": "delete-and-earn", "diff": "Medium", "mins": 18, "pattern": "Value-Bucketed House Robber", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(N + maxV) time · O(maxV) space", "hint": "Aggregate `points[x] += x`, reducing the problem directly to House Robber over `[0..maxV]`."},
            {"title": "Solving Questions With Brainpower", "slug": "solving-questions-with-brainpower", "diff": "Medium", "mins": 15, "pattern": "Right-to-Left Jump-Ahead 1D DP", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Sweep `i` from `n - 1` down to `0`: `dp[i] = max(dp[i+1], pts + dp[min(n, i + skip + 1)])` using `long long`."},
        ],
    },
    {
        "day": 39,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "2D Grid DP & Reverse-Constraint Health DP",
        "overview": "Roll 2D grid DP tables into a single `vector<int> dp(C)` row (`O(C)` memory!), and traverse **backward from destination to start** when minimum survival thresholds depend on future rooms.",
        "cpp_template": """// Dungeon Game: Reverse DP from (R-1, C-1) -> (0, 0)
// need = min(dp[r+1][c], dp[r][c+1]) - dungeon[r][c];
// dp[r][c] = max(1, need);  // knight always needs >= 1 HP!""",
        "pitfalls": [
            "Forward DP fails on `Dungeon Game` because maximizing current HP vs minimizing peak dip isn't totally ordered — backward DP from princess to `(0, 0)` solves it in 10 lines!",
        ],
        "problems": [
            {"title": "Unique Paths", "slug": "unique-paths", "diff": "Medium", "mins": 10, "pattern": "1D-Rolled Grid Path Counting", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(M * N) time · O(N) space", "hint": "`vector<int> dp(n, 1);` and `dp[c] += dp[c - 1]` (or combinatorics `C(m+n-2, m-1)`)."},
            {"title": "Unique Paths II", "slug": "unique-paths-ii", "diff": "Medium", "mins": 12, "pattern": "Obstacle-Zeroed Rolling Row DP", "companies": ["JPMC", "Morgan Stanley", "Bloomberg"], "complexity": "O(R * C) time · O(C) space", "hint": "If `grid[r][c] == 1` set `dp[c] = 0`, else if `c > 0` `dp[c] += dp[c - 1]`."},
            {"title": "Minimum Path Sum", "slug": "minimum-path-sum", "diff": "Medium", "mins": 12, "pattern": "Min-Cost Grid DP", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(R * C) time · O(C) space", "hint": "Roll a single 1D row `dp[c] = grid[r][c] + min(dp[c], dp[c - 1])`."},
            {"title": "Triangle", "slug": "triangle", "diff": "Medium", "mins": 15, "pattern": "Bottom-Up Triangle Collapse", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(N^2) time · O(N) space", "hint": "Start from the bottom row and collapse upward `dp[j] = tri[r][j] + min(dp[j], dp[j+1])` — zero boundary checks needed!"},
            {"title": "Minimum Falling Path Sum", "slug": "minimum-falling-path-sum", "diff": "Medium", "mins": 15, "pattern": "3-Neighbor Diagonal Row DP", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N^2) time · O(N) space", "hint": "Transition from `{c - 1, c, c + 1}` of the previous row."},
            {"title": "Dungeon Game", "slug": "dungeon-game", "diff": "Hard", "mins": 25, "pattern": "Bottom-Right to Top-Left Threshold DP", "companies": ["Morgan Stanley", "Goldman Sachs", "Microsoft"], "complexity": "O(R * C) time · O(C) space", "hint": "`dp[r][c] = max(1, min(rightNeed, downNeed) - dungeon[r][c])` with base `minNeed = 1` outside the bottom-right exit."},
        ],
    },
    {
        "day": 40,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "0/1 Knapsack, Subset-Difference Reductions & Multi-Constraint DP",
        "overview": "Recognize disguised 0/1 knapsack problems (`+`/`-` signs -> `P = (S + target)/2`) and iterate capacity **backward** (`w = W..item`) so each item is used at most once.",
        "cpp_template": """// 1D 0/1 Knapsack (Backward Loop!) — or std::bitset<10001> for ultra-fast subset sum!
bitset<10005> bits;
bits[0] = 1;
for (int x : nums) bits |= (bits << x);
bool ok = bits[half];""",
        "pitfalls": [
            "Iterating capacity **forward** (`w = x..W`) allows reusing the same item multiple times (Unbounded Knapsack); 0/1 Knapsack MUST iterate **backward** (`w = W` down to `x`)!",
            "In `Target Sum`, check `(total + target) % 2 != 0 || abs(target) > total` -> return `0` immediately.",
        ],
        "problems": [
            {"title": "Partition Equal Subset Sum", "slug": "partition-equal-subset-sum", "diff": "Medium", "mins": 15, "pattern": "0/1 Subset-Sum (`std::bitset`)", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N * S / 64) bitset · O(S) space", "hint": "`bitset<10001> b; b[0] = 1; for (int x : nums) b |= (b << x);` solves `N=200, sum=20000` in 0ms!"},
            {"title": "Target Sum", "slug": "target-sum", "diff": "Medium", "mins": 18, "pattern": "Algebraic Reduction `P - N = T => P = (S + T)/2`", "companies": ["JPMC", "Meta", "Google"], "complexity": "O(N * P) time · O(P) space", "hint": "Count subsets summing to `P = (total + target) / 2` via backward 1D `dp[w] += dp[w - x]` (works cleanly even when `x == 0`!)."},
            {"title": "Last Stone Weight II", "slug": "last-stone-weight-ii", "diff": "Medium", "mins": 18, "pattern": "Minimize `|S - 2*P|` Partition", "companies": ["JPMC", "Google"], "complexity": "O(N * S) time · O(S) space", "hint": "Smashing stones is equivalent to assigning `+`/`-` signs! Find largest reachable subset sum `p <= total / 2` and return `total - 2 * p`."},
            {"title": "Ones and Zeroes", "slug": "ones-and-zeroes", "diff": "Medium", "mins": 20, "pattern": "2D-Capacity 0/1 Knapsack", "companies": ["Morgan Stanley", "Google"], "complexity": "O(K * M * N) time · O(M * N) space", "hint": "Sweep BOTH `i = m..z` and `j = n..o` backward for each binary string."},
            {"title": "Profitable Schemes", "slug": "profitable-schemes", "diff": "Hard", "mins": 28, "pattern": "Clamped-Dimension 2D 0/1 Knapsack", "companies": ["Google", "DE Shaw", "Morgan Stanley"], "complexity": "O(K * N * P) time · O(N * P) space", "hint": "Clamp profit index at `min(minProfit, p + gain)` so the profit dimension stays bounded by `minProfit <= 100` instead of `sum(profit)`!"},
            {"title": "Tallest Billboard", "slug": "tallest-billboard", "diff": "Hard", "mins": 30, "pattern": "Difference-Indexed DP `dp[diff] = tallerRod`", "companies": ["Google", "Amazon"], "complexity": "O(N * sum) time · O(sum) space", "hint": "Let `dp[d]` be the max taller-support height when the two supports differ by `d`; transition to `d + r` and `abs(d - r)`."},
        ],
    },
    {
        "day": 41,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Unbounded Knapsack — Combinations vs Ordered Permutations",
        "overview": "CRITICAL INTERVIEW DISTINCTION: **Items outer, Sum inner** counts unordered *combinations* (`Coin Change II`), whereas **Sum outer, Items inner** counts ordered *permutations* (`Combination Sum IV`)!",
        "cpp_template": """// COMBINATIONS (order doesn't matter): Coins OUTER, Amount INNER (forward!)
for (int c : coins)
    for (int a = c; a <= amount; ++a) ways[a] += ways[a - c];

// PERMUTATIONS (order matters): Amount OUTER, Numbers INNER
for (int a = 1; a <= target; ++a)
    for (int x : nums) if (a >= x) perms[a] += perms[a - x];""",
        "pitfalls": [
            "Swapping outer/inner loop order between `Coin Change II` and `Combination Sum IV` is one of the most frequently tested DP subtleties in Morgan Stanley & JPMC technical rounds!",
            "Use `unsigned int` (or guard intermediate overflow) in `Combination Sum IV` where unreachable intermediates in C++ can exceed `INT_MAX`.",
        ],
        "problems": [
            {"title": "Coin Change", "slug": "coin-change", "diff": "Medium", "mins": 15, "pattern": "Min-Count Unbounded Knapsack", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N * A) time · O(A) space", "hint": "Initialize `vector<int> dp(amount + 1, amount + 1); dp[0] = 0;` (`amount + 1` avoids `INT_MAX + 1` overflow!)."},
            {"title": "Coin Change II", "slug": "coin-change-ii", "diff": "Medium", "mins": 15, "pattern": "Unordered Combinations (Coins Outer)", "companies": ["JPMC", "Morgan Stanley", "Bloomberg"], "complexity": "O(N * A) time · O(A) space", "hint": "Outer loop over `coins`, inner forward loop `a = c..amount` using `unsigned long long`."},
            {"title": "Combination Sum IV", "slug": "combination-sum-iv", "diff": "Medium", "mins": 15, "pattern": "Ordered Sequences (Target Outer)", "companies": ["Google", "JPMC", "Meta"], "complexity": "O(T * N) time · O(T) space", "hint": "Outer loop `a = 1..target`, inner loop over `nums`; store `vector<unsigned int> dp` to avoid signed overflow on dead branches."},
            {"title": "Minimum Cost For Tickets", "slug": "minimum-cost-for-tickets", "diff": "Medium", "mins": 18, "pattern": "Calendar Window Jump DP", "companies": ["JPMC", "Grab", "Amazon"], "complexity": "O(365) time · O(365) space", "hint": "For travel days `dp[d] = min({dp[d-1]+c1, dp[max(0,d-7)]+c7, dp[max(0,d-30)]+c30})`, else `dp[d] = dp[d-1]`."},
            {"title": "Integer Break", "slug": "integer-break", "diff": "Medium", "mins": 15, "pattern": "Multiplicative Split DP / Greedy-3s", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N^2) DP / O(log N) math", "hint": "`dp[i] = max(dp[i], j * max(i - j, dp[i - j]))` (remember `i - j` itself doesn't HAVE to be broken further!)."},
        ],
    },
    {
        "day": 42,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Two-String DP — LCS, Edit Distance & Palindromes",
        "overview": "Align prefixes `(i, j)` of two strings in O(M * N) time and compress memory to `O(min(M, N))` using a single rolling row + diagonal `prevDiag` scalar.",
        "cpp_template": """// Space-Optimized 1D LCS in O(M * N) time, O(N) space
vector<int> dp(m + 1, 0);
for (int i = 1; i <= n; ++i) {
    int prevDiag = 0;
    for (int j = 1; j <= m; ++j) {
        int tmp = dp[j];
        dp[j] = (a[i - 1] == b[j - 1]) ? prevDiag + 1 : max(dp[j], dp[j - 1]);
        prevDiag = tmp;
    }
}""",
        "pitfalls": [
            "Center-expansion (`2*N - 1` odd & even centers) solves `Longest Palindromic Substring` & `Palindromic Substrings` in **O(1) space**, beating O(N^2)-space 2D DP tables!",
        ],
        "problems": [
            {"title": "Longest Common Subsequence", "slug": "longest-common-subsequence", "diff": "Medium", "mins": 15, "pattern": "2-Prefix Match/Skip DP", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(M * N) time · O(min(M, N)) space", "hint": "Practice the 10-line `O(min(M, N))`-space `prevDiag` rolling array version!"},
            {"title": "Longest Palindromic Subsequence", "slug": "longest-palindromic-subsequence", "diff": "Medium", "mins": 15, "pattern": "Interval `[l..r]` DP (or `LCS(s, rev(s))`)", "companies": ["JPMC", "Morgan Stanley", "LinkedIn"], "complexity": "O(N^2) time · O(N) space", "hint": "Iterate `l` from `n - 1` down to `0` and `r` from `l + 1` up to `n - 1` so `dp[l+1][r-1]` is already computed."},
            {"title": "Longest Palindromic Substring", "slug": "longest-palindromic-substring", "diff": "Medium", "mins": 15, "pattern": "Odd/Even Center Expansion", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N^2) time · O(1) space", "hint": "Expand `(i, i)` and `(i, i + 1)` outward for every `i`; store `(bestStart, bestLen)` without allocating substrings inside the loop!"},
            {"title": "Palindromic Substrings", "slug": "palindromic-substrings", "diff": "Medium", "mins": 12, "pattern": "Center-Expansion Counter", "companies": ["JPMC", "Meta"], "complexity": "O(N^2) time · O(1) space", "hint": "Every valid expansion step `(l--, r++)` adds `+1` to the palindrome count."},
            {"title": "Edit Distance", "slug": "edit-distance", "diff": "Medium", "mins": 20, "pattern": "Insert / Delete / Replace Levenshtein DP", "companies": ["Morgan Stanley", "JPMC", "Google"], "complexity": "O(M * N) time · O(N) space", "hint": "Base case `dp[0][j] = j, dp[i][0] = i`; on mismatch `1 + min({dp[i-1][j], dp[i][j-1], dp[i-1][j-1]})`."},
            {"title": "Distinct Subsequences", "slug": "distinct-subsequences", "diff": "Hard", "mins": 22, "pattern": "1D Backward Subsequence-Count DP", "companies": ["Google", "Morgan Stanley", "Bloomberg"], "complexity": "O(M * N) time · O(N) space", "hint": "`vector<unsigned long long> dp(m + 1, 0); dp[0] = 1;` — for each char `c` in `s`, sweep `j = m..1` backward adding `dp[j - 1]` when `c == t[j - 1]`!"},
        ],
    },
    {
        "day": 43,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Advanced String DP — Segmentation, Interleaving & Regex/Wildcard",
        "overview": "Handle Kleene star `'*'` cleanly by splitting zero-occurrences vs one-or-more occurrences (`dp[i][j-2] || (match && dp[i-1][j])`) so inner loops stay O(1).",
        "cpp_template": """// Regex '*' Transition (pattern[j-1] == '*', preceded by pattern[j-2]):
// 1) Zero occurrences of `x*`: dp[i][j - 2]
// 2) >=1 occurrences of `x*`:  firstMatch(s[i-1], p[j-2]) && dp[i - 1][j]""",
        "pitfalls": [
            "Initialize empty-string row `dp[0][j]` carefully for patterns like `\"a*b*c*\"` (regex) or `\"***\"` (wildcard), which CAN match an empty string `\"\"`!",
        ],
        "problems": [
            {"title": "Word Break", "slug": "word-break", "diff": "Medium", "mins": 15, "pattern": "Bounded-MaxWordLen Prefix DP", "companies": ["JPMC", "Morgan Stanley", "Amazon", "Google"], "complexity": "O(N * L_max) time · O(N + |dict|) space", "hint": "Only check `j` within `[max(0, i - maxWordLen), i - 1]` instead of all `0..i-1`!"},
            {"title": "Word Break II", "slug": "word-break-ii", "diff": "Hard", "mins": 22, "pattern": "Memoized Suffix Sentence Builder", "companies": ["Morgan Stanley", "Meta", "Bloomberg"], "complexity": "O(N * 2^N) output-sensitive", "hint": "Memoize `idx -> vector<string>` over `n <= 20` characters."},
            {"title": "Interleaving String", "slug": "interleaving-string", "diff": "Medium", "mins": 20, "pattern": "1D Grid-Path String Merge DP", "companies": ["Morgan Stanley", "Apple", "Google"], "complexity": "O(M * N) time · O(N) space", "hint": "First check `|s1| + |s2| == |s3|`; `dp[i][j]` is reachable from `(i-1, j)` if `s1[i-1]==s3[i+j-1]` or `(i, j-1)` if `s2[j-1]==s3[i+j-1]`."},
            {"title": "Wildcard Matching", "slug": "wildcard-matching", "diff": "Hard", "mins": 25, "pattern": "Greedy Last-Star Backtrack (or 1D DP)", "companies": ["Morgan Stanley", "Google", "Two Sigma"], "complexity": "O(M + N) avg / O(M * N) worst · O(1) space", "hint": "On `'*'`, dp transition is simply `dp[i][j-1] || dp[i-1][j]` (or O(1)-space two-pointer `starIdx` / `matchIdx` backtrack!)."},
            {"title": "Regular Expression Matching", "slug": "regular-expression-matching", "diff": "Hard", "mins": 28, "pattern": "2-Char Token `x*` DP", "companies": ["Morgan Stanley", "Google", "Meta"], "complexity": "O(M * N) time · O(N) space", "hint": "Unlike wildcard `'*'`, regex `'*'` modifies `p[j - 2]`: combine `dp[i][j - 2]` (0 copies) with `charMatch && dp[i - 1][j]` (consume 1 char, keep `x*` active)."},
        ],
    },
    {
        "day": 44,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Patience-Sorting LIS `O(N log N)` & Weighted Interval DP",
        "overview": "Upgrade `O(N^2)` sequence DP to `O(N log N)` via `lower_bound` tails or binary-searched non-overlapping interval predecessors.",
        "cpp_template": """// O(N log N) Longest Increasing Subsequence (strict < -> lower_bound; <= -> upper_bound)
vector<int> tails;
for (int x : nums) {
    auto it = lower_bound(tails.begin(), tails.end(), x);
    if (it == tails.end()) tails.push_back(x);
    else *it = x;
}
return (int)tails.size();""",
        "pitfalls": [
            "In `Russian Doll Envelopes`, sort by `width ASC` and **`height DESC`** on width ties! That prevents picking two envelopes of the same width during 1D LIS on heights.",
        ],
        "problems": [
            {"title": "Longest Increasing Subsequence", "slug": "longest-increasing-subsequence", "diff": "Medium", "mins": 15, "pattern": "Patience Sorting `lower_bound` Tails", "companies": ["JPMC", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N log N) time · O(N) space", "hint": "`tails[k]` maintains the smallest possible ending value of an increasing subsequence of length `k + 1`."},
            {"title": "Number of Longest Increasing Subsequence", "slug": "number-of-longest-increasing-subsequence", "diff": "Medium", "mins": 22, "pattern": "Dual Array `(len[i], cnt[i])` DP", "companies": ["Morgan Stanley", "Amazon"], "complexity": "O(N^2) time · O(N) space", "hint": "When `len[j] + 1 > len[i]`, reset `len[i] = len[j] + 1, cnt[i] = cnt[j]`; when `len[j] + 1 == len[i]`, accumulate `cnt[i] += cnt[j]`."},
            {"title": "Largest Divisible Subset", "slug": "largest-divisible-subset", "diff": "Medium", "mins": 20, "pattern": "Sort + Divisibility Chain + Parent Pointer", "companies": ["Google", "Amazon"], "complexity": "O(N^2) time · O(N) space", "hint": "After sorting, `a | b` and `b | c` guarantees `a | c`, so divisibility reduces to LIS with `parent[i]` reconstruction!"},
            {"title": "Longest String Chain", "slug": "longest-string-chain", "diff": "Medium", "mins": 18, "pattern": "Sort by Length + 1-Char Deletion Hash DP", "companies": ["JPMC", "Google", "Two Sigma"], "complexity": "O(N * L^2) time · O(N * L) space", "hint": "Sort words by `w.size()`; for each word try deleting each of its `L` characters and look up `dp[pred] + 1` in an `unordered_map`."},
            {"title": "Russian Doll Envelopes", "slug": "russian-doll-envelopes", "diff": "Hard", "mins": 22, "pattern": "2D `(w ASC, h DESC)` Sort + `O(N log N)` LIS", "companies": ["Morgan Stanley", "Google", "Uber"], "complexity": "O(N log N) time · O(N) space", "hint": "`N = 10^5` forces `O(N log N)`: sort `(w1 != w2 ? w1 < w2 : h1 > h2)` then run `lower_bound` LIS on `h`!"},
            {"title": "Maximum Profit in Job Scheduling", "slug": "maximum-profit-in-job-scheduling", "diff": "Hard", "mins": 25, "pattern": "Sort by End Time + Binary Search Weighted DP", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Airbnb"], "complexity": "O(N log N) time · O(N) space", "hint": "High-frequency OA classic! Sort jobs by `endTime`, find latest job ending `<= start_i` via `upper_bound`, and take `max(dp[i-1], profit_i + dp[prev])`."},
        ],
    },
    {
        "day": 45,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Stock-Trading State-Machine DP (The Investment-Bank Special!)",
        "overview": "Every JPMC, Morgan Stanley & Nomura candidate MUST master the unified stock state machine: track maximum cash while `flat` vs while `holding` 1 share across `k` transactions, fees, or cooldowns!",
        "cpp_template": """// Unified K-Transaction Stock State Machine in O(N * K) time, O(K) space
vector<int> buy(k + 1, INT_MIN / 2), sell(k + 1, 0);
for (int price : prices) {
    for (int t = 1; t <= k; ++t) {
        buy[t]  = max(buy[t],  sell[t - 1] - price);
        sell[t] = max(sell[t], buy[t] + price);
    }
}
return sell[k];""",
        "pitfalls": [
            "Initialize `hold / buy` states to `INT_MIN / 2` (or `-prices[0]`), NEVER `INT_MIN` (`INT_MIN - price` underflows in C++!).",
        ],
        "problems": [
            {"title": "Best Time to Buy and Sell Stock II", "slug": "best-time-to-buy-and-sell-stock-ii", "diff": "Medium", "mins": 10, "pattern": "Unlimited Transactions / Positive Delta Sum", "companies": ["JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Capture every upward tick `max(0, prices[i] - prices[i - 1])`."},
            {"title": "Best Time to Buy and Sell Stock with Transaction Fee", "slug": "best-time-to-buy-and-sell-stock-with-transaction-fee", "diff": "Medium", "mins": 15, "pattern": "2-State `(cash, hold)` Machine", "companies": ["JPMC", "Morgan Stanley", "Citadel"], "complexity": "O(N) time · O(1) space", "hint": "`int prevCash = cash; cash = max(cash, hold + p - fee); hold = max(hold, prevCash - p);`."},
            {"title": "Best Time to Buy and Sell Stock with Cooldown", "slug": "best-time-to-buy-and-sell-stock-with-cooldown", "diff": "Medium", "mins": 18, "pattern": "3-State `(hold, soldToday, rest)` Machine", "companies": ["Morgan Stanley", "JPMC", "Google"], "complexity": "O(N) time · O(1) space", "hint": "Buying transitions ONLY from `rest` (`hold = max(prevHold, prevRest - p)`), while `soldToday = prevHold + p` flows into `rest` next day."},
            {"title": "Best Time to Buy and Sell Stock III", "slug": "best-time-to-buy-and-sell-stock-iii", "diff": "Hard", "mins": 20, "pattern": "4-Scalar `(buy1, sell1, buy2, sell2)` Machine", "companies": ["Morgan Stanley", "JPMC", "Nomura", "Two Sigma"], "complexity": "O(N) time · O(1) space", "hint": "4 lines per price: `b1=max(b1,-p); s1=max(s1,b1+p); b2=max(b2,s1-p); s2=max(s2,b2+p);`."},
            {"title": "Best Time to Buy and Sell Stock IV", "slug": "best-time-to-buy-and-sell-stock-iv", "diff": "Hard", "mins": 22, "pattern": "General K-Transaction State Machine", "companies": ["Morgan Stanley", "Goldman Sachs", "Nomura", "DE Shaw"], "complexity": "O(N * K) time · O(K) space", "hint": "If `k >= n / 2`, shortcut to unlimited-transaction O(N) delta sum; else run the `buy[1..k]` / `sell[1..k]` loop."},
        ],
    },
    {
        "day": 46,
        "phase": "Phase 7 · Dynamic Programming Mastery",
        "title": "Interval DP (Think Last Action!) & Subset Bitmask DP",
        "overview": "In `Burst Balloons`, choosing the *first* balloon splits the array into dependent neighbors, whereas choosing the **LAST** balloon `k` to burst inside `(l, r)` keeps subproblems `(l, k)` and `(k, r)` 100% independent!",
        "cpp_template": """// Interval DP iterating by increasing span length `len`
for (int len = 2; len < m; ++len) {
    for (int l = 0; l + len < m; ++l) {
        int r = l + len;
        for (int k = l + 1; k < r; ++k)
            dp[l][r] = max(dp[l][r], dp[l][k] + dp[k][r] + a[l] * a[k] * a[r]);
    }
}""",
        "pitfalls": [
            "Always iterate Interval DP by **increasing interval length `len = r - l`** (or `l` decreasing, `r` increasing), never `l = 0..n, r = l..n`!",
        ],
        "problems": [
            {"title": "Partition Array for Maximum Sum", "slug": "partition-array-for-maximum-sum", "diff": "Medium", "mins": 18, "pattern": "Bounded-K Block Partition DP", "companies": ["JPMC", "Amazon"], "complexity": "O(N * K) time · O(N) space", "hint": "At `i`, look back `len = 1..min(k, i)` tracking `curMax` and transition `dp[i - len] + curMax * len`."},
            {"title": "Can I Win", "slug": "can-i-win", "diff": "Medium", "mins": 22, "pattern": "Minimax Bitmask Memoization (`2^20`)", "companies": ["Morgan Stanley", "LinkedIn", "Google"], "complexity": "O(N * 2^N) time · O(2^N) space", "hint": "`remSum` is uniquely determined by `usedMask`, so memoize ONLY on `uint32_t mask` (`vector<int8_t> memo(1 << n, -1)`), plus check `n*(n+1)/2 < desiredTotal`!"},
            {"title": "Partition to K Equal Sum Subsets", "slug": "partition-to-k-equal-sum-subsets", "diff": "Medium", "mins": 25, "pattern": "Subset Bitmask DP (`curBucketSum[mask]`)", "companies": ["Morgan Stanley", "JPMC", "LinkedIn"], "complexity": "O(N * 2^N) time · O(2^N) space", "hint": "Sort descending; let `dp[mask]` be `(currentBucketFill % target)` (`-1` if unreachable) — adding `a[i]` is valid iff `dp[mask] + a[i] <= target`!"},
            {"title": "Minimum Cost to Cut a Stick", "slug": "minimum-cost-to-cut-a-stick", "diff": "Hard", "mins": 25, "pattern": "Sentinel-Padded `[0, cuts..., n]` Interval DP", "companies": ["JPMC", "Google", "Amazon"], "complexity": "O(C^3) time · O(C^2) space", "hint": "Pad `cuts` with `0` and `n`, sort, then `dp[l][r] = (c[r] - c[l]) + min_k(dp[l][k] + dp[k][r])` over `C <= 102` points!"},
            {"title": "Burst Balloons", "slug": "burst-balloons", "diff": "Hard", "mins": 30, "pattern": "Reverse-Time 'Last Balloon' Interval DP", "companies": ["Morgan Stanley", "Goldman Sachs", "Google", "DE Shaw"], "complexity": "O(N^3) time · O(N^2) space", "hint": "Pad with virtual `[1, nums..., 1]`; pick the **last** balloon `k` popped in open interval `(l, r)`, whose neighbors at that moment are guaranteed to be `a[l]` and `a[r]`!"},
        ],
    },

    # ==================== PHASE 8: ADVANCED STRINGS, FENWICK/SEGMENT TREES & MATH (DAYS 47-51) ====================
    {
        "day": 47,
        "phase": "Phase 8 · String Algorithms, Range Trees & Math",
        "title": "KMP Prefix Function (`pi`), Rolling Hash & Palindrome Borders",
        "overview": "KMP's `pi[i]` (longest proper prefix of `s[0..i]` that is also a suffix) runs in strict O(N) deterministic time — immune to single-mod rolling-hash collisions!",
        "cpp_template": """// KMP Prefix Function (LPS) in 9 lines — strict O(N)
vector<int> prefix_function(const string& s) {
    int n = (int)s.size();
    vector<int> pi(n, 0);
    for (int i = 1; i < n; ++i) {
        int j = pi[i - 1];
        while (j > 0 && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) ++j;
        pi[i] = j;
    }
    return pi;
}""",
        "pitfalls": [
            "When concatenating `s + '#' + rev(s)` for `Shortest Palindrome`, you MUST insert a separator `'#'` so a prefix-suffix match never crosses `|s|`!",
        ],
        "problems": [
            {"title": "Find the Index of the First Occurrence in a String", "slug": "find-the-index-of-the-first-occurrence-in-a-string", "diff": "Easy", "mins": 15, "pattern": "KMP Pattern Matching", "companies": ["JPMC", "Microsoft"], "complexity": "O(N + M) time · O(M) space", "hint": "Build `pi` on `needle` (or `needle + '#' + haystack`) to guarantee worst-case linear matching."},
            {"title": "Repeated String Match", "slug": "repeated-string-match", "diff": "Medium", "mins": 15, "pattern": "Ceiling Repeat Bound (`q` or `q + 1`)", "companies": ["Google", "Amazon"], "complexity": "O(|A| + |B|) time with KMP", "hint": "Repeat `a` enough times to reach `>= |b|` (`q` copies); only `q` or `q + 1` copies ever need to be checked!"},
            {"title": "Longest Happy Prefix", "slug": "longest-happy-prefix", "diff": "Hard", "mins": 15, "pattern": "Direct KMP `pi.back()`", "companies": ["Morgan Stanley", "Google"], "complexity": "O(N) time · O(N) space", "hint": "By definition of KMP's prefix function, the answer is literally `s.substr(0, prefix_function(s).back())`!"},
            {"title": "Shortest Palindrome", "slug": "shortest-palindrome", "diff": "Hard", "mins": 22, "pattern": "KMP on `s + '#' + rev(s)`", "companies": ["Google", "Morgan Stanley"], "complexity": "O(N) time · O(N) space", "hint": "Find the longest palindromic prefix of `s` via `L = prefix_function(s + '#' + rev).back()`, then prepend `rev(s.substr(L))`."},
            {"title": "Longest Duplicate Substring", "slug": "longest-duplicate-substring", "diff": "Hard", "mins": 30, "pattern": "Binary Search Length + Rabin-Karp Rolling Hash", "companies": ["Google", "DE Shaw", "Amazon"], "complexity": "O(N log N) time · O(N) space", "hint": "Binary search length `L`; verify duplicates of length `L` using 64-bit double-hash (or hash -> start-index bucket verification)."},
        ],
    },
    {
        "day": 48,
        "phase": "Phase 8 · String Algorithms, Range Trees & Math",
        "title": "Fenwick Tree (BIT), Coordinate Compression & Inversion Counting",
        "overview": "A 12-line Fenwick Tree + coordinate compression (`sort` + `unique` + `lower_bound`) crushes the toughest Quant / Morgan Stanley / DE Shaw OA range-count problems!",
        "cpp_template": """struct BIT {
    int n; vector<int> bit;
    BIT(int n) : n(n), bit(n + 1, 0) {}
    void add(int i, int v) { for (++i; i <= n; i += i & -i) bit[i] += v; } // 0-indexed API
    int sum(int i) const { int s = 0; for (++i; i > 0; i -= i & -i) s += bit[i]; return s; }
};""",
        "pitfalls": [
            "Fenwick internal indexing MUST start at `1` (`++i` inside `add`/`sum`), because `0 += 0 & -0` loops forever!",
            "In `Reverse Pairs`, test `nums[i] > 2LL * nums[j]` (`2LL` prevents signed overflow when `nums[j] == INT_MAX`!).",
        ],
        "problems": [
            {"title": "Range Sum Query - Mutable", "slug": "range-sum-query-mutable", "diff": "Medium", "mins": 18, "pattern": "Point-Update Range-Sum Fenwick Tree", "companies": ["Morgan Stanley", "Google", "Bloomberg"], "complexity": "O(log N) update/query · O(N) space", "hint": "On `update(i, val)`, add `delta = val - arr[i]` into the BIT and overwrite `arr[i] = val`."},
            {"title": "My Calendar III", "slug": "my-calendar-iii", "diff": "Hard", "mins": 18, "pattern": "Dynamic Map Sweep / Lazy Segment Tree", "companies": ["Google", "JPMC"], "complexity": "O(N) per book with `map<int,int>`", "hint": "`delta[start]++; delta[end]--;` in `std::map` (or dynamic lazy segment tree for `O(log C)` per booking)."},
            {"title": "Count of Smaller Numbers After Self", "slug": "count-of-smaller-numbers-after-self", "diff": "Hard", "mins": 25, "pattern": "Right-to-Left Sweep + Compressed BIT", "companies": ["Morgan Stanley", "Google", "DE Shaw", "Amazon"], "complexity": "O(N log N) time · O(N) space", "hint": "Coordinate-compress `nums`, sweep right-to-left querying `bit.sum(rank - 1)` then `bit.add(rank, 1)`."},
            {"title": "Reverse Pairs", "slug": "reverse-pairs", "diff": "Hard", "mins": 25, "pattern": "Divide & Conquer Merge Count (or BIT)", "companies": ["Morgan Stanley", "Google", "Amazon"], "complexity": "O(N log N) time · O(N) space", "hint": "During merge sort on `[l..mid]` and `[mid+1..r]`, count `a[i] > 2LL * a[j]` with a monotonic two-pointer scan *before* `inplace_merge`!"},
            {"title": "Create Sorted Array through Instructions", "slug": "create-sorted-array-through-instructions", "diff": "Hard", "mins": 22, "pattern": "Value-Domain Fenwick Tree (`10^5`)", "companies": ["JPMC", "Morgan Stanley", "Robinhood"], "complexity": "O(N log M) time · O(M) space", "hint": "Classic HackerRank/CodeVue OA problem! For each `x`, `strictLess = bit.sum(x - 1)` and `strictGreater = insertedSoFar - bit.sum(x)`."},
        ],
    },
    {
        "day": 49,
        "phase": "Phase 8 · String Algorithms, Range Trees & Math",
        "title": "Ordered `std::set`/`multiset`, Skyline Sweep & Offline Queries",
        "overview": "Sort queries offline alongside intervals (`Minimum Interval to Include Each Query`) and maintain active heights/intervals in `std::set` or `priority_queue`.",
        "cpp_template": """// Offline Query Sorting + Min-Heap Sweep
// Sort intervals by left ASC, sort queries (qVal, origIdx) ASC:
for (auto [q, id] : queries) {
    while (i < n && iv[i][0] <= q)
        pq.push({iv[i][1] - iv[i][0] + 1, iv[i][1]}), ++i;
    while (!pq.empty() && pq.top().second < q) pq.pop();
    ans[id] = pq.empty() ? -1 : pq.top().first;
}""",
        "pitfalls": [
            "Never call `std::lower_bound(s.begin(), s.end(), x)` on a `std::set`/`multiset` (that's `O(N)` linear scan on non-random-access iterators!) — ALWAYS call member `s.lower_bound(x)` (`O(log N)`)!",
        ],
        "problems": [
            {"title": "Data Stream as Disjoint Intervals", "slug": "data-stream-as-disjoint-intervals", "diff": "Hard", "mins": 22, "pattern": "`std::map<int, int>` Interval Coalescing", "companies": ["Morgan Stanley", "Google"], "complexity": "O(log N) addNum", "hint": "Store disjoint `[L -> R]` in `map<int,int>`, look up `upper_bound(val)` and its predecessor to merge `R + 1 == val` and `val + 1 == nextL`."},
            {"title": "Contains Duplicate III", "slug": "contains-duplicate-iii", "diff": "Hard", "mins": 22, "pattern": "Bucket Hashing `O(N)` (or Sliding `std::set`)", "companies": ["JPMC", "Goldman Sachs", "Airbnb"], "complexity": "O(N) bucket / O(N log K) set", "hint": "Sliding `set<long long>` of size `indexDiff`: check `auto it = win.lower_bound((long long)x - valueDiff)` and `*it <= (long long)x + valueDiff`."},
            {"title": "Minimum Interval to Include Each Query", "slug": "minimum-interval-to-include-each-query", "diff": "Hard", "mins": 25, "pattern": "Offline Sorted Queries + Size Min-Heap", "companies": ["Google", "DE Shaw", "JPMC"], "complexity": "O((N + Q) log N + Q log Q) time", "hint": "Sort intervals by `left` and `(query, idx)` ascending; push intervals with `left <= q` into a `(len, right)` min-heap and lazily pop `right < q`."},
            {"title": "The Skyline Problem", "slug": "the-skyline-problem", "diff": "Hard", "mins": 30, "pattern": "Critical-X Event Sweep + Active Max-Heap", "companies": ["Morgan Stanley", "Google", "Microsoft"], "complexity": "O(N log N) time · O(N) space", "hint": "Sort x-events (`(L, -H)` enters before `(R, +H)` exits, taller enters first); emit key point whenever max active height changes."},
            {"title": "Count of Range Sum", "slug": "count-of-range-sum", "diff": "Hard", "mins": 30, "pattern": "Prefix Sums + Merge-Sort Two-Pointer Window", "companies": ["Google", "DE Shaw"], "complexity": "O(N log N) time · O(N) space", "hint": "Run merge sort on `long long prefix[0..n]`: for each left prefix `P[i]`, maintain monotonic right pointers `[j1, j2)` where `lower <= P[j] - P[i] <= upper`."},
        ],
    },
    {
        "day": 50,
        "phase": "Phase 8 · String Algorithms, Range Trees & Math",
        "title": "Number Theory, Sieve, GCD & Optimal-Play Game Theory",
        "overview": "Quantitative & bank interview staples: Sieve of Eratosthenes (`i * i <= n` starting inner multiples at `i * i`), `std::gcd`, and minimax score-differential DP.",
        "cpp_template": """// Fast Odd-Only / Standard Sieve of Eratosthenes
vector<uint8_t> isPrime(n, 1);
for (int i = 2; 1LL * i * i < n; ++i)
    if (isPrime[i])
        for (int j = i * i; j < n; j += i) isPrime[j] = 0;""",
        "pitfalls": [
            "Avoid `vector<bool>` in hot inner loops like Sieve — `vector<uint8_t>` avoids bit-packing overhead and runs 2–3x faster!",
        ],
        "problems": [
            {"title": "Greatest Common Divisor of Strings", "slug": "greatest-common-divisor-of-strings", "diff": "Easy", "mins": 10, "pattern": "`s1 + s2 == s2 + s1` + `std::gcd`", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(|S1| + |S2|) time", "hint": "A common base exists iff `s1 + s2 == s2 + s1`, in which case its length is `std::gcd(s1.size(), s2.size())`!"},
            {"title": "Count Primes", "slug": "count-primes", "diff": "Medium", "mins": 15, "pattern": "Sieve of Eratosthenes", "companies": ["JPMC", "Morgan Stanley", "Capital One"], "complexity": "O(N log log N) time · O(N) space", "hint": "Start crossing out multiples at `i * i` (smaller multiples were already crossed out by smaller prime factors)."},
            {"title": "Ugly Number II", "slug": "ugly-number-ii", "diff": "Medium", "mins": 15, "pattern": "3-Pointer `(p2, p3, p5)` Merge DP", "companies": ["Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(N) space", "hint": "`u[i] = min({2*u[p2], 3*u[p3], 5*u[p5]})`; advance ALL pointers matching `u[i]` (using three `if`s, NOT `else if`, to dedup `6 = 2*3`!)."},
            {"title": "Predict the Winner", "slug": "predict-the-winner", "diff": "Medium", "mins": 18, "pattern": "Minimax Score-Difference Interval DP", "companies": ["Morgan Stanley", "Nomura", "Goldman Sachs"], "complexity": "O(N^2) time · O(N) space", "hint": "Classic Quant interview question! `dp[l][r] = max(nums[l] - dp[l+1][r], nums[r] - dp[l][r-1])`; P1 wins/ties iff `dp[0][n-1] >= 0`."},
            {"title": "Stone Game", "slug": "stone-game", "diff": "Medium", "mins": 10, "pattern": "Parity Coloring Invariant", "companies": ["JPMC", "Nomura", "Jane Street"], "complexity": "O(1) math / O(N^2) DP", "hint": "With an **even** number of piles and odd total sum, P1 can force taking either ALL even-indexed piles or ALL odd-indexed piles — P1 ALWAYS wins!"},
            {"title": "Chalkboard XOR Game", "slug": "chalkboard-xor-game", "diff": "Hard", "mins": 20, "pattern": "Symmetry / Parity Sprague-Grundy Invariant", "companies": ["DE Shaw", "Quant Interviews"], "complexity": "O(N) time · O(1) space", "hint": "Alice wins immediately if initial `xorAll == 0`, OR whenever `n % 2 == 0` (with even remaining numbers and `xor != 0`, at least one element isn't equal to `xor`, so erasing it leaves `newXor != 0`!)."},
        ],
    },
    {
        "day": 51,
        "phase": "Phase 8 · String Algorithms, Range Trees & Math",
        "title": "In-Place Matrix Encoding, Weighted Sampling & Reservoir Sampling",
        "overview": "Pack old & new 1-bit states into a single `int` (`bit 0 = old`, `bit 1 = new`), sample proportionally via prefix-sum `upper_bound`, and sample streams via `1/k` Reservoir Sampling.",
        "cpp_template": """// C++17 Weighted Random Sampling (mt19937 + Prefix Sums)
mt19937 rng(random_device{}());
// pickIndex():
int r = uniform_int_distribution<int>(1, pref.back())(rng);
return (int)(lower_bound(pref.begin(), pref.end(), r) - pref.begin());""",
        "pitfalls": [
            "Prefer `std::mt19937` + `uniform_int_distribution` over legacy `rand() % N` (`RAND_MAX` on Windows MSVC is only `32767`, breaking large prefix-weight ranges!).",
        ],
        "problems": [
            {"title": "Rotate Image", "slug": "rotate-image", "diff": "Medium", "mins": 12, "pattern": "Transpose + Reverse Each Row", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N^2) time · O(1) space", "hint": "90-degree clockwise rotation = transpose across main diagonal (`swap(m[i][j], m[j][i])` for `j > i`) + `reverse` each row!"},
            {"title": "Game of Life", "slug": "game-of-life", "diff": "Medium", "mins": 18, "pattern": "2-Bit In-Place Cell Encoding", "companies": ["Morgan Stanley", "Goldman Sachs", "Dropbox"], "complexity": "O(R * C) time · O(1) space", "hint": "Read old neighbor state via `board[nr][nc] & 1`, write next state into bit 1 (`board[r][c] |= 2`), then shift `board[r][c] >>= 1` at the end."},
            {"title": "Robot Bounded In Circle", "slug": "robot-bounded-in-circle", "diff": "Medium", "mins": 15, "pattern": "1-Cycle Pose Vector Invariant", "companies": ["JPMC", "Goldman Sachs", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Frequent JPMC & Goldman OA question! Bounded iff after 1 pass the robot is back at `(0, 0)` OR NOT facing North (`dir != 0`)."},
            {"title": "Random Pick with Weight", "slug": "random-pick-with-weight", "diff": "Medium", "mins": 15, "pattern": "Prefix-Sum CDF + `lower_bound`", "companies": ["Morgan Stanley", "Meta", "Google"], "complexity": "O(N) init · O(log N) pick", "hint": "Build cumulative weights `pref`, draw uniform `r in [1, pref.back()]`, and return `lower_bound(pref, r) - pref.begin()`."},
            {"title": "Linked List Random Node", "slug": "linked-list-random-node", "diff": "Medium", "mins": 15, "pattern": "Algorithm R Reservoir Sampling", "companies": ["Google", "Quant Interviews"], "complexity": "O(N) getRandom · O(1) space", "hint": "At the `k`-th node (`1`-indexed), replace `chosen = curr->val` with probability `1 / k` (`rng() % k == 0`) — telescoping product proves exact `1 / N` uniformity!"},
        ],
    },

    # ==================== PHASE 9: TARGET COMPANY OA & INTERVIEW SPECIALS (DAYS 52-56) ====================
    {
        "day": 52,
        "phase": "Phase 9 · Target Bank Specials (JPMC · Morgan Stanley · Nomura)",
        "title": "JPMorgan Chase (JPMC) CodeVue / HackerRank OA Classics",
        "overview": "Actual recurring JPMC campus OA patterns: greedy frequency sorting, adjacent binary block counting, lexicographical palindrome edits, and fractional/unit knapsack.",
        "cpp_template": """// Count Binary Substrings in O(N) time, O(1) space (Adjacent Run-Lengths!)
int prevRun = 0, curRun = 1, ans = 0;
for (int i = 1; i < (int)s.size(); ++i) {
    if (s[i] == s[i - 1]) ++curRun;
    else { ans += min(prevRun, curRun); prevRun = curRun; curRun = 1; }
}
ans += min(prevRun, curRun);""",
        "pitfalls": [
            "JPMC CodeVue asks you to record a 1–2 minute video explaining your time/space complexity and trade-offs right after coding — practice stating the invariant out loud as you finish!",
        ],
        "problems": [
            {"title": "Minimum Absolute Difference", "slug": "minimum-absolute-difference", "diff": "Easy", "mins": 10, "pattern": "Sort + Adjacent Gap Pass", "companies": ["JPMC"], "complexity": "O(N log N) time · O(1) aux space", "hint": "Sort once; minimum gap can only occur between adjacent sorted elements `a[i] - a[i - 1]`."},
            {"title": "Count Binary Substrings", "slug": "count-binary-substrings", "diff": "Easy", "mins": 12, "pattern": "Consecutive Run-Length `min(prev, cur)`", "companies": ["JPMC", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "A block of `p` zeros followed by `c` ones contributes `min(p, c)` balanced substrings."},
            {"title": "Maximum Units on a Truck", "slug": "maximum-units-on-a-truck", "diff": "Easy", "mins": 10, "pattern": "Sort by Units-Per-Box Greedy", "companies": ["JPMC", "Amazon"], "complexity": "O(N log N) time · O(1) space", "hint": "Sort descending by `box[1]` (units per box) and take `min(truckSize, box[0])` greedily."},
            {"title": "Break a Palindrome", "slug": "break-a-palindrome", "diff": "Medium", "mins": 12, "pattern": "First Non-'a' in Left Half Greedy", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "One of JPMC's most famous OA questions! If `n == 1` return `\"\"`; change the first char in `[0 .. n/2 - 1]` that isn't `'a'` to `'a'`, else change `s[n - 1] = 'b'`!"},
            {"title": "Least Number of Unique Integers after K Removals", "slug": "least-number-of-unique-integers-after-k-removals", "diff": "Medium", "mins": 15, "pattern": "Erase Lowest-Frequency Counts First", "companies": ["JPMC", "Morgan Stanley"], "complexity": "O(N) bucket / O(N log N) sort", "hint": "Count frequencies, sort counts ascending (or bucket by frequency `1..n`), and burn `k` on the smallest counts first."},
            {"title": "Minimum Moves to Equal Array Elements II", "slug": "minimum-moves-to-equal-array-elements-ii", "diff": "Medium", "mins": 15, "pattern": "L1-Norm Median Optimality (`nth_element`)", "companies": ["JPMC", "Quant OAs"], "complexity": "O(N) avg time · O(1) space", "hint": "`sum |x_i - m|` is minimized at the **median**! Use `nth_element(a.begin(), a.begin() + n/2, a.end())` in O(N) average time."},
        ],
    },
    {
        "day": 53,
        "phase": "Phase 9 · Target Bank Specials (JPMC · Morgan Stanley · Nomura)",
        "title": "JPMorgan Chase (JPMC) Superday & Technical Round Favorites",
        "overview": "Superday interviewers focus heavily on clean OOP design (`Design Underground System`), remainder pairing (`% 60`), and linear-time string/parentheses cleanup.",
        "cpp_template": """// Modulo-K Pair Counting (Pairs Divisible by 60)
long long cnt[60] = {}, ans = 0;
for (int t : time) {
    int r = t % 60;
    int comp = (60 - r) % 60; // maps r=0 -> comp=0, r=20 -> comp=40!
    ans += cnt[comp];
    cnt[r]++;
}""",
        "pitfalls": [
            "Writing `comp = 60 - r` without `% 60` accesses `cnt[60]` out-of-bounds when `r == 0`! Always write `(60 - r) % 60`.",
        ],
        "problems": [
            {"title": "Next Greater Element I", "slug": "next-greater-element-i", "diff": "Easy", "mins": 12, "pattern": "Monotonic Stack + Precomputed Lookup Map", "companies": ["JPMC", "Bloomberg"], "complexity": "O(N + M) time · O(N) space", "hint": "Precompute next greater for every element of `nums2` in one monotonic-stack pass into an `unordered_map`."},
            {"title": "Pairs of Songs With Total Durations Divisible by 60", "slug": "pairs-of-songs-with-total-durations-divisible-by-60", "diff": "Medium", "mins": 12, "pattern": "Remainder Complement `(60 - r) % 60`", "companies": ["JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(1) (60 buckets) space", "hint": "Query `cnt[(60 - t % 60) % 60]` before `cnt[t % 60]++`; accumulate into `long long`."},
            {"title": "Group the People Given the Group Size They Belong To", "slug": "group-the-people-given-the-group-size-they-belong-to", "diff": "Medium", "mins": 12, "pattern": "Open-Bucket Flush on Size Match", "companies": ["JPMC"], "complexity": "O(N) time · O(N) space", "hint": "Append person `i` to `bucket[sz]`; whenever `bucket[sz].size() == sz`, `move` it into `ans` and clear."},
            {"title": "Minimum Remove to Make Valid Parentheses", "slug": "minimum-remove-to-make-valid-parentheses", "diff": "Medium", "mins": 18, "pattern": "2-Pass Balance Filter (O(1) Aux Stack)", "companies": ["JPMC", "Morgan Stanley", "Meta"], "complexity": "O(N) time · O(1) aux space", "hint": "Mark unmatched `')'` (`open == 0`) with `'*'` left-to-right, mark excess `'('` right-to-left, then `erase-remove` `'*'` in-place!"},
            {"title": "Design Underground System", "slug": "design-underground-system", "diff": "Medium", "mins": 20, "pattern": "Active Check-In Map + Route Aggregate Map", "companies": ["JPMC", "Bloomberg", "Morgan Stanley"], "complexity": "O(1) all ops · O(U + S^2) space", "hint": "Map `id -> {startStation, t0}` and `\"start#end\" -> {totalTime, tripCount}` (`'#'` delimiter prevents `\"a\"+\"bc\" == \"ab\"+\"c\"` collisions!)."},
        ],
    },
    {
        "day": 54,
        "phase": "Phase 9 · Target Bank Specials (JPMC · Morgan Stanley · Nomura)",
        "title": "Morgan Stanley OA & Low-Latency C++ Systems Round",
        "overview": "Morgan Stanley tests cache-friendly ring buffers (`Design Circular Queue`), Boyer-Moore voting, distinct-window subarray sums, and clean C++ memory/RAII awareness.",
        "cpp_template": """// Cache-Friendly Ring Buffer (Lock-Free / Low-Latency Queue Core)
struct RingQueue {
    vector<int> buf; int head = 0, sz = 0, cap;
    RingQueue(int k) : buf(k), cap(k) {}
    bool enQueue(int v) { if (sz == cap) return false; buf[(head + sz++) % cap] = v; return true; }
    bool deQueue()      { if (sz == 0) return false; head = (head + 1) % cap; --sz; return true; }
};""",
        "pitfalls": [
            "In Boyer-Moore `Majority Element II` (`> n/3`), you MUST verify actual counts of `cand1` and `cand2` in a second pass, and check `x == cand1` / `x == cand2` *before* checking `cnt1 == 0` / `cnt2 == 0`!",
        ],
        "problems": [
            {"title": "First Unique Character in a String", "slug": "first-unique-character-in-a-string", "diff": "Easy", "mins": 8, "pattern": "26-Slot Stack Array Frequency", "companies": ["Morgan Stanley", "Goldman Sachs", "JPMC"], "complexity": "O(N) time · O(1) space", "hint": "Use `int freq[26] = {};` on the stack — zero heap allocation."},
            {"title": "Design Circular Queue", "slug": "design-circular-queue", "diff": "Medium", "mins": 15, "pattern": "`(head + sz) % cap` Ring Buffer", "companies": ["Morgan Stanley", "Citadel"], "complexity": "O(1) all ops · O(K) contiguous space", "hint": "Tracking `(head, size)` avoids the classic `head == tail` empty-vs-full ambiguity cleanly!"},
            {"title": "Majority Element II", "slug": "majority-element-ii", "diff": "Medium", "mins": 18, "pattern": "2-Candidate Boyer-Moore Voting", "companies": ["Morgan Stanley", "Google"], "complexity": "O(N) time · O(1) space", "hint": "At most 2 elements can appear `> floor(n/3)` times; maintain two `(cand, cnt)` pairs + a verification pass."},
            {"title": "Find All Anagrams in a String", "slug": "find-all-anagrams-in-a-string", "diff": "Medium", "mins": 15, "pattern": "26-Bucket Sliding Window", "companies": ["Morgan Stanley", "JPMC", "Amazon"], "complexity": "O(|S|) time · O(1) space", "hint": "Compare `array<int, 26>` directly (`win == target` compiles to a tiny constant-size loop/memcmp in C++!) or track `matched == 26`."},
            {"title": "Longest Subarray of 1's After Deleting One Element", "slug": "longest-subarray-of-1s-after-deleting-one-element", "diff": "Medium", "mins": 15, "pattern": "At-Most-One-Zero Window (`r - l`)", "companies": ["Morgan Stanley", "Yandex"], "complexity": "O(N) time · O(1) space", "hint": "Keep at most 1 zero in `[l..r]`; since deleting 1 element is mandatory even on all-1s, length after deletion is simply `r - l`!"},
            {"title": "Maximum Sum of Distinct Subarrays With Length K", "slug": "maximum-sum-of-distinct-subarrays-with-length-k", "diff": "Medium", "mins": 18, "pattern": "Fixed-K Distinct Count + Running `long long` Sum", "companies": ["Morgan Stanley", "JPMC", "Amazon"], "complexity": "O(N) time · O(K) space", "hint": "Slide window of size `k` tracking `distinctCount` and `long long sum`; update `ans` whenever `r >= k - 1 && distinctCount == k`."},
        ],
    },
    {
        "day": 55,
        "phase": "Phase 9 · Target Bank Specials (JPMC · Morgan Stanley · Nomura)",
        "title": "Nomura & Global-Markets Quant-Tech Favorites",
        "overview": "Nomura & Global-Markets desk interviews blend prefix/difference range problems, multiplicative sliding windows, and Markov-chain probability DP (`Knight Probability`, `New 21 Game`).",
        "cpp_template": """// Sliding-Window Probability DP (New 21 Game in O(N) instead of O(N * maxPts)!)
vector<double> dp(n + 1, 0.0);
dp[0] = 1.0;
double winSum = (k > 0 ? 1.0 : 0.0), ans = (k == 0 ? 1.0 : 0.0);
for (int i = 1; i <= n; ++i) {
    dp[i] = winSum / maxPts;
    if (i < k) winSum += dp[i]; else ans += dp[i];
    if (i - maxPts >= 0 && i - maxPts < k) winSum -= dp[i - maxPts];
}""",
        "pitfalls": [
            "In `Subarray Product Less Than K`, check `if (k <= 1) return 0;` upfront because all elements are `>= 1` so `prod < 1` is impossible!",
        ],
        "problems": [
            {"title": "Corporate Flight Bookings", "slug": "corporate-flight-bookings", "diff": "Medium", "mins": 12, "pattern": "1D Difference Array (`1`-Indexed)", "companies": ["Nomura", "Goldman Sachs", "JPMC"], "complexity": "O(N + B) time · O(1) aux space", "hint": "`ans[first - 1] += seats; if (last < n) ans[last] -= seats;` followed by `partial_sum`."},
            {"title": "Maximum Points You Can Obtain from Cards", "slug": "maximum-points-you-can-obtain-from-cards", "diff": "Medium", "mins": 15, "pattern": "Complement Minimum Middle Window (`N - K`)", "companies": ["Nomura", "JPMC", "Google"], "complexity": "O(N) time · O(1) space", "hint": "Picking `k` cards from both ends leaves a contiguous unpicked middle subarray of length `n - k` — minimize that middle window sum!"},
            {"title": "Subarray Product Less Than K", "slug": "subarray-product-less-than-k", "diff": "Medium", "mins": 15, "pattern": "Multiplicative Two-Pointer Window", "companies": ["Nomura", "Morgan Stanley", "Goldman Sachs"], "complexity": "O(N) time · O(1) space", "hint": "Guard `if (k <= 1) return 0;`, multiply `prod *= nums[r]`, divide `prod /= nums[l++]` while `prod >= k`, and add `r - l + 1`."},
            {"title": "Knight Probability in Chessboard", "slug": "knight-probability-in-chessboard", "diff": "Medium", "mins": 20, "pattern": "Markov-Transition 2D Probability Grid DP", "companies": ["Nomura", "Goldman Sachs", "Morgan Stanley"], "complexity": "O(K * N^2) time · O(N^2) space", "hint": "Classic Quant round question! Swap `curr[N][N]` and `next[N][N]` across `k` steps distributing `curr[r][c] / 8.0` to valid knight jumps."},
            {"title": "New 21 Game", "slug": "new-21-game", "diff": "Medium", "mins": 25, "pattern": "Sliding-Window Probability Sum DP", "companies": ["Nomura", "Jane Street", "Google"], "complexity": "O(N) time · O(N) space", "hint": "`dp[i] = (sum of active drawing states < k in [i - maxPts .. i - 1]) / maxPts`; maintain that numerator as a sliding `double winSum`!"},
        ],
    },
    {
        "day": 56,
        "phase": "Phase 9 · Target Bank Specials (JPMC · Morgan Stanley · Nomura)",
        "title": "Bulge-Bracket Edge-Case Classics (Goldman, Citi, Barclays, UBS)",
        "overview": "Bulge-bracket banks reuse a legendary set of precision & edge-case tests (`Fraction to Recurring Decimal`, `Reaching Points` reverse-Euclidean modulo, `String Compression`).",
        "cpp_template": """// Reverse Euclidean Modulo Reduction (Reaching Points: (tx, ty) -> (sx, sy))
while (tx >= sx && ty >= sy && tx != ty) {
    if (tx > ty) {
        if (ty > sy) tx %= ty;
        else return (tx - sx) % ty == 0;
    } else {
        if (tx > sx) ty %= tx;
        else return (ty - sy) % tx == 0;
    }
}
return tx == sx && ty == sy;""",
        "pitfalls": [
            "`Fraction to Recurring Decimal` has 4 famous traps: `numerator == 0`, `(num < 0) ^ (den < 0)` negative sign, `INT_MIN / -1` overflow (cast to `long long`!), and inserting `'('` at the exact remainder-repeat index!",
        ],
        "problems": [
            {"title": "String Compression", "slug": "string-compression", "diff": "Medium", "mins": 15, "pattern": "In-Place Read/Write Run-Length Pointers", "companies": ["Goldman Sachs", "JPMC", "Morgan Stanley"], "complexity": "O(N) time · O(1) space", "hint": "Only write digit characters when `runLen > 1` using `to_string(runLen)`."},
            {"title": "Top K Frequent Words", "slug": "top-k-frequent-words", "diff": "Medium", "mins": 15, "pattern": "Tie-Breaking Min-Heap (`freq ASC, word DESC`)", "companies": ["JPMC", "Morgan Stanley", "Bloomberg"], "complexity": "O(N log K) time · O(N) space", "hint": "In a size-`K` min-heap, evict lower freq OR **lexicographically larger** word on equal freq, then reverse popped results."},
            {"title": "Knight Dialer", "slug": "knight-dialer", "diff": "Medium", "mins": 18, "pattern": "10-State Keypad Transition DP", "companies": ["Goldman Sachs", "Morgan Stanley", "Twilio"], "complexity": "O(N) time · O(1) (10 states) space", "hint": "Hardcode the 10-digit knight adjacency list (`5` has `{}` moves when `n > 1`!) and roll `array<long long, 10>` mod `1e9+7`."},
            {"title": "Fraction to Recurring Decimal", "slug": "fraction-to-recurring-decimal", "diff": "Medium", "mins": 25, "pattern": "Long-Division Remainder-Index HashMap", "companies": ["Goldman Sachs", "Morgan Stanley", "JPMC"], "complexity": "O(den) worst / O(|output|) time", "hint": "Convert `llabs((long long)num)` & `llabs((long long)den)` first; map each `rem -> stringPos` to wrap repeating cycles in `(...)`."},
            {"title": "Reaching Points", "slug": "reaching-points", "diff": "Hard", "mins": 25, "pattern": "Backward Euclidean `%` Reduction", "companies": ["Goldman Sachs", "JPMC", "DE Shaw"], "complexity": "O(log(max(tx, ty))) time · O(1) space", "hint": "Forward `(x+y)` branches `2^N`, but backward from `(tx, ty)` with positive coords is unique (`tx > ty` came from `(tx - k*ty, ty)`) -> reduce via `%`!"},
        ],
    },

    # ==================== PHASE 10: FULL MIXED PLACEMENT MOCK OAs (DAYS 57-60) ====================
    {
        "day": 57,
        "phase": "Phase 10 · Full Mixed Placement Mock OAs & Final Boss",
        "title": "Full Mixed OA Simulation #1 (Target: 6 Problems in 120 Mins)",
        "overview": "No topic hints upfront — identify the underlying invariant yourself under clock pressure, just like a real campus HackerRank / CodeVue assessment!",
        "cpp_template": """// OA Pattern-Recognition Checklist:
// - Remove from both ends to sum X  => Max middle window summing to (total - X)
// - K-th smallest pair difference   => Sort + Binary Search on diff + Two-pointer count
// - Ratio cost (wage_i / quality_i) => Sort by ratio + Size-K Max-Heap of qualities""",
        "pitfalls": [
            "Read whether all array elements are positive before reaching for a two-pointer sliding window!",
        ],
        "problems": [
            {"title": "Number of Enclaves", "slug": "number-of-enclaves", "diff": "Medium", "mins": 15, "pattern": "Hidden Mixed OA #1", "companies": ["JPMC", "Google"], "complexity": "O(R * C) time · O(R * C) space", "hint": "Border-inward flood fill from all boundary `1`s, then count remaining interior `1`s."},
            {"title": "Minimum Operations to Reduce X to Zero", "slug": "minimum-operations-to-reduce-x-to-zero", "diff": "Medium", "mins": 18, "pattern": "Hidden Mixed OA #1", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N) time · O(1) space", "hint": "Invert the problem: find the **longest** contiguous subarray summing to `totalSum - x` (all elements are positive -> sliding window!)."},
            {"title": "Longest Arithmetic Subsequence", "slug": "longest-arithmetic-subsequence", "diff": "Medium", "mins": 20, "pattern": "Hidden Mixed OA #1", "companies": ["Morgan Stanley", "JPMC", "Goldman Sachs"], "complexity": "O(N^2) time · O(N * D) space", "hint": "Values are in `[0..500]`, so `diff + 500` fits in a flat `vector<array<int, 1005>> dp(n)` (10x faster than `unordered_map`!)."},
            {"title": "Find K-th Smallest Pair Distance", "slug": "find-k-th-smallest-pair-distance", "diff": "Hard", "mins": 22, "pattern": "Hidden Mixed OA #1", "companies": ["JPMC", "Google", "Amazon"], "complexity": "O(N log N + N log(maxD)) time · O(1) space", "hint": "Sort `nums`, binary search distance `d` in `[0, a.back() - a.front()]`, and count pairs `a[r] - a[l] <= d` in O(N) with two pointers!"},
            {"title": "Subarray With Elements Greater Than Varying Threshold", "slug": "subarray-with-elements-greater-than-varying-threshold", "diff": "Hard", "mins": 22, "pattern": "Hidden Mixed OA #1", "companies": ["Morgan Stanley", "DE Shaw"], "complexity": "O(N) time · O(N) space", "hint": "Monotonic stack! Find max span `k = R - L - 1` where `nums[i]` is the minimum, then test `nums[i] > threshold / k` (`1LL * nums[i] * k > threshold`)."},
            {"title": "Minimum Cost to Hire K Workers", "slug": "minimum-cost-to-hire-k-workers", "diff": "Hard", "mins": 25, "pattern": "Hidden Mixed OA #1", "companies": ["Google", "Morgan Stanley", "DE Shaw"], "complexity": "O(N log N) time · O(N) space", "hint": "Sort workers by `wage / quality` ratio ascending; maintain a size-`K` max-heap of `quality` and minimize `currentRatio * qualitySum`."},
        ],
    },
    {
        "day": 58,
        "phase": "Phase 10 · Full Mixed Placement Mock OAs & Final Boss",
        "title": "Full Mixed OA Simulation #2 (Trees, Heaps, Parametric & Greedy)",
        "overview": "Second timed 120-minute campus OA simulation covering implicit prefix averages, LCA path strings, sliding-window budget increments, and top-K team optimization.",
        "cpp_template": """// Minimize Maximum via Prefix-Average Lower Bound (Minimize Maximum of Array)
// Value can ONLY flow left (i -> i-1), so prefix[0..i] can never drop below ceil(prefSum / (i + 1))!
long long pref = 0, ans = 0;
for (int i = 0; i < n; ++i) {
    pref += nums[i];
    ans = max(ans, (pref + i) / (i + 1)); // ceil(pref / (i + 1)) in O(N)!
}""",
        "pitfalls": [
            "In `Step-By-Step Directions From a Binary Tree Node to Another`, pass the string path `string& cur` by reference (`push_back` / `pop_back`) — passing `string` by value causes O(N^2) MLE!",
        ],
        "problems": [
            {"title": "Seat Reservation Manager", "slug": "seat-reservation-manager", "diff": "Medium", "mins": 12, "pattern": "Hidden Mixed OA #2", "companies": ["JPMC", "Bloomberg"], "complexity": "O(log N) per op · O(U) space", "hint": "Keep a `nextMarker = 1` counter + a min-heap ONLY for unreserved seats `< nextMarker` (no `O(N)` upfront push needed!)."},
            {"title": "Frequency of the Most Frequent Element", "slug": "frequency-of-the-most-frequent-element", "diff": "Medium", "mins": 18, "pattern": "Hidden Mixed OA #2", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N log N) time · O(1) aux space", "hint": "Sort `nums`, then slide `[l..r]` checking `1LL * nums[r] * (r - l + 1) - winSum <= k`!"},
            {"title": "Minimize Maximum of Array", "slug": "minimize-maximum-of-array", "diff": "Medium", "mins": 18, "pattern": "Hidden Mixed OA #2", "companies": ["JPMC", "Goldman Sachs", "PayPal"], "complexity": "O(N) prefix ceil (or O(N log M) BS)", "hint": "Since operations only shift mass leftward, the tight bound is `max_i ceil(prefixSum[i] / (i + 1))` (or right-to-left binary search)."},
            {"title": "Amount of Time for Binary Tree to Be Infected", "slug": "amount-of-time-for-binary-tree-to-be-infected", "diff": "Medium", "mins": 20, "pattern": "Hidden Mixed OA #2", "companies": ["JPMC", "Amazon", "Microsoft"], "complexity": "O(N) time · O(H) stack (1-pass DFS!)", "hint": "Either parent-map radial BFS OR 1-pass DFS distinguishing subtrees containing `start` vs normal subtrees."},
            {"title": "Step-By-Step Directions From a Binary Tree Node to Another", "slug": "step-by-step-directions-from-a-binary-tree-node-to-another", "diff": "Medium", "mins": 20, "pattern": "Hidden Mixed OA #2", "companies": ["Google", "JPMC", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Build root-to-`start` and root-to-`dest` 'L'/'R' strings, strip their common LCA prefix, turn remaining `start` chars into 'U', and append `dest` suffix!"},
            {"title": "Maximum Performance of a Team", "slug": "maximum-performance-of-a-team", "diff": "Hard", "mins": 25, "pattern": "Hidden Mixed OA #2", "companies": ["JPMC", "Morgan Stanley", "Amazon"], "complexity": "O(N log N) time · O(K) space", "hint": "Sort descending by `efficiency`, sweep with a size-`<= K` min-heap of `speed`, and take `max` BEFORE applying `% (1e9 + 7)` at the very end!"},
        ],
    },
    {
        "day": 59,
        "phase": "Phase 10 · Full Mixed Placement Mock OAs & Final Boss",
        "title": "Technical Superday Round Simulation (Live Coding + Explanation)",
        "overview": "Practice talking out loud while writing bug-free C++: clarify constraints, dry-run a small example, state time/space complexity, and code cleanly in one shot.",
        "cpp_template": """// Tree Centroids via Leaf-Peeling Topological Trim (Minimum Height Trees)
// Repeatedly peel degree-1 leaves layer by layer until <= 2 centroids remain!
while (remNodes > 2) {
    int sz = (int)leaves.size(); remNodes -= sz;
    while (sz--) {
        int u = leaves.front(); leaves.pop();
        for (int v : adj[u]) if (--deg[v] == 1) leaves.push(v);
    }
}""",
        "pitfalls": [
            "In `Find Duplicate Subtrees`, assign integer **triplet IDs `(leftId, val, rightId) -> newId`** (`O(N)`) instead of concatenating full subtree serialization strings at every node (`O(N^2)`)!",
        ],
        "problems": [
            {"title": "Populating Next Right Pointers in Each Node II", "slug": "populating-next-right-pointers-in-each-node-ii", "diff": "Medium", "mins": 18, "pattern": "O(1)-Space Dummy Next-Level Stitch", "companies": ["Morgan Stanley", "Bloomberg", "Microsoft"], "complexity": "O(N) time · O(1) space", "hint": "Walk the current level via already-wired `curr->next` pointers while stitching the *next* level onto a stack-allocated `Node dummy` tail!"},
            {"title": "Minimum Height Trees", "slug": "minimum-height-trees", "diff": "Medium", "mins": 20, "pattern": "Onion-Peeling Centroid BFS", "companies": ["Google", "JPMC", "DE Shaw"], "complexity": "O(V) time · O(V) space", "hint": "Handle `n == 1` (`{0}`), then peel degree-1 leaves inward layer-by-layer until `<= 2` middle centroids remain."},
            {"title": "Find Duplicate Subtrees", "slug": "find-duplicate-subtrees", "diff": "Medium", "mins": 20, "pattern": "Integer-Triplet Canonical Subtree ID", "companies": ["Google", "Bloomberg", "Amazon"], "complexity": "O(N) time · O(N) space", "hint": "Hash `(val, leftID, rightID)` to a compact `int id`; emit `u` the moment `++idCount[id] == 2`."},
            {"title": "Longest Valid Parentheses", "slug": "longest-valid-parentheses", "diff": "Hard", "mins": 20, "pattern": "Base-Index Stack (or 2-Pass L/R Counter)", "companies": ["Morgan Stanley", "JPMC", "Goldman Sachs"], "complexity": "O(N) time · O(1) (2-pass) or O(N) (stack) space", "hint": "Seed stack with `-1`; on `'('` push `i`; on `')'` pop, and if empty push `i` as new unmatched base, else `ans = max(ans, i - st.top())`!"},
            {"title": "Maximal Rectangle", "slug": "maximal-rectangle", "diff": "Hard", "mins": 25, "pattern": "Row-Accumulated Histogram + Monotonic Stack", "companies": ["Morgan Stanley", "Goldman Sachs", "Google"], "complexity": "O(R * C) time · O(C) space", "hint": "Maintain consecutive `'1'` column heights `h[c]` row-by-row and feed `h` into `Largest Rectangle in Histogram` on every row!"},
        ],
    },
    {
        "day": 60,
        "phase": "Phase 10 · Full Mixed Placement Mock OAs & Final Boss",
        "title": "Day 60 Finale — Hard OA Differentiators & Offer-Ready Mastery",
        "overview": "Congratulations on reaching Day 60! Today covers the elite Hard patterns (`multiset` sliding median, 0-1 grid BFS, 2-robot 3D DP, distinct-subsequence recurrence, and 2D min-heap rain water) that separate 100% OA finishers at JPMC, Morgan Stanley, Nomura & Quant firms.",
        "cpp_template": """// Sliding Window Median with Dual Multisets `lo` (size (k+1)/2) and `hi` (size k/2)
auto balance = [&]() {
    while (lo.size() > (k + 1) / 2) { hi.insert(*prev(lo.end())); lo.erase(prev(lo.end())); }
    while (lo.size() < (k + 1) / 2 && !hi.empty()) { lo.insert(*hi.begin()); hi.erase(hi.begin()); }
};""",
        "pitfalls": [
            "Compute `( (double)*prev(lo.end()) + (double)*hi.begin() ) * 0.5` in `Sliding Window Median` so `INT_MAX + INT_MAX` never overflows 32-bit `int`!",
        ],
        "problems": [
            {"title": "Sliding Window Median", "slug": "sliding-window-median", "diff": "Hard", "mins": 30, "pattern": "Dual `std::multiset` Window Rebalancing", "companies": ["Morgan Stanley", "Nomura", "Citadel", "Meta"], "complexity": "O(N log K) time · O(K) space", "hint": "Partition the `k`-element window into two `multiset<int>` halves `lo` and `hi`, erasing `ms.find(outgoing)` in `O(log K)` on each slide."},
            {"title": "Minimum Cost to Make at Least One Valid Path in a Grid", "slug": "minimum-cost-to-make-at-least-one-valid-path-in-a-grid", "diff": "Hard", "mins": 22, "pattern": "0-1 Deque BFS on Arrow Grid", "companies": ["Google", "Morgan Stanley", "DE Shaw"], "complexity": "O(R * C) time · O(R * C) space", "hint": "Following the cell's existing arrow has edge weight `0` (`push_front`); overriding it to the other 3 directions has weight `1` (`push_back`)!"},
            {"title": "Cherry Pickup II", "slug": "cherry-pickup-ii", "diff": "Hard", "mins": 25, "pattern": "Simultaneous-Row 3D `(row, c1, c2)` DP", "companies": ["Morgan Stanley", "Goldman Sachs", "Google"], "complexity": "O(R * C^2 * 9) time · O(C^2) space", "hint": "Move both robots down the same `row` together; add `grid[r][c1] + (c1 == c2 ? 0 : grid[r][c2])` across all `3 x 3 = 9` `(dc1, dc2)` transitions."},
            {"title": "Distinct Subsequences II", "slug": "distinct-subsequences-ii", "diff": "Hard", "mins": 22, "pattern": "Last-Occurrence Dedup DP (`2 * total - last[c]`)", "companies": ["Google", "DE Shaw", "Amazon"], "complexity": "O(N) time · O(1) (26 chars) space", "hint": "Appending `c` doubles subsets except duplicates previously ending at `c`: `newAdded = total + 1`, subtract old `endsWith[c]`, and update `endsWith[c] = newAdded` (mod `1e9+7`)!"},
            {"title": "Trapping Rain Water II", "slug": "trapping-rain-water-ii", "diff": "Hard", "mins": 30, "pattern": "3D Boundary Min-Heap Flood Inward", "companies": ["Google", "Goldman Sachs", "Morgan Stanley", "DE Shaw"], "complexity": "O(R * C log(R * C)) time · O(R * C) space", "hint": "Seed a min-heap with all outer border cells; always pop the lowest-Rim boundary `(level, r, c)`, trap `max(0, level - h[nr][nc])` on neighbors, and push `max(level, h[nr][nc])`!"},
        ],
    },
]
