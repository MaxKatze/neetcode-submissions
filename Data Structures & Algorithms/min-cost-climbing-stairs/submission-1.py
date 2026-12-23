class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        accum_cost = list()
        accum_cost = [None] * n
        accum_cost[0] = 0
        accum_cost[1] = 0
        for i in range(2,n):
            accum_cost[i] = min(accum_cost[i-1]+cost[i-1], accum_cost[i-2]+cost[i-2])

        return min(accum_cost[-1]+cost[-1], accum_cost[-2]+cost[-2])
    