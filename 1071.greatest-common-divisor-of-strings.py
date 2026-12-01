#
# @lc app=leetcode id=1071 lang=python3
#
# [1071] Greatest Common Divisor of Strings
#
# Solution 1071
# Eric Talanoa
# 12/01/2026

# @lc code=start

from math import gcd

class Solution(object):
    def gcdOfStrings(self, str1, str2):# -> Any | Literal['']:

        if str1 + str2 != str2 + str1:
            return ''

        DivsorSize = gcd(len(str1), len(str2))

        i = 1
        DivsorString = str1[0]

        # Build the Divson Until mismatch
        while i < DivsorSize and str1[i] == str2[i]:
            DivsorString +=str1[i]
            i += 1

        return DivsorString

# @lc code=end


if __name__ == "__main__":
    from lc import check

    s = Solution()
    #check(s.gcdOfStrings("ABCABC", "ABC"), "ABC", "example 1")
    #check(s.gcdOfStrings("LEET", "CODE"), "", "example 2")
    check(s.gcdOfStrings("AAAAAB", "AAA"), "AAA", "example 3")
