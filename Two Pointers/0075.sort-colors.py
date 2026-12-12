class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        left, right, i = 0, n - 1, 0
        while i <= right:
            if nums[i] == 0:
                nums[i], nums[left] = nums[left], nums[i]
                left += 1
                i += 1
            elif nums[i] == 2:
                nums[i], nums[right] = nums[right], nums[i]
                right -= 1
            else:
                i += 1

'''
思路： 使用三指针（荷兰国旗算法），left 指向下一个存放 0 的位置，right 指向下一个存放 2 的位置，i 负责遍历数组。
遇到 0，与 left 交换，left 和 i 右移；遇到 1，i 右移；遇到 2，与 right 交换，right 左移，i 保持不动，继续检查交换过来的元素。当 i > right 时，排序完成。

时间复杂度： O(n)，只需一次遍历。

空间复杂度： O(1)，仅使用常数个额外变量，原地排序。
'''
