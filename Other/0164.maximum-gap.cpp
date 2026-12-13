class Solution {
public:
    int maximumGap(vector<int>& nums) {
        int n = nums.size();
        if (n < 2) return 0;
        int maxval = *max_element(nums.begin(), nums.end());
        for (long long exp = 1; exp <= maxval; exp *= 10) {
            vector<int> buckets[10];
            for (int num : nums) {
                int digit = (num / exp) % 10;
                buckets[digit].push_back(num);
            }
            int k = 0;
            for (int i = 0; i < 10; i++) {
                for (int x : buckets[i]) nums[k++] = x;
            }
        }
        int ans = 0;
        for (int i = 1; i < n; i++) ans = max(ans, nums[i] - nums[i - 1]);
        return ans;
    }
};

'''
LSD 基数排序，遍历一遍求最大间距
复杂度分析：
- 时间复杂度：O(d(n+10))，其中 d 为最大数字的位数。本题数字最多有 10 位，因此为 O(n)。
- 空间复杂度：O(n+10)，即 O(n)。
'''
