class Solution {
public:
    int minCostConnectPoints(vector<vector<int>>& points) {
        int n = points.size();
        vector<vector<int>> g(n, vector<int>(n));
        int ans = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                g[i][j] = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]);
        vector<int> dist = g[0];
        vector<bool> visited(n, false);
        visited[0] = true;
        for (int i = 0; i < n - 1; i++) {
            int minu = -1;
            int mindist = 100000000;
            for (int u = 1; u < n; u++)
                if (!visited[u] && dist[u] < mindist) {
                    mindist = dist[u];
                    minu = u;
                } 
            visited[minu] = true;
            ans += mindist;
            for (int v = 1; v < n; v++) dist[v] = min(dist[v], g[minu][v]);
        }
        return ans;
    }
};

/*
prim 算法
*/
