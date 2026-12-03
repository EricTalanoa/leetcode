#
# @lc app=leetcode id=1431 lang=python3
#
# [1431] Kids With the Greatest Number of Candies
#

# @lc code=start
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """

        LargestPre = max(candies)
        candiescopy = candies
        i = 0

        while i < len (candies):
            if candies[i] + extraCandies >= LargestPre:
                candiescopy[i] = True
            else: candiescopy[i] = False
            i += 1

        return candiescopy

# @lc code=end

if __name__ == "__main__":
    from lc import check

    s = Solution()
    check(s.kidsWithCandies([2,3,5,1,3], 3), "[true,true,true,false,true]", "example 1")
