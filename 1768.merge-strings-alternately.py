#
# @lc app=leetcode id=1768 lang=python
#
# [1768] Merge Strings Alternately
#
# Solution 1769
# Eric Talanoa
# 11/29/2026

# @lc code=start
class Solution(object):
    def mergeAlternately(self, word1, word2):
        lenght1 = len(word1)
        lenght2 = len(word2)


        mergeword = ""
        i = 0

        while lenght1 > i and lenght2 > i:
            ptr1 = word1[i]
            ptr2 = word2[i]
            mergeword += ptr1
            mergeword += ptr2
            i += 1

        if lenght1 == lenght2:
            return mergeword

        if lenght1 > lenght2:
            mergeword += word1[i:]
        else:
            mergeword += word2[i:]
        return mergeword



# @lc code=end

if __name__ == "__main__":
    from lc import check

    s = Solution()
    check(s.mergeAlternately("abc", "pqr"), "apbqcr", "example 1")
    check(s.mergeAlternately("ab", "pqrs"), "apbqrs", "example 2")
    check(s.mergeAlternately("abcd", "pq"), "apbqcd", "example 3")


