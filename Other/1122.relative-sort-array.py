class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        d = {val: i for i, val in enumerate(arr2)}
        arr1.sort(key = lambda x: d[x] if x in d else 2000 + x)
        return arr1

'''
设计一个索引映射和 lambda 函数直接调用排序
'''
