class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        import bisect
        nums.sort()
        prefix = []
        s = 0
        for n in nums:
            s += n
            prefix.append(s)
        return [bisect.bisect_right(prefix, q) for q in queries]