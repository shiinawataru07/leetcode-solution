class Solution {
public:
    int minimumTime(int n, vector<vector<int>>& relations, vector<int>& time) {
        vector<int> start(n + 1, 0);
        vector<int> topo;
        vector<vector<int>> g(n + 1);
        vector<int> indeg(n + 1, 0);
        queue<int> q;
        int ans = 0;
        for (auto& e : relations) {
            g[e[0]].push_back(e[1]);
            indeg[e[1]]++;
        }
        for (int u = 1; u <= n; u++) if (!indeg[u]) q.push(u);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            topo.push_back(u);
            for (int v : g[u]) if (--indeg[v] == 0) q.push(v);
        }
        for (int u : topo) {
            int ed = start[u] + time[u - 1];
            ans = max(ans, ed);
            for (int v : g[u]) start[v] = max(start[v], ed);
        }
        return ans;
    }
};

/*
先求出节点的拓扑排序
注意到我们对拓扑排序后的点列进行遍历时，处理到的点以及先前的点一定不会再被更新，因为其前驱都在之前出现了
更新其后继节点即可
*/
