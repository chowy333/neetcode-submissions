class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        # input list -> set
        set_nums = set(nums) 
        res = 0

        for num in set_nums:
            if num-1 not in set_nums:
                cur = num
                cur_cnt = 1

                while cur+1 in set_nums:
                    cur_cnt += 1
                    cur += 1
                res = max(res, cur_cnt)
            
        return res

            #cur_cnt = 1
            #while nums[i] + 1 in set 
                # #cur_cnt += 1
                # res = max(res, cur_cnt)
         
            # go to the next element
        

        # [3,5,2,6,1]

