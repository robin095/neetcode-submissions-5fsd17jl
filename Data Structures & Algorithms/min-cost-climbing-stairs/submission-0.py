class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) == 1: return cost[0]
        if len(cost) == 2: return min(cost[0], cost[1])

        t1, t2 = cost[0], cost[1]

        for i in range(2, len(cost)):
            t1, t2 = t2, min(t1, t2) + cost[i]
        
        return min(t1, t2)

        