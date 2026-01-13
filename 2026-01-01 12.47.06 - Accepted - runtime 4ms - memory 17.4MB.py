class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        import bisect
        nums.sort()
        prefix = []
        total = 0
        for n in nums:
            total += n
            prefix.append(total)
        
        result = []
        for q in queries:
            idx = bisect.bisect_right(prefix, q)
            result.append(idx)
        return result