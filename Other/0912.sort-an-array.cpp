class Solution {
public:
    void merge(vector<int>& arr, vector<int>& buf, int left, int mid, int right) {
        int i = left, j = mid, k = left;
        while (i < mid && j < right) buf[k++] = (arr[j] < arr[i]) ? arr[j++] : arr[i++];
        while (i < mid) buf[k++] = arr[i++];
        while (j < right) buf[k++] = arr[j++];
        for (int l = left; l < right; ++l) arr[l] = buf[l];
    }
    void merge_sort(vector<int>& arr, vector<int>& buf, int left, int right) {
        if (right - left <= 1) return;
        int mid = (left + right) / 2;
        merge_sort(arr, buf, left, mid);
        merge_sort(arr, buf, mid, right);
        merge(arr, buf, left, mid, right);
    }
    vector<int> sortArray(vector<int>& nums) {
        int n = nums.size();
        vector<int> buf(n);
        merge_sort(nums, buf, 0, n);
        return nums;
    }
};

'''
模板归并排序
'''
