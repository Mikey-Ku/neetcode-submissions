class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        total = 0
        peak = height.index(max(height))

        highest = 0
        for i in range(peak):
            highest = max(highest, height[i])
            total += highest - height[i]
        
        highest = 0
        for j in range(len(height) - 1, peak, -1):
            highest = max(highest, height[j])
            total += highest - height[j] 
        
        return total
