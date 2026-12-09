#
# @lc app=leetcode id=605 lang=python3
#
# [605] Can Place Flowers
#

# @lc code=start


class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):

        count = 0
        i = 0
        size = len(flowerbed)
        while i < size:
            if flowerbed[i] == 0 :
                leftClear = (i == 0) or (flowerbed[i-1] == 0)
                rightClear = (i == size -1) or (flowerbed[i+1] == 0)

                if leftClear and rightClear:
                    flowerbed[i] = 1
                    count += 1
                    i+=2
                else: i+=1
            else: i+=1

        if count >= n:
            return True


        else: return False



# @lc code=end

