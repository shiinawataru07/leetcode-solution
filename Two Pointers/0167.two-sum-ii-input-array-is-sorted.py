class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while numbers[left] + numbers[right] != target:
            if numbers[left] + numbers[right] > target:
                right -= 1
            else: left += 1
        return [left + 1, right + 1]

'''
利用数组已排序的特性，设左右指针分别指向首尾：
两数之和 < target：左指针右移（增大和）；
两数之和 > target：右指针左移（减小和）；
两数之和 == target：返回 [left+1, right+1]（题目要求下标从1开始）。
每次比较都能确定性地排除无效区间，时间 O(n)，空间 O(1)。
'''
