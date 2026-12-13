class Solution {
public:
    int snakesAndLadders(vector<vector<int>>& board) {
        int n = board.size();
        vector<bool> visited(n * n + 1, false);
        queue<int> q;
        q.push(1);
        visited[1] = true;
        int step = 0;
        while (!q.empty()) {
            int sz = q.size();
            while (sz--) {
                int cur = q.front(); q.pop();
                if (cur == n * n) return step;
                for (int i = cur + 1; i <= min(cur + 6, n * n); i++) {
                    int r = (i - 1) / n;
                    int c = (i - 1) % n;
                    if (r % 2 == 1) c = n - 1 - c;
                    r = n - 1 - r;
                    int next = board[r][c] == -1 ? i : board[r][c];
                    if (visited[next]) continue;
                    visited[next] = true;
                    q.push(next);
                }
            }
            step++;
        }
        return -1;
    }
};

/*
思路：BFS（广度优先搜索）

将棋盘的每个格子视为图中的节点，从编号 1 开始进行 BFS。每次枚举掷骰子能够到达的 1~6 个位置，通过蛇形编号计算对应的二维坐标。如果遇到蛇或梯子，则直接跳转到目标位置。

使用 visited 数组避免重复访问，BFS 每遍历一层代表掷一次骰子。第一次到达 n² 时的层数就是最少掷骰子次数。如果无法到达，则返回 -1。

复杂度：
- 时间复杂度：O(n²)，每个格子最多访问一次，每次最多枚举 6 个位置。
- 空间复杂度：O(n²)，队列和 visited 数组最多存储 n² 个节点。
*/
