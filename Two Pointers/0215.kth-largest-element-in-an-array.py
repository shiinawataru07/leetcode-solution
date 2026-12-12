class Solution:
    def partition(self, nums: List[int], left: int, right: int) -> int:
        i = randint(left, right)
        pivot = nums[i]
        nums[i], nums[left] = nums[left], nums[i]
        i, j = left + 1, right
        while True:
            while i <= j and nums[i] < pivot: i += 1
            while i <= j and nums[j] > pivot: j -= 1
            if i >= j: break
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        nums[left], nums[j] = nums[j], nums[left]
        return j

    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        tg = n - k
        left, right = 0, n - 1
        while True:
            i = self.partition(nums, left, right)
            if i == tg: return nums[i]
            if i > tg: right = i - 1
            else: left = i + 1

'''
思路： 使用快速选择算法（Quick Select），借助快速排序的 partition 操作，将数组划分为小于和大于基准值的区域。
第 K 大元素对应升序排列后的下标 n - k，根据基准值最终所在的位置，只在目标下标所在的一侧继续查找，直到找到目标元素。

时间复杂度： 平均 O(n)，最坏 O(n²)，可通过随机选择基准值降低最坏情况发生的概率。

空间复杂度： O(1)，采用迭代方式进行原地划分，无需额外数组。
'''
