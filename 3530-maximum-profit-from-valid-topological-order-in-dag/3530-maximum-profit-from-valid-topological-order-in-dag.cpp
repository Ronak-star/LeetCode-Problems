class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> pre(n, 0);

        // Build prerequisite masks
        for (auto &e : edges) {
            int u = e[0];
            int v = e[1];
            pre[v] |= (1 << u);
        }

        vector<int> f(1 << n, -1);
        f[0] = 0;

        // Bitmask DP
        for (int s = 0; s < (1 << n); s++) {
            if (f[s] == -1) continue;

            int pos = __builtin_popcount(s) + 1;

            for (int v = 0; v < n; v++) {

                // Check if v is not selected
                if ((s & (1 << v)) == 0 &&
                    (s & pre[v]) == pre[v]) {

                    int nxt = s | (1 << v);

                    f[nxt] = max(f[nxt],
                                 f[s] + pos * score[v]);
                }
            }
        }

        return f[(1 << n) - 1];
    }
};