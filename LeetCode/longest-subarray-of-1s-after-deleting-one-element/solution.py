class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        answer = 0
        s = 0
        cnt_1 = 0
        cnt_0 = 0

        for e in range(s, len(nums)):
            if nums[e] == 0:
                cnt_0 += 1
            else:
                cnt_1 += 1

            while cnt_0 >= 2:
                if nums[s] == 0:
                    cnt_0 -= 1
                else:
                    cnt_1 -= 1

                s += 1

            if cnt_0 == 0:
                answer = max(answer, cnt_1 - 1)
            else:
                answer = max(answer, cnt_1)

        return answer
