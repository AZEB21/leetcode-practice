class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        
        for j in range(len(heights )):
            for i in range(len(heights) - 1 - j):
                if heights[i] < heights[i+1]:
                   heights[i], heights[i+1]= heights[i+1], heights[i]
                   names[i], names[i+1] = names[i+1], names[i]
        return names
                
