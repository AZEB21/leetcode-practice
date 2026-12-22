class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        freq= {}
        for num in arr1:
            freq[num]=freq.get( num ,0) +1
        result=[]    
        for nums in arr2:
            result.extend([nums] * freq[nums])
            freq[nums]=0
        remain=[]

        for nums , count in freq.items():
            remain.extend([nums] *count)
        result.extend(sorted(remain))
        return result 