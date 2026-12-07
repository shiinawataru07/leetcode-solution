class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        vector<int> indeg(numCourses, 0);
        vector<vector<int>> g(numCourses);
        vector<int> topo;
        for (auto& e : prerequisites) {
            g[e[1]].push_back(e[0]);
            indeg[e[0]]++;
        }
        queue<int> q;
        for (int u = 0; u < numCourses; u++) if (!indeg[u]) q.push(u);
        while(!q.empty()) {
            int u = q.front();
            q.pop();
            topo.push_back(u);
            for (int v : g[u]) if (--indeg[v] == 0) q.push(v);
        }
        if (topo.size() != numCourses) topo.clear();
        return topo;
    }
};

/*
使用 kahn 算法求拓扑排序
*/
