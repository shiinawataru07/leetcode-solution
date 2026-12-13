class Solution {
public:
    bool similar(const string& a, const string& b) {
        int diff = 0;
        for (int i = 0; i < 8; ++i) if (a[i] != b[i]) ++diff;
        return diff <= 1;
    }
    int minMutation(string startGene, string endGene, vector<string>& bank) {
        if (startGene == endGene) return 0;
        map<string, int> mp;
        int n = bank.size();
        for (int i = 0; i < n; i++) mp[bank[i]] = i;
        if (!mp.count(endGene)) return -1;
        if (!mp.count(startGene)) {
            mp[startGene] = n++;
            bank.push_back(startGene);
        }
        vector<vector<int>> graph(n);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (similar(bank[i], bank[j])) {
                    graph[i].push_back(j);
                    graph[j].push_back(i);
                }
            }
        }
        queue<int> q;
        vector<int> dist(n, -1);
        int src = mp[startGene], dst = mp[endGene];
        q.push(src);
        dist[src] = 0;
        while (!q.empty()) {
            int u = q.front(); q.pop();
            if (u == dst) return dist[u];
            for (int v : graph[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    q.push(v);
                }
            }
        }
        return -1;
    }
};

'''
思路： 将每个基因视为图中的顶点，若两个基因恰好有一个字符不同，则建立无向边。若起始基因不在基因库中，则将其加入。
利用 BFS 从起始基因开始搜索，用 dist 数组同时记录访问状态和最短距离，第一次到达目标基因时返回最短距离，若无法到达则返回 -1。

时间复杂度： \(O(n^2)\)，枚举所有基因对建图，BFS 搜索耗时 \(O(n+E)\)。

空间复杂度： \(O(n^2)\)，主要用于存储邻接表，队列和 dist 数组占用 \(O(n)\) 空间。
'''
