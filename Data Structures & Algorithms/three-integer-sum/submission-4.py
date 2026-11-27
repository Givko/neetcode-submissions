class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        sorted_nums = sorted(nums)
        result: list[list[int]] = []

        for i, item in enumerate(sorted_nums):
            if item > 0:
                break;
            
            j = i+1
            k = len(sorted_nums)-1
            while j < k:
                right = sorted_nums[k]
                mid = sorted_nums[j]
                sum = item + mid + right
                if sum == 0:
                    combo = [item, sorted_nums[j], sorted_nums[k]]
                    if combo not in result:
                       result.append([item, sorted_nums[j], sorted_nums[k]])
                    j+=1
                    k-=1
                    continue;
                elif sum < 0:
                    j += 1
                    continue
                elif sum > 0:
                    k -= 1
                    continue 

        return result 